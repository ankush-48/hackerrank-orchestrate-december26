"""Parser for campaign briefs in the supplied Markdown format."""

from __future__ import annotations

import re
from pathlib import Path

from campaign_agent.models import CampaignBrief

_CAMPAIGN_ID = re.compile(r"\*\*Campaign ID\*\*\s*\x60([^\x60]+)\x60", re.IGNORECASE)
_MONEY = re.compile(r"USD\s*([\d,]+(?:\.\d+)?)", re.IGNORECASE)


def _section(text: str, heading: str) -> str:
    match = re.search(
        rf"^##\s+{re.escape(heading)}\s*$\n(.*?)(?=^##\s+|\Z)",
        text,
        re.IGNORECASE | re.MULTILINE | re.DOTALL,
    )
    return match.group(1).strip() if match else ""


def _field(section: str, label: str) -> str | None:
    match = re.search(rf"^\s*-\s*\*\*{re.escape(label)}\*\*\s*(.+?)\s*$", section, re.I | re.M)
    return match.group(1).strip() if match else None


def _amount(section: str, label: str) -> float | None:
    value = _field(section, label)
    if not value:
        return None
    match = _MONEY.search(value)
    return float(match.group(1).replace(",", "")) if match else None


def _named_constraint(line: str) -> bool:
    terms = (
        r"\b(secondary|limit|maximum|no more than|at most|protect|"
        r"return rate|failure rate|cancellation)\b"
    )
    return bool(re.search(terms, line, re.I))


def parse_campaign_brief(path: str | Path) -> CampaignBrief:
    """Parse campaign identity, goal, audience, success criteria, budget, and constraints."""
    brief_path = Path(path)
    text = brief_path.read_text(encoding="utf-8-sig")
    title_match = re.search(r"^#\s+(.+?)\s*$", text, re.MULTILINE)
    if not title_match:
        raise ValueError(f"Brief has no title: {brief_path}")
    title = title_match.group(1).strip()
    client_name = title.split(" · ", maxsplit=1)[0].strip()
    campaign_match = _CAMPAIGN_ID.search(text)
    if not campaign_match:
        raise ValueError(f"Brief has no Campaign ID: {brief_path}")

    about = _section(text, "What the campaign is about")
    criteria = _section(text, "Success criteria")
    budget = _section(text, "Budget")
    constraints = tuple(
        line.strip().lstrip("-").strip()
        for line in text.splitlines()
        if line.strip().startswith("-") and _named_constraint(line)
    )
    deadline = _field(budget, "Decision deadline")
    audience_match = re.search(
        r"(?:target audience|audience)\s*:?\s*(.+?)(?:[.!\n]|$)", about, re.I
    )

    return CampaignBrief(
        campaign_id=campaign_match.group(1),
        client_name=client_name,
        title=title,
        goal=about,
        target_audience=audience_match.group(1).strip() if audience_match else about,
        primary_metric=_field(criteria, "Primary metric") or "",
        qualifying_outcome=_field(criteria, "Qualifying outcome") or "",
        total_budget_usd=_amount(budget, "Total budget"),
        testing_allowance_usd=_amount(budget, "Testing allowance"),
        deadline=deadline,
        secondary_constraints=constraints,
        source_path=brief_path.as_posix(),
    )


def load_campaign_briefs(directory: str | Path) -> dict[str, CampaignBrief]:
    """Parse all Markdown briefs and index them by campaign ID."""
    brief_dir = Path(directory)
    briefs = [parse_campaign_brief(path) for path in sorted(brief_dir.glob("*.md"))]
    result = {brief.campaign_id: brief for brief in briefs}
    if len(result) != len(briefs):
        raise ValueError(f"Duplicate campaign ID found in briefs under {brief_dir}")
    return result
