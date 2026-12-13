"""Shared test fixtures."""

import sys
from pathlib import Path

import pytest

CODE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CODE_DIR))


@pytest.fixture
def repository_root() -> Path:
    return Path(__file__).resolve().parents[2]


class FakeCompletions:
    def __init__(self, responses: list[str]) -> None:
        self.responses = responses
        self.calls: list[dict] = []

    def create(self, **kwargs):
        self.calls.append(kwargs)
        content = self.responses.pop(0)
        return type(
            "FakeResponse",
            (),
            {
                "choices": [type("Choice", (), {
                    "message": type("Message", (), {"content": content})()
                })()],
                "usage": type("Usage", (), {
                    "prompt_tokens": 12, "completion_tokens": 5
                })(),
            },
        )()


class FakeOpenAIClient:
    def __init__(self, responses: list[str]) -> None:
        self.completions = FakeCompletions(responses)
        self.chat = type(
            "Chat",
            (),
            {"completions": self.completions},
        )()


@pytest.fixture
def fake_openai_client():
    def factory(responses: list[str]) -> FakeOpenAIClient:
        return FakeOpenAIClient(responses)

    return factory
