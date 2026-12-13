"""Request loader behavior."""

from campaign_agent.loaders import case_id_sort_key, load_marketing_requests


def test_case_ids_sort_by_numeric_suffix() -> None:
    values = ["case_100", "case_9", "case_99", "case_10"]
    assert sorted(values, key=case_id_sort_key) == ["case_9", "case_10", "case_99", "case_100"]


def test_scored_requests_are_naturally_sorted(repository_root) -> None:
    requests = load_marketing_requests(repository_root / "dataset")
    suffixes = [int(request.case_id.rsplit("_", maxsplit=1)[1]) for request in requests]
    assert suffixes == sorted(suffixes)
    assert len(requests) == 500
