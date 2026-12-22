"""Load the monthly files, run the SQL in sql/, and write the numbers the web page reads."""
import json
from pathlib import Path

import duckdb
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
COLUMNS = ["WIC Job Location Snapshot ID", "Job Title", "NOC21 Code", "Province/Territory", "City",
           "External Indicator", "Experience Level", "Salary Per", "Salary Minimum", "Salary Maximum",
           "Vacancy Count"]


def load(con: duckdb.DuckDBPyConnection, raw: Path) -> None:
    files = sorted(raw.glob("*.csv"))
    if not files:
        raise SystemExit("No files in data/raw. Run python src/fetch.py first.")
    totals = []
    for i, path in enumerate(files):
        frame = pd.read_csv(path, sep="\t", encoding="utf-16", dtype=str, usecols=COLUMNS)
        frame["month"] = path.stem
        totals.append((path.stem, len(frame)))
        verb = "CREATE TABLE raw_postings AS" if i == 0 else "INSERT INTO raw_postings BY NAME"
        con.execute(f"{verb} SELECT * FROM frame")
    month_totals = pd.DataFrame(totals, columns=["month", "all_postings"])
    con.execute("CREATE TABLE month_totals AS SELECT * FROM month_totals")


def query(con: duckdb.DuckDBPyConnection, name: str) -> list[dict]:
    frame = con.execute((ROOT / "sql" / f"{name}.sql").read_text(encoding="utf-8")).df()
    return json.loads(frame.to_json(orient="records"))


def main() -> None:
    con = duckdb.connect()
    load(con, ROOT / "data" / "raw")
    con.execute((ROOT / "sql" / "01_postings.sql").read_text(encoding="utf-8"))
    summary = con.execute("""
        SELECT count(*) AS postings, count(employer_pay) AS with_pay, round(median(employer_pay)) AS median_pay,
               round(median(listed_pay)) AS median_pay_all_listings,
               count(*) FILTER (WHERE experience <> 'NA') AS with_experience,
               count(*) FILTER (WHERE from_partner_board) AS from_partner_boards,
               count(*) FILTER (WHERE yearly_pay_raw IS NOT NULL AND listed_pay IS NULL) AS pay_left_out,
               count(DISTINCT posting_id) AS unique_ids, min(month) AS first_month, max(month) AS last_month,
               (SELECT sum(all_postings) FROM month_totals) AS all_postings,
               (SELECT count(*) FROM month_totals) AS months
        FROM postings""").df().to_json(orient="records")
    data = {
        "summary": json.loads(summary)[0],
        "by_month": query(con, "02_by_month"),
        "pay_by_role": query(con, "03_pay_by_role"),
        "by_province": query(con, "04_by_province"),
        "experience": query(con, "05_experience"),
        "repeated_ranges": query(con, "06_repeated_ranges"),
    }
    (ROOT / "web" / "data.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    con.execute(f"COPY (SELECT * EXCLUDE (yearly_pay_raw) FROM postings ORDER BY month, posting_id) "
                f"TO '{(ROOT / 'web' / 'data_jobs.csv').as_posix()}' (HEADER)")
    print(json.dumps(data["summary"]))


if __name__ == "__main__":
    main()
