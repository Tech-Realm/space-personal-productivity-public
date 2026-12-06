#!/usr/bin/env python3
import csv, sys, re, collections, statistics, datetime as dt
g = collections.defaultdict(list)
for r in csv.DictReader(open(sys.argv[1])):
    amt = float(r["amount"])
    if amt >= 0: continue
    g[re.sub(r"[\d#*]+", "", r["description"].upper()).strip()].append((dt.date.fromisoformat(r["date"]), -amt))
found = 0
for name, xs in sorted(g.items()):
    if len(xs) < 3: continue
    xs.sort(); gaps = [(b[0] - a[0]).days for a, b in zip(xs, xs[1:])]; med = statistics.median(gaps)
    cad = next((c for c, d in (("weekly", 7), ("monthly", 30), ("yearly", 365)) if abs(med - d) <= 5), None)
    if not cad: continue
    amts = [a for _, a in xs]; per = {"weekly": 52, "monthly": 12, "yearly": 1}[cad]; found += 1
    rise = " PRICE UP %.2f -> %.2f" % (amts[-2], amts[-1]) if amts[-1] > amts[-2] * 1.01 else ""
    print("%-12s %-8s last %.2f range %.2f-%.2f yearly ~%.0f%s" % (name, cad, amts[-1], min(amts), max(amts), amts[-1] * per, rise))
print("recurring=%d" % found)
