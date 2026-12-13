"""Read-only, cutoff-aware access to the challenge SQLite databases."""

from __future__ import annotations

import sqlite3
from datetime import date, timedelta
from pathlib import Path
from typing import Any

from campaign_agent.models import (
    ABTest,
    Ad,
    AdLimit,
    Delivery,
    OutcomeReport,
    Scope,
    SecondaryReport,
    VideoSegment,
)


def _as_date(value: str | None) -> date | None:
    return date.fromisoformat(value) if value else None


class CampaignRepository:
    """A small read-only repository over the eight supplied SQLite files."""

    DATABASES = {
        "case_scopes": "case_scopes.sqlite",
        "ad_limits": "ad_limits.sqlite",
        "ads": "ads.sqlite",
        "delivery_report": "delivery_report.sqlite",
        "outcome_reports": "outcome_reports.sqlite",
        "secondary_reports": "secondary_reports.sqlite",
        "ab_tests": "ab_tests.sqlite",
        "video_segment_metrics": "video_segment_metrics.sqlite",
    }

    def __init__(self, dataset_dir: str | Path, timeout: float = 10.0) -> None:
        self.dataset_dir = Path(dataset_dir)
        self.timeout = timeout

    def _connect(self, database: str) -> sqlite3.Connection:
        if database not in self.DATABASES:
            raise ValueError(f"Unknown challenge database: {database}")
        path = (self.dataset_dir / self.DATABASES[database]).resolve()
        if not path.is_file():
            raise FileNotFoundError(path)
        uri = f"{path.as_uri()}?mode=ro"
        connection = sqlite3.connect(uri, uri=True, timeout=self.timeout)
        connection.row_factory = sqlite3.Row
        for alias, filename in self.DATABASES.items():
            if alias == database:
                continue
            attached = (self.dataset_dir / filename).resolve()
            attached_uri = f"{attached.as_uri()}?mode=ro"
            connection.execute(f"ATTACH DATABASE ? AS {alias}", (attached_uri,))
        connection.execute("PRAGMA query_only = ON")
        return connection

    def _fetchall(self, database: str, sql: str, params: tuple[Any, ...]) -> list[sqlite3.Row]:
        connection = self._connect(database)
        try:
            return connection.execute(sql, params).fetchall()
        finally:
            connection.close()

    def get_scopes(self, case_id: str) -> list[Scope]:
        rows = self._fetchall(
            "case_scopes",
            "SELECT * FROM case_scopes WHERE case_id = ? ORDER BY scope_id",
            (case_id,),
        )
        return [
            Scope(
                scope_id=row["scope_id"], case_id=row["case_id"], country=row["country"],
                region=row["region"], audience=row["audience"], platform=row["platform"],
                channel=row["channel"], device=row["device"], os=row["os"],
                language=row["language"], age_band=row["age_band"],
                eligible=bool(row["eligible"]), max_spend_usd=row["max_spend_usd"],
            )
            for row in rows
        ]

    def get_ads(self, campaign_id: str) -> list[Ad]:
        rows = self._fetchall(
            "ads", "SELECT * FROM ads WHERE campaign_id = ? ORDER BY ad_id", (campaign_id,)
        )
        return [Ad(**dict(row)) for row in rows]

    def get_ad(self, ad_id: str) -> Ad | None:
        rows = self._fetchall("ads", "SELECT * FROM ads WHERE ad_id = ?", (ad_id,))
        return Ad(**dict(rows[0])) if rows else None

    def get_ad_limits(
        self, scope_ids: list[str], as_of: date, ad_ids: list[str] | None = None
    ) -> list[AdLimit]:
        if not scope_ids:
            return []
        scope_marks = ",".join("?" for _ in scope_ids)
        sql = (
            "SELECT * FROM ad_limits WHERE scope_id IN (" + scope_marks + ") "
            "AND effective_on <= ? AND reported_on <= ?"
        )
        params: tuple[Any, ...] = (*scope_ids, as_of.isoformat(), as_of.isoformat())
        if ad_ids is not None:
            if not ad_ids:
                return []
            ad_marks = ",".join("?" for _ in ad_ids)
            sql += f" AND ad_id IN ({ad_marks})"
            params += tuple(ad_ids)
        sql += " ORDER BY scope_id, ad_id, effective_on DESC, reported_on DESC, limit_id"
        rows = self._fetchall("ad_limits", sql, params)
        return [
            AdLimit(
                limit_id=row["limit_id"], scope_id=row["scope_id"], ad_id=row["ad_id"],
                max_spend_usd=row["max_spend_usd"], remaining_capacity=row["remaining_capacity"],
                effective_on=date.fromisoformat(row["effective_on"]),
                reported_on=date.fromisoformat(row["reported_on"]), reason=row["reason"],
            )
            for row in rows
        ]

    def get_deliveries(
        self, case_id: str, campaign_id: str, as_of: date, include_peers: bool = True
    ) -> list[Delivery]:
        source_filter = "" if include_peers else " AND a.ad_source = 'campaign'"
        rows = self._fetchall(
            "delivery_report",
            "SELECT d.*, a.ad_source, a.campaign_id FROM delivery_report AS d "
            "JOIN case_scopes.case_scopes AS s ON s.scope_id = d.scope_id "
            "LEFT JOIN ads.ads AS a ON a.ad_id = d.ad_id "
            "WHERE s.case_id = ? AND d.delivery_date <= ?" + source_filter +
            " ORDER BY d.delivery_date, d.delivery_id",
            (case_id, as_of.isoformat()),
        )
        # campaign_id is intentionally not filtered here: peer ads in eligible case scopes
        # remain available as separately labeled benchmarks.
        return [
            Delivery(
                delivery_id=row["delivery_id"], scope_id=row["scope_id"],
                delivery_date=date.fromisoformat(row["delivery_date"]),
                impressions=row["impressions"], clicks=row["clicks"],
                interactions=row["interactions"], video_starts=row["video_starts"],
                spend_usd=row["spend_usd"], ad_id=row["ad_id"],
                ad_source=row["ad_source"], campaign_id=row["campaign_id"],
                request_campaign_id=campaign_id,
            )
            for row in rows
        ]

    def get_outcomes(self, delivery_ids: list[str], as_of: date) -> list[OutcomeReport]:
        if not delivery_ids:
            return []
        marks = ",".join("?" for _ in delivery_ids)
        rows = self._fetchall(
            "outcome_reports",
            f"SELECT * FROM outcome_reports WHERE delivery_id IN ({marks}) AND reported_on <= ? "
            "ORDER BY delivery_id, reported_on, report_id",
            (*delivery_ids, as_of.isoformat()),
        )
        return [
            OutcomeReport(
                report_id=row["report_id"], delivery_id=row["delivery_id"], event=row["event"],
                stage=row["stage"], count=row["count"],
                reported_on=date.fromisoformat(row["reported_on"]),
                settles_on=_as_date(row["settles_on"]),
                measurement_definition=row["measurement_definition"],
            )
            for row in rows
        ]

    def get_secondary_reports(
        self,
        delivery_ids: list[str],
        as_of: date,
        delivery_dates: dict[str, date] | None = None,
    ) -> list[SecondaryReport]:
        if not delivery_ids:
            return []
        marks = ",".join("?" for _ in delivery_ids)
        rows = self._fetchall(
            "secondary_reports",
            f"SELECT secondary_reports.*, d.delivery_date AS delivery_date "
            f"FROM secondary_reports JOIN delivery_report.delivery_report AS d "
            f"ON d.delivery_id = secondary_reports.delivery_id "
            f"WHERE secondary_reports.delivery_id IN ({marks}) "
            "AND secondary_reports.reported_on <= ? AND d.delivery_date <= ? "
            "ORDER BY secondary_reports.delivery_id, secondary_reports.reported_on, "
            "secondary_reports.report_id",
            (*delivery_ids, as_of.isoformat(), as_of.isoformat()),
        )
        delivery_dates = delivery_dates or {}
        result: list[SecondaryReport] = []
        for row in rows:
            delivery_date = delivery_dates.get(row["delivery_id"])
            if delivery_date is None:
                delivery_date = date.fromisoformat(row["delivery_date"])
            days = row["window_days"] or 0
            result.append(
                SecondaryReport(
                    report_id=row["report_id"], delivery_id=row["delivery_id"],
                    metric=row["metric"], numerator=row["numerator"],
                    denominator=row["denominator"], window_days=row["window_days"],
                    reported_on=date.fromisoformat(row["reported_on"]),
                    settles_on=_as_date(row["settles_on"]),
                    review_window_ends_on=delivery_date + timedelta(days=days),
                )
            )
        return result

    def get_ab_tests(self, delivery_ids: list[str], as_of: date) -> list[ABTest]:
        if not delivery_ids:
            return []
        marks = ",".join("?" for _ in delivery_ids)
        rows = self._fetchall(
            "ab_tests",
            f"SELECT * FROM ab_tests WHERE delivery_id IN ({marks}) AND reported_on <= ? "
            "ORDER BY comparison_id, arm_id, delivery_id",
            (*delivery_ids, as_of.isoformat()),
        )
        return [
            ABTest(
                comparison_id=row["comparison_id"], arm_id=row["arm_id"],
                delivery_id=row["delivery_id"], assignment_method=row["assignment_method"],
                changed_element=row["changed_element"], held_fixed=row["held_fixed"],
                reported_on=date.fromisoformat(row["reported_on"]),
            )
            for row in rows
        ]

    def get_video_segments(self, delivery_ids: list[str], as_of: date) -> list[VideoSegment]:
        if not delivery_ids:
            return []
        marks = ",".join("?" for _ in delivery_ids)
        rows = self._fetchall(
            "video_segment_metrics",
            f"SELECT * FROM video_segment_metrics WHERE delivery_id IN ({marks}) "
            "AND reported_on <= ? ORDER BY delivery_id, segment_start_ms, segment_report_id",
            (*delivery_ids, as_of.isoformat()),
        )
        return [
            VideoSegment(
                segment_report_id=row["segment_report_id"], delivery_id=row["delivery_id"],
                segment_start_ms=row["segment_start_ms"], segment_end_ms=row["segment_end_ms"],
                playbacks_at_start=row["playbacks_at_start"],
                playbacks_at_end=row["playbacks_at_end"], cta_clicks=row["cta_clicks"],
                reported_on=date.fromisoformat(row["reported_on"]),
            )
            for row in rows
        ]
