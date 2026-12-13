from campaign_agent.agent import (
    question_requests_creative_detail,
    question_requests_distribution,
)


def test_distribution_requires_explicit_multi_scope_language():
    assert question_requests_distribution("Spread the budget across markets")
    assert question_requests_distribution("Allocate to each eligible placement")
    assert not question_requests_distribution("Which placement should receive the budget?")


def test_creative_guidance_is_request_driven():
    assert question_requests_creative_detail("Which video opening should we change?")
    assert question_requests_creative_detail("Design a controlled variant test")
    assert not question_requests_creative_detail("How many conversions were confirmed?")
