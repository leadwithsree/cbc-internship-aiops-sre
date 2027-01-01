# Day 2: error rate per hour. 5xx = the server failed. Find the worst hour.
MY_SET = 1   # your set number (ByteClass shows it)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # so Python finds ops_data.py in your repo
import ops_data as O
from collections import defaultdict

acc, _, _ = O.logs(MY_SET)
tot, bad = defaultdict(int), defaultdict(int)
for l in acc:
    r = O.parse(l); h = r["minute"] // 60
    tot[h] += 1; bad[h] += r["status"] >= 500
print("Hour  Requests  5xx  Error %")
for h in range(24):
    pct = 100 * bad[h] / tot[h]
    print(f"{h:02d}:00 {tot[h]:>8} {bad[h]:>4} {pct:>7.1f} {'#' * int(pct)}")
worst = max(range(24), key=lambda h: bad[h] / tot[h])
print(f"Summary: worst hour {worst:02d}:00 with {100 * bad[worst] / tot[worst]:.1f} % errors")
