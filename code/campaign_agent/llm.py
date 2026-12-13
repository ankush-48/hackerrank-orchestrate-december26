"""Cached OpenAI JSON gateway with usage accounting and deterministic fallbacks."""

from __future__ import annotations

import hashlib
import json
import os
import tempfile
import threading
from dataclasses import dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from dotenv import load_dotenv
from jsonschema import Draft202012Validator, ValidationError
from openai import OpenAI


def _json_bytes(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()


def _sha256(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def _normalize_bom_environment_keys() -> None:
    """Move BOM-prefixed environment names to their normal key without exposing values."""
    for key in list(os.environ):
        normalized = key.lstrip("\ufeff")
        if normalized != key:
            if normalized not in os.environ:
                os.environ[normalized] = os.environ[key]
            del os.environ[key]


@dataclass(frozen=True, slots=True)
class ModelPrice:
    input_per_million: float
    output_per_million: float


class UsageTracker:
    """Append-only JSON run log; cached calls report zero tokens and cost."""

    _lock = threading.Lock()

    def __init__(self, path: str | Path, prices: dict[str, ModelPrice]) -> None:
        self.path = Path(path)
        self.prices = prices
        self.run_id = datetime.now(UTC).isoformat()
        self.records: list[dict[str, Any]] = []

    def record(
        self,
        *,
        model: str,
        cache_status: str,
        prompt_tokens: int = 0,
        completion_tokens: int = 0,
        api_calls: int = 0,
    ) -> None:
        price = self.prices.get(model, ModelPrice(0.0, 0.0))
        cost = (prompt_tokens * price.input_per_million
                + completion_tokens * price.output_per_million) / 1_000_000
        self.records.append({
            "timestamp": datetime.now(UTC).isoformat(),
            "run_id": self.run_id,
            "model": model,
            "cache_status": cache_status,
            "api_calls": api_calls,
            "prompt_tokens": prompt_tokens,
            "completion_tokens": completion_tokens,
            "total_tokens": prompt_tokens + completion_tokens,
            "estimated_cost_usd": cost,
        })
        self._append()

    def _append(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self._lock:
            data = {"runs": []}
            if self.path.exists():
                data = json.loads(self.path.read_text(encoding="utf-8"))
            current = next((item for item in data["runs"] if item["run_id"] == self.run_id), None)
            if current is None:
                current = {"run_id": self.run_id, "records": []}
                data["runs"].append(current)
            current["records"] = self.records.copy()
            fd, tmp_name = tempfile.mkstemp(dir=self.path.parent, prefix=".usage-", suffix=".tmp")
            try:
                with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
                    json.dump(data, stream, indent=2, ensure_ascii=False)
                    stream.write("\n")
                os.replace(tmp_name, self.path)
            finally:
                if os.path.exists(tmp_name):
                    os.unlink(tmp_name)


class LLMGateway:
    """One prompt-versioned cache and strict-schema gateway for text and vision calls."""

    def __init__(
        self,
        code_dir: str | Path,
        *,
        client: Any | None = None,
        enabled: bool = True,
        cache_only: bool = False,
        require_real_client: bool = False,
        model_ids: dict[str, str] | None = None,
        prices: dict[str, ModelPrice] | None = None,
        usage_path: str | Path | None = None,
        cache_dir: str | Path | None = None,
    ) -> None:
        self.code_dir = Path(code_dir).resolve()
        self.repo_root = self.code_dir.parent
        _normalize_bom_environment_keys()
        load_dotenv(self.repo_root / ".env", override=False, encoding="utf-8-sig")
        _normalize_bom_environment_keys()
        self.enabled = enabled
        self.cache_only = cache_only
        self.cache_dir = Path(cache_dir) if cache_dir else self.code_dir / ".cache"
        config = self._load_config()
        self.model_ids = model_ids or config["models"]
        configured_prices = config["pricing"]["per_1m_tokens_usd"]
        self.prices = prices or {
            model: ModelPrice(values["input"], values["output"])
            for model, values in configured_prices.items()
        }
        if client is None and enabled and not cache_only:
            if not os.environ.get("OPENAI_API_KEY"):
                raise RuntimeError("OPENAI_API_KEY is required when LLM calls are enabled")
            client = OpenAI()
        self.client = client
        if require_real_client and enabled and not isinstance(client, OpenAI):
            raise RuntimeError("Production entry points require a real OpenAI client")
        if client is not None and not isinstance(client, OpenAI):
            if not os.environ.get("PYTEST_CURRENT_TEST"):
                raise RuntimeError("Mock OpenAI clients are permitted only while running pytest")
        usage_file = (
            Path(usage_path)
            if usage_path
            else self.code_dir / "evaluation" / "usage_run.json"
        )
        self.usage = UsageTracker(usage_file, self.prices)
        self.last_run_status = "not_run"
        self.last_failure_type: str | None = None
        self.last_failure_path: str | None = None
        self.last_failure_rule: str | None = None

    def _load_config(self) -> dict[str, Any]:
        import yaml
        return yaml.safe_load((self.code_dir / "config.yaml").read_text(encoding="utf-8"))

    def _cache_key(self, model: str, prompt_path: Path, payload: Any) -> str:
        prompt = prompt_path.read_bytes()
        prompt_fingerprint = _sha256(prompt)
        payload_fingerprint = _sha256(_json_bytes(payload))
        material = "\n".join((model, prompt_path.name, prompt_fingerprint, payload_fingerprint))
        return _sha256(material.encode())

    def _request(self, model: str, prompt: str, payload: Any) -> Any:
        if self.client is None:
            raise RuntimeError("No OpenAI client is configured")
        text_payload = {
            key: value for key, value in payload.items()
            if key != "images"
        } if isinstance(payload, dict) else payload
        content: list[dict[str, Any]] = [{
            "type": "text",
            "text": "Input JSON:\n" + json.dumps(text_payload, ensure_ascii=False),
        }]
        if isinstance(payload, dict) and "images" in payload:
            for image in payload["images"]:
                content.append({
                    "type": "image_url",
                    "image_url": {"url": image["data_url"], "detail": "high"},
                })
        response = self.client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": prompt},
                {"role": "user", "content": content},
            ],
            response_format={"type": "json_object"},
        )
        usage = response.usage
        return response.choices[0].message.content, usage.prompt_tokens, usage.completion_tokens

    def run_json(
        self,
        *,
        prompt_file: str,
        payload: Any,
        schema: dict[str, Any],
        fallback: Any,
        model_key: str,
    ) -> Any:
        """Read cache, call once plus one repair retry, then return fallback on any failure."""
        self.last_run_status = "not_run"
        self.last_failure_type = None
        self.last_failure_path = None
        self.last_failure_rule = None
        if not self.enabled:
            self.last_run_status = "disabled"
            self.usage.record(model="disabled", cache_status="disabled")
            return fallback
        model = self.model_ids[model_key]
        prompt_path = (self.code_dir / "prompts" / prompt_file).resolve()
        prompt = prompt_path.read_text(encoding="utf-8")
        key = self._cache_key(model, prompt_path, payload)
        cache_file = self.cache_dir / f"{key}.json"
        if cache_file.is_file():
            try:
                value = json.loads(cache_file.read_text(encoding="utf-8"))
                Draft202012Validator(schema).validate(value)
                self.usage.record(model=model, cache_status="warm")
                self.last_run_status = "warm"
                return value
            except (json.JSONDecodeError, ValidationError):
                cache_file.unlink(missing_ok=True)
        if self.cache_only:
            self.last_run_status = "cache_miss_fallback"
            self.usage.record(model=model, cache_status="cache_miss_fallback")
            return fallback
        repair_context = ""
        for attempt in range(2):
            try:
                raw, prompt_tokens, completion_tokens = self._request(
                    model, prompt + repair_context, payload
                )
            except Exception as exc:
                self.last_failure_type = type(exc).__name__
                self.last_run_status = "fallback_api_error"
                self.usage.record(model=model, cache_status="cold", api_calls=1)
                return fallback
            self.usage.record(
                model=model, cache_status="cold", prompt_tokens=prompt_tokens,
                completion_tokens=completion_tokens, api_calls=1,
            )
            try:
                value = json.loads(raw)
                Draft202012Validator(schema).validate(value)
            except Exception as exc:
                self.last_failure_type = type(exc).__name__
                self.last_failure_path = "/".join(
                    str(item) for item in getattr(exc, "schema_path", ())
                )
                self.last_failure_rule = getattr(exc, "validator", None)
                if attempt == 0:
                    self.last_run_status = "repairing_invalid_response"
                    repair_context = (
                        "\nThe prior response failed JSON/schema validation: "
                        f"{type(exc).__name__}. Return corrected JSON only."
                    )
                    continue
                self.last_run_status = "fallback_invalid_response"
                return fallback
            self.cache_dir.mkdir(parents=True, exist_ok=True)
            cache_file.write_bytes(_json_bytes(value))
            self.last_run_status = "success_after_repair" if attempt else "success"
            return value
        self.last_run_status = "fallback_invalid_response"
        return fallback

    def record_warm_cache_hit(self, model_key: str) -> None:
        """Record a media-level cache hit that bypasses the general payload cache."""
        if self.enabled:
            self.usage.record(model=self.model_ids[model_key], cache_status="warm")
