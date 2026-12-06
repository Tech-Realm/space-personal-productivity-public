#!/usr/bin/env python3
import csv, sys, argparse, datetime as dt
ap = argparse.ArgumentParser(); ap.add_argument("log"); ap.add_argument("habits"); ap.add_argument("--today"); a = ap.parse_args()
today = dt.date.fromisoformat(a.today) if a.today else dt.date.today()
done = {(r["habit"], dt.date.fromisoformat(r["date"])) for r in csv.DictReader(open(a.log))}
DN = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]
for h in csv.DictReader(open(a.habits)):
    days = set(range(7)) if h["days"] == "daily" else {DN.index(x) for x in h["days"].split(";")}
    first = min((d for (n, d) in done if n == h["habit"]), default=today)
    sched = [first + dt.timedelta(days=i) for i in range((today - first).days + 1) if (first + dt.timedelta(days=i)).weekday() in days]
    if sched and sched[-1] == today and (h["habit"], today) not in done: sched = sched[:-1]
    cur = 0
    for d in reversed(sched):
        if (h["habit"], d) in done: cur += 1
        else: break
    best = run = 0
    for d in sched:
        run = run + 1 if (h["habit"], d) in done else 0; best = max(best, run)
    last = [d for d in sched if d > today - dt.timedelta(days=28)]
    rate = 100 * sum((h["habit"], d) in done for d in last) / len(last) if last else 0
    print("%-8s current=%d longest=%d last28=%.0f%%" % (h["habit"], cur, best, rate))
