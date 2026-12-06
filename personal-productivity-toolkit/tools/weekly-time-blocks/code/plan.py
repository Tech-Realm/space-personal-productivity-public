#!/usr/bin/env python3
import csv, argparse, datetime as dt, os
ap = argparse.ArgumentParser(); ap.add_argument("tasks"); ap.add_argument("busy"); ap.add_argument("start")
ap.add_argument("--hours", default="9-17"); ap.add_argument("--buffer", type=float, default=1); ap.add_argument("--days", type=int, default=5); ap.add_argument("--ics"); a = ap.parse_args()
h0, h1 = map(int, a.hours.split("-")); d0 = dt.date.fromisoformat(a.start); H = dt.timedelta(hours=1)
busy = [(dt.datetime.fromisoformat(r["date"] + " " + r["start"]), dt.datetime.fromisoformat(r["date"] + " " + r["end"])) for r in csv.DictReader(open(a.busy))]
free = []
for i in range(a.days):
    d = d0 + dt.timedelta(days=i); s = dt.datetime.combine(d, dt.time(h0)); e = dt.datetime.combine(d, dt.time(h1)) - a.buffer * H
    segs = [[s, e]]
    for bs, be in busy:
        segs = [x for seg in segs for x in ([[seg[0], min(seg[1], bs)], [max(seg[0], be), seg[1]]] if bs < seg[1] and be > seg[0] else [seg]) if x[1] - x[0] >= dt.timedelta(minutes=30)]
    free += segs
tasks = sorted(csv.DictReader(open(a.tasks)), key=lambda t: (t["deadline"] or "9999", -int(t["priority"])))
blocks = []
for t in tasks:
    left = float(t["hours"]) * H
    for seg in free:
        if left <= dt.timedelta(0): break
        take = min(left, seg[1] - seg[0])
        if take < dt.timedelta(minutes=30) and take < left: continue
        blocks.append((seg[0], seg[0] + take, t["task"])); seg[0] += take; left -= take
    late = blocks and t["deadline"] and max(b[1] for b in blocks if b[2] == t["task"]).date() > dt.date.fromisoformat(t["deadline"])
    if left > dt.timedelta(0): print("DOES NOT FIT %s: %.1fh left" % (t["task"], left / H))
    elif late: print("LATE %s (after deadline %s)" % (t["task"], t["deadline"]))
for s, e, n in sorted(blocks): print("%s %s-%s %s" % (s.strftime("%a %m-%d"), s.strftime("%H:%M"), e.strftime("%H:%M"), n))
if a.ics:
    os.makedirs(os.path.dirname(a.ics) or ".", exist_ok=True); f = "%Y%m%dT%H%M%S"
    ev = "".join("BEGIN:VEVENT\r\nUID:%s-%d@lp\r\nDTSTAMP:%s\r\nDTSTART:%s\r\nDTEND:%s\r\nSUMMARY:%s\r\nEND:VEVENT\r\n" % (s.strftime(f), i, s.strftime(f), s.strftime(f), e.strftime(f), n) for i, (s, e, n) in enumerate(blocks))
    open(a.ics, "w").write("BEGIN:VCALENDAR\r\nVERSION:2.0\r\nPRODID:-//lp//weekly-time-blocks//EN\r\n" + ev + "END:VCALENDAR\r\n")
