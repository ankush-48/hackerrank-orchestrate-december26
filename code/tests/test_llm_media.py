"""LLM cache/gating/fence and local video keyframe tests."""

import json
import shutil
from datetime import date
from pathlib import Path

import pytest
from campaign_agent.llm import LLMGateway, ModelPrice
from campaign_agent.media_inspector import CreativeInspector, extract_video_keyframes
from campaign_agent.models import Ad, VideoSegment

SCHEMA = {
    "type": "object",
    "required": ["result"],
    "properties": {"result": {"type": "string"}},
    "additionalProperties": False,
}
VALID = {"result": "ok"}


def make_gateway(repository_root, tmp_path, client, *, code_dir=None, **kwargs):
    return LLMGateway(
        code_dir or repository_root / "code",
        client=client,
        usage_path=tmp_path / "usage.json",
        cache_dir=tmp_path / "cache",
        model_ids={"request_rules": "gpt-5.4-mini", "creative_inspection": "gpt-5.4-mini"},
        prices={"gpt-5.4-mini": ModelPrice(0.75, 4.5)},
        **kwargs,
    )


def run_gateway(gateway, question="one", prompt="question_rules.md"):
    return gateway.run_json(
        prompt_file=prompt,
        payload={"question": question},
        schema=SCHEMA,
        fallback={"result": "fallback"},
        model_key="request_rules",
    )


def test_cache_hit_has_no_second_api_call_or_tokens(repository_root, tmp_path, fake_openai_client):
    client = fake_openai_client([json.dumps(VALID)])
    gateway = make_gateway(repository_root, tmp_path, client)
    assert run_gateway(gateway) == VALID
    assert run_gateway(gateway) == VALID
    assert len(client.chat.completions.calls) == 1
    usage = json.loads((tmp_path / "usage.json").read_text())
    records = usage["runs"][0]["records"]
    assert records[-1]["cache_status"] == "warm"
    assert records[-1]["api_calls"] == records[-1]["total_tokens"] == 0


def test_content_and_prompt_hashes_isolate_cache_keys(
    repository_root, tmp_path, fake_openai_client
):
    client = fake_openai_client([json.dumps(VALID)] * 4)
    code_copy = tmp_path / "code"
    shutil.copytree(
        repository_root / "code",
        code_copy,
        ignore=shutil.ignore_patterns(".cache", "__pycache__", ".pytest_cache", ".ruff_cache"),
    )
    gateway = make_gateway(repository_root, tmp_path, client, code_dir=code_copy)
    assert run_gateway(gateway, "one") == VALID
    assert run_gateway(gateway, "two") == VALID
    (code_copy / "prompts" / "creative_inspection.md").write_text(
        "unrelated prompt version", encoding="utf-8"
    )
    assert run_gateway(gateway, "one", "creative_inspection.md") == VALID
    (code_copy / "prompts" / "question_rules.md").write_text(
        "edited version for isolation test", encoding="utf-8"
    )
    assert run_gateway(gateway, "one") == VALID
    assert run_gateway(gateway, "one", "creative_inspection.md") == VALID
    assert len(client.chat.completions.calls) == 4


def test_no_llm_mode_skips_existing_cache_and_client(repository_root, tmp_path, fake_openai_client):
    client = fake_openai_client([json.dumps(VALID)])
    enabled = make_gateway(repository_root, tmp_path, client)
    run_gateway(enabled)
    disabled = make_gateway(repository_root, tmp_path, None, enabled=False)
    assert run_gateway(disabled) == {"result": "fallback"}
    assert len(client.chat.completions.calls) == 1


def test_bad_json_gets_one_repair_then_deterministic_fallback(
    repository_root, tmp_path, fake_openai_client
):
    client = fake_openai_client(["not-json", json.dumps({"wrong": "shape"})])
    gateway = make_gateway(repository_root, tmp_path, client)
    assert run_gateway(gateway) == {"result": "fallback"}
    assert len(client.chat.completions.calls) == 2


