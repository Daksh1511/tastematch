"""Offline companion analysis. Run with Python 3.10 or newer."""
from pathlib import Path
import csv
with Path(__file__).with_name("comparison.csv").open(newline="") as file:
    values={r["group"]:float(r["value"]) for r in csv.DictReader(file)}

from math import ceil
def nearest_rank(series,p):
    if not 0<p<=1 or not series:
        raise ValueError("Supply timings and a percentile in (0,1]")
    return sorted(series)[ceil(len(series)*p)-1]

# Boundary check with synthetic timings. The CSV contains archived p95s.
assert nearest_rank(list(range(1,61)),.95)==57
for name,v in values.items():
    print(f"{name}: {v:.2f} ms recorded p95, {v/values['semantic']:.2f} times the semantic p95")
print(f"Empty response rate: {6/60:.0%}")
