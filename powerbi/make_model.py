"""Splits the filtered postings into a small star schema to load into Power BI."""
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "powerbi" / "data"

p = pd.read_csv(ROOT / "web" / "data_jobs.csv")
p["month_start"] = p["month"] + "-01"
group = ["noc", "pay_min", "pay_max", "pay_period"]
size = p.groupby(group, dropna=False)["posting_id"].transform("size")
p["is_repeated_range"] = (size >= 20) & p["listed_pay"].notna()

totals = pd.DataFrame(json.loads((ROOT / "web" / "data.json").read_text(encoding="utf-8"))["by_month"])
dates = pd.DataFrame({"month_start": totals["month"] + "-01", "year": totals["month"].str[:4],
                      "all_postings": totals["all_postings"].astype(int)})
roles = pd.DataFrame({"role": sorted(p["role"].unique())})
places = pd.DataFrame({"province": sorted(p["province"].dropna().unique())})
fact = p[["posting_id", "month_start", "role", "province", "from_partner_board",
          "is_repeated_range", "listed_pay", "employer_pay", "vacancies"]]

for name, frame in [("fact_postings", fact), ("dim_month", dates), ("dim_role", roles), ("dim_province", places)]:
    frame.to_csv(OUT / f"{name}.csv", index=False, encoding="utf-8")

s = fact[fact.role == "Data scientist"]
print("Postings", len(fact))
print("Median employer pay", fact.employer_pay.median())
print("Median listed pay", fact.listed_pay.median())
print("Partner share", round(fact.from_partner_board.mean(), 3))
print("Data scientist listed, without repeats, employer:",
      s.listed_pay.median(), s[~s.is_repeated_range].listed_pay.median(), s.employer_pay.median())
print("Per 1000, all months", round(1000 * len(fact) / dates.all_postings.sum(), 2))