def test_mock_client_rejected_by_production_fence(repository_root, tmp_path, fake_openai_client):
    client = fake_openai_client([json.dumps(VALID)])
    with pytest.raises(RuntimeError, match="real OpenAI"):
        make_gateway(repository_root, tmp_path, client, require_real_client=True)


def test_bom_env_key_loads_without_overriding_existing_environment(
    tmp_path, monkeypatch
):
    import os

    from campaign_agent.llm import LLMGateway

    repo = tmp_path / "repo"
    code = repo / "code"
    shutil.copytree(
        Path(__file__).resolve().parents[1],
        code,
        ignore=shutil.ignore_patterns(".cache", "__pycache__", ".pytest_cache", ".ruff_cache"),
    )
    (repo / ".env").write_text("\ufeffOPENAI_API_KEY=test-value\n", encoding="utf-8")
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.delenv("\ufeffOPENAI_API_KEY", raising=False)
    LLMGateway(
        code, enabled=False, usage_path=tmp_path / "usage.json",
        cache_dir=tmp_path / "cache",
    )
    assert os.environ["OPENAI_API_KEY"] == "test-value"
    assert "\ufeffOPENAI_API_KEY" not in os.environ
    monkeypatch.setenv("OPENAI_API_KEY", "existing")
    LLMGateway(
        code, enabled=False, usage_path=tmp_path / "usage2.json",
        cache_dir=tmp_path / "cache2",
    )
    assert os.environ["OPENAI_API_KEY"] == "existing"


def test_video_keyframe_extraction_includes_opening_and_ranked_segments(
    monkeypatch, tmp_path
):
    import campaign_agent.media_inspector as inspector

    class Encoded:
        def tobytes(self):
            return b"frame"

    class Capture:
        def __init__(self, _path):
            self.position = 0

        def isOpened(self):
            return True

        def get(self, prop):
            if prop == inspector.cv2.CAP_PROP_FPS:
                return 5
            if prop == inspector.cv2.CAP_PROP_FRAME_COUNT:
                return 60
            return 0

        def set(self, _prop, value):
            self.position = value

        def read(self):
            return True, object()

        def release(self):
            return None

    monkeypatch.setattr(inspector.cv2, "VideoCapture", Capture)
    monkeypatch.setattr(inspector.cv2, "imencode", lambda *_args: (True, Encoded()))
    segments = [
        VideoSegment("seg-a", "delivery", 5000, 7000, 100, 30, 20, date(2026, 6, 1)),
        VideoSegment("seg-b", "delivery", 8000, 10000, 100, 90, 1, date(2026, 6, 1)),
    ]
    frames = extract_video_keyframes(tmp_path / "video.mp4", segments)
    timestamps = {frame["timestamp"] for frame in frames}
    assert {"00:00", "00:02", "00:04", "00:05", "00:07", "00:08", "00:10"} <= timestamps
    assert all(frame["data_url"].startswith("data:image/jpeg;base64,") for frame in frames)


def test_same_media_file_is_vlm_inspected_once(repository_root, tmp_path, fake_openai_client):
    response = {
        "visual_details": ["A person holds a product box."],
        "timestamp_citations": [],
        "uncertainties": [],
    }
    client = fake_openai_client([json.dumps(response)])
    gateway = make_gateway(repository_root, tmp_path, client)
    dataset = tmp_path / "dataset"
    dataset.mkdir()
    (dataset / "creative.jpg").write_bytes(b"synthetic image bytes")
    inspector = CreativeInspector(gateway, dataset)
    first = Ad("ad-a", "campaign-a", "Headline one", "Shop", "creative.jpg", "campaign", "brand")
    second = Ad("ad-b", "campaign-a", "Headline two", "Learn", "creative.jpg", "campaign", "brand")
    assert inspector.inspect(first)["visual_details"] == response["visual_details"]
    assert inspector.inspect(second)["ad_copy"] == "Headline two"
    assert len(client.chat.completions.calls) == 1
