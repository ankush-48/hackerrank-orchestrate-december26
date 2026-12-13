"""Campaign brief parsing behavior."""

from campaign_agent.briefs import load_campaign_briefs


def test_all_campaign_briefs_parse(repository_root) -> None:
    briefs = load_campaign_briefs(repository_root / "dataset" / "campaign_briefs")
    assert len(briefs) == 30
    assert all(brief.campaign_id == campaign_id for campaign_id, brief in briefs.items())
    assert all(brief.client_name and brief.title and brief.goal for brief in briefs.values())
    assert all(brief.primary_metric and brief.qualifying_outcome for brief in briefs.values())
    assert all(brief.total_budget_usd is not None for brief in briefs.values())


def test_brief_metadata_is_extracted_without_client_name_rules(repository_root) -> None:
    briefs = load_campaign_briefs(repository_root / "dataset" / "campaign_briefs")
    assert all(brief.source_path.endswith(".md") for brief in briefs.values())
    assert all(brief.deadline for brief in briefs.values())
