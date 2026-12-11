"""Read Locust's CSV and check it against targets (Day 28). Run after the load test:
    python performance/summarise_results.py reports/load_stats.csv
"""
import csv
import sys

P95_TARGET_MS = 1500
ERROR_TARGET = 0.01

path = sys.argv[1] if len(sys.argv) > 1 else "reports/load_stats.csv"
with open(path, newline="", encoding="utf-8") as f:
    rows = [r for r in csv.DictReader(f) if r["Name"] != "Aggregated"]

ok = True
print(f"{'Endpoint':22} {'Requests':>8} {'Fail %':>7} {'Median':>7} {'P95':>7} {'P99':>7}")
for r in rows:
    count, failures = int(r["Request Count"]), int(r["Failure Count"])
    fail_rate = failures / count if count else 0
    p95 = float(r["95%"])
    print(f"{r['Name']:22} {count:8} {fail_rate:7.1%} {float(r['Median Response Time']):7.0f} "
          f"{p95:7.0f} {float(r['99%']):7.0f}")
    if p95 > P95_TARGET_MS or fail_rate > ERROR_TARGET:
        ok = False
print(f"\nTarget: P95 < {P95_TARGET_MS} ms and errors < {ERROR_TARGET:.0%} -> {'MET' if ok else 'NOT MET'}")
sys.exit(0 if ok else 1)
