"""Local media/keyframe preparation and cached multimodal creative inspection."""

from __future__ import annotations

import base64
import hashlib
import json
from dataclasses import replace
from pathlib import Path
from typing import Any

import cv2
from jsonschema import Draft202012Validator, ValidationError

from campaign_agent.llm import LLMGateway
from campaign_agent.models import Ad, VideoSegment

CREATIVE_SCHEMA: dict[str, Any] = {
    "type": "object",
    "additionalProperties": False,
    "required": ["visual_details", "timestamp_citations", "uncertainties"],
    "properties": {
        "visual_details": {"type": "array", "items": {"type": "string"}},
        "timestamp_citations": {
            "type": "array",
            "items": {
                "type": "string",
                "pattern": r"^[0-9]{2}:[0-9]{2}[–-][0-9]{2}:[0-9]{2}$",
            },
        },
        "uncertainties": {"type": "array", "items": {"type": "string"}},
    },
}


def media_sha256(path: str | Path) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _jpeg_data_url(frame: Any) -> str:
    ok, encoded = cv2.imencode(".jpg", frame)
    if not ok:
        raise ValueError("Could not encode extracted video frame")
    return "data:image/jpeg;base64," + base64.b64encode(encoded.tobytes()).decode("ascii")


def extract_video_keyframes(
    path: str | Path,
    segments: list[VideoSegment],
    *,
    max_segment_frames: int = 2,
) -> list[dict[str, Any]]:
    """Take opening-hook samples plus frames from highest CTA and drop-off segments."""
    source = cv2.VideoCapture(str(path))
    if not source.isOpened():
        raise ValueError(f"Unable to open video file: {path}")
    fps = source.get(cv2.CAP_PROP_FPS) or 0.0
    frame_count = source.get(cv2.CAP_PROP_FRAME_COUNT) or 0.0
    duration = frame_count / fps if fps > 0 else 0.0
    times = {0.0, min(2.0, duration), min(4.0, duration)}
    ranked = sorted(segments, key=lambda item: item.cta_clicks or 0, reverse=True)
    dropoffs = sorted(
        segments,
        key=lambda item: (
            ((item.playbacks_at_start or 0) - (item.playbacks_at_end or 0))
            / max(item.playbacks_at_start or 0, 1)
        ),
        reverse=True,
    )
    selected = {item.segment_report_id: item for item in ranked[:max_segment_frames]}
    selected.update({item.segment_report_id: item for item in dropoffs[:max_segment_frames]})
    for segment in selected.values():
        times.add(segment.segment_start_ms / 1000)
        times.add(segment.segment_end_ms / 1000)
    result: list[dict[str, Any]] = []
    try:
        for seconds in sorted(value for value in times if 0 <= value <= duration):
            source.set(cv2.CAP_PROP_POS_MSEC, seconds * 1000)
            ok, frame = source.read()
            if ok:
                result.append({
                    "timestamp": f"{int(seconds // 60):02d}:{int(seconds % 60):02d}",
                    "data_url": _jpeg_data_url(frame),
                })
    finally:
        source.release()
    return result


class CreativeInspector:
    def __init__(self, gateway: LLMGateway, dataset_dir: str | Path) -> None:
        self.gateway = gateway
        self.dataset_dir = Path(dataset_dir).resolve()

    def inspect(
        self, ad: Ad, segments: list[VideoSegment] | None = None
    ) -> dict[str, Any]:
        if not ad.media_path:
            return {"ad_id": ad.ad_id, "visual_details": [], "references": []}
        media_paths = [value.strip() for value in ad.media_path.splitlines() if value.strip()]
        if len(media_paths) > 1:
            parts = [
                self.inspect(replace(ad, media_path=media_path), segments)
                for media_path in media_paths
            ]
            return {
                "ad_id": ad.ad_id,
                "ad_copy": ad.ad_copy,
                "cta": ad.cta,
                "visual_details": [
                    detail for part in parts for detail in part.get("visual_details", [])
                ],
                "references": [ref for part in parts for ref in part.get("references", [])],
                "uncertainties": [
                    item for part in parts for item in part.get("uncertainties", [])
                ],
            }
        media_path = (self.dataset_dir / ad.media_path).resolve()
        if self.dataset_dir not in media_path.parents:
            raise ValueError("Creative media path escapes the dataset directory")
        file_hash = media_sha256(media_path)
        prompt_path = self.gateway.code_dir / "prompts" / "creative_inspection.md"
        prompt_hash = hashlib.sha256(prompt_path.read_bytes()).hexdigest()
        model = self.gateway.model_ids["creative_inspection"]
        media_key = hashlib.sha256(
            f"{model}:{file_hash}:{prompt_hash}".encode()
        ).hexdigest()
        media_cache = self.gateway.cache_dir / f"media-{media_key}.json"
        if self.gateway.enabled and media_cache.is_file():
            try:
                result = json.loads(media_cache.read_text(encoding="utf-8"))
                Draft202012Validator(CREATIVE_SCHEMA).validate(result)
            except (json.JSONDecodeError, ValidationError):
                media_cache.unlink(missing_ok=True)
            else:
                self.gateway.record_warm_cache_hit("creative_inspection")
                references = (
                    result.get("visual_details", [])
                    if media_path.suffix.casefold() in {".jpg", ".jpeg"}
                    else result.get("timestamp_citations", [])
                )
                return {
                    "ad_id": ad.ad_id, "ad_copy": ad.ad_copy, "cta": ad.cta,
                    "media_sha256": file_hash, "visual_details": result.get("visual_details", []),
                    "references": references,
                    "uncertainties": result.get("uncertainties", []),
                }
        if media_path.suffix.casefold() == ".mp4":
            frames = extract_video_keyframes(media_path, segments or [])
        elif media_path.suffix.casefold() in {".jpg", ".jpeg"}:
            raw = media_path.read_bytes()
            data_url = "data:image/jpeg;base64," + base64.b64encode(raw).decode("ascii")
            frames = [{"timestamp": None, "data_url": data_url}]
        else:
            return {"ad_id": ad.ad_id, "visual_details": [], "references": []}

        payload = {"media_sha256": file_hash, "images": frames}
        fallback = {"visual_details": [], "timestamp_citations": [], "uncertainties": []}
        result = self.gateway.run_json(
            prompt_file="creative_inspection.md",
            payload=payload,
            schema=CREATIVE_SCHEMA,
            fallback=fallback,
            model_key="creative_inspection",
        )
        if self.gateway.enabled and result != fallback:
            self.gateway.cache_dir.mkdir(parents=True, exist_ok=True)
            media_cache.parent.mkdir(parents=True, exist_ok=True)
            media_cache.write_text(json.dumps(result, ensure_ascii=False), encoding="utf-8")
        references = result.get("timestamp_citations", [])
        if media_path.suffix.casefold() in {".jpg", ".jpeg"}:
            references = result.get("visual_details", [])
        return {
            "ad_id": ad.ad_id,
            "ad_copy": ad.ad_copy,
            "cta": ad.cta,
            "media_sha256": file_hash,
            "visual_details": result.get("visual_details", []),
            "references": references,
            "uncertainties": result.get("uncertainties", []),
        }
