"""Download every monthly Job Bank CSV from 2025 onwards into data/raw."""
import json
import re
import urllib.request
from pathlib import Path

PACKAGE = "https://open.canada.ca/data/api/action/package_show?id=ea639e28-c0fc-48bf-b5dd-b8899bd43072"
RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
MONTHS = dict(jan=1, january=1, feb=2, february=2, mar=3, march=3, apr=4, april=4, may=5, june=6, july=7,
              aug=8, august=8, sept=9, september=9, oct=10, october=10, nov=11, november=11, dec=12, december=12)


def main() -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(PACKAGE, timeout=60) as response:
        resources = json.load(response)["result"]["resources"]
    for item in resources:
        found = re.search(r"job-postings-en-([a-z]+)(\d{4})[^/]*\.csv$", item["url"])
        if not found or found[1] not in MONTHS or int(found[2]) < 2025:
            continue
        target = RAW / f"{found[2]}-{MONTHS[found[1]]:02d}.csv"
        if target.exists():
            continue
        url = item["url"] if item["url"].startswith("http") else "https://open.canada.ca" + item["url"]
        print("downloading", target.name)
        urllib.request.urlretrieve(url, target)


if __name__ == "__main__":
    main()
