# Day 3: latency percentiles. The average hides slow users: p95 = 95 % of requests were faster than this.
MY_SET = 1   # your set number (ByteClass shows it)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # so Python finds ops_data.py in your repo
import ops_data as O
from collections import defaultdict


def pct(vals, p):
    v = sorted(vals); return v[min(len(v) - 1, int(len(v) * p / 100))]


acc, _, _ = O.logs(MY_SET)
by_h = defaultdict(list)
for l in acc:
    r = O.parse(l); by_h[r["minute"] // 60].append(r["ms"])
print("Hour    avg   p50   p95   p99  (ms)")
for h in range(24):
    v = by_h[h]
    print(f"{h:02d}:00 {sum(v) // len(v):>5} {pct(v, 50):>5} {pct(v, 95):>5} {pct(v, 99):>5}")
allv = [x for v in by_h.values() for x in v]
slow = max(range(24), key=lambda h: pct(by_h[h], 95))
print(f"Summary: day p95 {pct(allv, 95)} ms; slowest hour {slow:02d}:00 (p95 {pct(by_h[slow], 95)} ms)")
