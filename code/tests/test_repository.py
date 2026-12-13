"""Cutoff-aware retrieval behavior against the supplied read-only databases."""

import sqlite3
from datetime import date, timedelta

from campaign_agent.loaders import load_marketing_requests
from campaign_agent.models import OutcomeReport, SecondaryReport
from campaign_agent.repository import CampaignRepository


def test_post_cutoff_reports_are_not_retrieved(repository_root) -> None:
    outcome_db = repository_root / "dataset" / "outcome_reports.sqlite"
    with sqlite3.connect(f"file:{outcome_db.as_posix()}?mode=ro", uri=True) as connection:
        delivery_id, reported_on = connection.execute(
            "SELECT delivery_id, reported_on FROM outcome_reports "
            "ORDER BY reported_on, report_id LIMIT 1"
        ).fetchone()
    cutoff = date.fromisoformat(reported_on) - timedelta(days=1)
    repository = CampaignRepository(repository_root / "dataset")
    rows = repository.get_outcomes([delivery_id], cutoff)
    assert rows == []


def test_secondary_publication_date_is_cut_off_and_review_window_is_reported(
    repository_root,
) -> None:
    secondary_db = repository_root / "dataset" / "secondary_reports.sqlite"
    with sqlite3.connect(f"file:{secondary_db.as_posix()}?mode=ro", uri=True) as connection:
        delivery_id, reported_on = connection.execute(
            "SELECT delivery_id, reported_on FROM secondary_reports "
            "ORDER BY reported_on, report_id LIMIT 1"
        ).fetchone()
    publication_date = date.fromisoformat(reported_on)
    repository = CampaignRepository(repository_root / "dataset")
    previous_day = publication_date - timedelta(days=1)
    assert repository.get_secondary_reports([delivery_id], previous_day) == []
    reports = repository.get_secondary_reports([delivery_id], publication_date)
    assert reports
    assert all(report.reported_on <= publication_date for report in reports)
    assert all(report.review_window_ends_on >= report.reported_on for report in reports)


def test_delivery_cutoff_and_current_request_campaign_are_preserved(repository_root) -> None:
    request = load_marketing_requests(repository_root / "dataset")[0]
    repository = CampaignRepository(repository_root / "dataset")
    assert repository.get_deliveries(request.case_id, request.campaign_id, date(2000, 1, 1)) == []


def test_settlement_and_review_cutoffs_gate_confirmation() -> None:
    outcome = OutcomeReport(
        report_id="example", delivery_id="delivery", event="event", stage="outcome",
        count=1, reported_on=date(2026, 6, 1), settles_on=date(2026, 6, 5),
        measurement_definition=None,
    )
    assert not outcome.is_confirmed(date(2026, 6, 4))
    assert outcome.is_confirmed(date(2026, 6, 5))
    secondary = SecondaryReport(
        report_id="example", delivery_id="delivery", metric="rate", numerator=1,
        denominator=10, window_days=7, reported_on=date(2026, 6, 3), settles_on=None,
        review_window_ends_on=date(2026, 6, 7),
    )
    assert not secondary.is_confirmed(date(2026, 6, 6))
    assert secondary.is_confirmed(date(2026, 6, 7))


def test_peer_and_client_ads_remain_distinguishable(repository_root) -> None:
    dataset = repository_root / "dataset"
    ads_uri = f"file:{(dataset / 'ads.sqlite').as_posix()}?mode=ro"
    with sqlite3.connect(ads_uri, uri=True) as connection:
        peer_id = connection.execute(
            "SELECT ad_id FROM ads WHERE ad_source = ? ORDER BY ad_id LIMIT 1", ("peer",)
        ).fetchone()[0]
        campaign_id = connection.execute(
            "SELECT campaign_id FROM ads WHERE ad_source = ? ORDER BY campaign_id LIMIT 1",
            ("campaign",),
        ).fetchone()[0]
    repository = CampaignRepository(dataset)
    peer = repository.get_ad(peer_id)
    campaign_ads = repository.get_ads(campaign_id)
    assert peer is not None and not peer.is_client_campaign
    assert campaign_ads and all(ad.is_client_campaign for ad in campaign_ads)


def test_delivery_retrieval_joins_read_only_scope_and_ad_databases(repository_root) -> None:
    repository = CampaignRepository(repository_root / "dataset")
    request = load_marketing_requests(repository_root / "dataset")[0]
    rows = repository.get_deliveries(
        request.case_id, request.campaign_id, date(2026, 12, 31)
    )
    assert all(row.delivery_date <= date(2026, 12, 31) for row in rows)
    assert all(row.ad_source is not None for row in rows)


def test_all_evidence_retrieval_methods_respect_request_cutoff(repository_root) -> None:
    request = load_marketing_requests(repository_root / "dataset")[0]
    repository = CampaignRepository(repository_root / "dataset")
    scopes = repository.get_scopes(request.case_id)
    ads = repository.get_ads(request.campaign_id)
    limits = repository.get_ad_limits(
        [scope.scope_id for scope in scopes],
        request.as_of,
        [ad.ad_id for ad in ads],
    )
    deliveries = repository.get_deliveries(request.case_id, request.campaign_id, request.as_of)
    delivery_ids = [delivery.delivery_id for delivery in deliveries]
    delivery_dates = {delivery.delivery_id: delivery.delivery_date for delivery in deliveries}
    outcomes = repository.get_outcomes(delivery_ids, request.as_of)
    secondary = repository.get_secondary_reports(delivery_ids, request.as_of, delivery_dates)
    tests = repository.get_ab_tests(delivery_ids, request.as_of)
    segments = repository.get_video_segments(delivery_ids, request.as_of)

    assert all(limit.effective_on <= request.as_of for limit in limits)
    assert all(limit.reported_on <= request.as_of for limit in limits)
    assert all(delivery.delivery_date <= request.as_of for delivery in deliveries)
    assert all(report.reported_on <= request.as_of for report in outcomes + secondary)
    assert all(test.reported_on <= request.as_of for test in tests)
    assert all(segment.reported_on <= request.as_of for segment in segments)
