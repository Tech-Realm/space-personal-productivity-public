#!/usr/bin/env python3
import csv, sys, argparse, collections
ap = argparse.ArgumentParser(); ap.add_argument("tx"); ap.add_argument("rules"); ap.add_argument("--budget"); ap.add_argument("--cols", default="date,description,amount"); a = ap.parse_args()
cd, cdesc, camt = a.cols.split(",")
rules = [(r["keyword"].upper(), r["category"]) for r in csv.DictReader(open(a.rules))]
budget = {r["category"]: float(r["monthly"]) for r in csv.DictReader(open(a.budget))} if a.budget else {}
m = collections.defaultdict(lambda: collections.defaultdict(float))
for r in csv.DictReader(open(a.tx)):
    amt = float(r[camt]); mon = r[cd][:7]; d = r[cdesc].upper()
    cat = next((c for k, c in rules if k in d), "income" if amt > 0 else "uncategorised")
    m[mon][cat] += amt
for mon in sorted(m):
    net = sum(m[mon].values()); print("== %s net %.2f" % (mon, net))
    for cat, v in sorted(m[mon].items()):
        flag = " OVER budget %.2f" % budget[cat] if cat in budget and -v > budget[cat] else ""
        print("  %-14s %9.2f%s" % (cat, v, flag))
