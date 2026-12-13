"""Request-specific commercial and counting-rule extraction."""

from __future__ import annotations

from typing import Any

from campaign_agent.llm import LLMGateway

QUESTION_RULES_SCHEMA: dict[str, Any] = {
    "type": "object",
    "additionalProperties": False,
    "required": [
        "commercial_terms", "counting_rules", "attribution_conditions",
        "market_instructions", "test_terms", "ambiguities",
    ],
    "properties": {
        "commercial_terms": {
            "type": "array",
            "items": {
                "type": "object", "additionalProperties": False,
                "required": ["subject", "value", "unit", "effective_date", "source_text"],
                "properties": {
                    "subject": {"type": ["string", "null"]},
                    "value": {"type": ["number", "null"]},
                    "unit": {"type": ["string", "null"]},
                    "effective_date": {"type": ["string", "null"]},
                    "source_text": {"type": ["string", "null"]},
                },
            },
        },
        "counting_rules": {"type": "array", "items": {"type": "string"}},
        "attribution_conditions": {"type": "array", "items": {"type": "string"}},
        "market_instructions": {"type": "array", "items": {"type": "string"}},
        "test_terms": {
            "type": "object", "additionalProperties": False,
            "required": ["arm_prices_usd", "one_time_fees_usd", "deadline", "timing"],
            "properties": {
                "arm_prices_usd": {"type": "array", "items": {"type": "number"}},
                "one_time_fees_usd": {"type": "number"},
                "deadline": {"type": ["string", "null"]},
                "timing": {"type": ["string", "null"]},
            },
        },
        "ambiguities": {"type": "array", "items": {"type": "string"}},
    },
}

EMPTY_RULES: dict[str, Any] = {
    "commercial_terms": [],
    "counting_rules": [],
    "attribution_conditions": [],
    "market_instructions": [],
    "test_terms": {
        "arm_prices_usd": [], "one_time_fees_usd": 0, "deadline": None, "timing": None,
    },
    "ambiguities": [],
}


def parse_question_rules(question: str, gateway: LLMGateway) -> dict[str, Any]:
    """Parse exact request language; cache key includes question text and prompt fingerprint."""
    result = gateway.run_json(
        prompt_file="question_rules.md",
        payload={"question": question},
        schema=QUESTION_RULES_SCHEMA,
        fallback=EMPTY_RULES.copy(),
        model_key="request_rules",
    )
    return result
