# Day 1: read one day of logs of your service and count what is in them.
MY_SET = 1   # your set number (ByteClass shows it)
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # so Python finds ops_data.py in your repo
import ops_data as O
from collections import Counter

S = O.service(MY_SET)
O.write(MY_SET)                                   # makes data/access.log, data/error.log, data/deploys.txt
lines = open("data/access.log", encoding="utf-8").read().splitlines()
reqs = [O.parse(l) for l in lines]
print(f"Service: {S['name']} ({S['biz']}, {S['city']}), day {O.DAY}")
print("First line:", lines[0])
print("Requests:", len(reqs))
print("Per path:", dict(Counter(r["path"] for r in reqs).most_common()))
codes = Counter(r["status"] for r in reqs)
print("Status codes:", dict(sorted(codes.items())))
errs = open("data/error.log", encoding="utf-8").read().splitlines()
print("Error log lines:", len(errs))
print(f"Summary: {len(reqs)} requests, {sum(v for k, v in codes.items() if k >= 500)} errors (5xx), {len(errs)} error log lines")