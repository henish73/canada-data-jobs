"""Checks on the built numbers. Run python src/build.py first."""
import json
from pathlib import Path

import pandas as pd

WEB = Path(__file__).resolve().parents[1] / "web"
DATA = json.loads((WEB / "data.json").read_text(encoding="utf-8"))
JOBS = pd.read_csv(WEB / "data_jobs.csv")


def test_every_month_since_january_2025_is_present():
    months = [row["month"] for row in DATA["by_month"]]
    expected = pd.period_range("2025-01", months[-1], freq="M").astype(str).tolist()
    assert months == expected


def test_one_row_per_posting():
    assert JOBS.posting_id.is_unique
    assert len(JOBS) == DATA["summary"]["postings"]


def test_role_and_month_totals_add_up():
    assert sum(row["postings"] for row in DATA["pay_by_role"]) == len(JOBS)
    assert sum(row["data_postings"] for row in DATA["by_month"]) == len(JOBS)


def test_employer_pay_never_comes_from_partner_boards():
    assert JOBS.loc[JOBS.from_partner_board, "employer_pay"].isna().all()
    assert JOBS.employer_pay.dropna().between(25_000, 300_000).all()
