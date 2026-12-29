"""Reproduce the descriptive ORR Table 3.1 results."""
from collections import Counter
from csv import DictReader
from datetime import date
from pathlib import Path

with (Path(__file__).parent / "rail-disrupted-days.csv").open(newline="", encoding="utf-8") as f:
    rows = [(date.fromisoformat(r["date"]), float(r["cancellation_rate_pct"]),
             r["selected_issue_mention"]) for r in DictReader(f)]
assert len(rows) == len({d for d, _, _ in rows}) == 31
assert all(date(2026, 7, 1) <= d <= date(2026, 9, 30) and r >= 5
           for d, r, _ in rows)
counts = Counter(c for _, _, c in rows)
months = Counter(d.strftime("%Y-%m") for d, _, _ in rows)
assert counts == {"fixed": 13, "fire": 8, "derail": 2, "other": 8}
assert months == {"2026-07": 10, "2026-08": 16, "2026-09": 5}
highest = sorted(rows, key=lambda row: row[1], reverse=True)[:2]
assert [(r, c) for _, r, c in highest] == [(11.9, "derail"), (10.1, "derail")]
print("Total:", len(rows))
print("Selected issue mentions:", dict(counts))
print("Monthly counts:", dict(sorted(months.items())))
print("Highest daily rates:", [(str(d), r, c) for d, r, c in highest])
