#!/usr/bin/env python3
import os, sys, hashlib, collections, tempfile
args = [x for x in sys.argv[1:] if not x.startswith("--")]; mins = int(sys.argv[sys.argv.index("--min-size") + 1]) if "--min-size" in sys.argv else 1
if "--selftest" in sys.argv:
    r = tempfile.mkdtemp(); os.makedirs(os.path.join(r, "sub"))
    for p, c in (("a.txt", "A" * 100), ("sub/a2.txt", "A" * 100), ("sub/a3.txt", "A" * 100), ("b.bin", "B" * 50), ("b2.bin", "B" * 50), ("u.txt", "C" * 100)):
        open(os.path.join(r, p), "w").write(c)
    args = [r]
by = collections.defaultdict(list); seen = set()
for root in args:
    for d, dirs, fs in os.walk(root):
        dirs[:] = [x for x in dirs if not x.startswith(".")]
        for f in fs:
            p = os.path.join(d, f); st = os.lstat(p)
            if not os.path.isfile(p) or os.path.islink(p) or st.st_size < mins or (st.st_dev, st.st_ino) in seen: continue
            seen.add((st.st_dev, st.st_ino)); by[st.st_size].append(p)
groups = []
for size, ps in by.items():
    if len(ps) < 2: continue
    h = collections.defaultdict(list)
    for p in ps:
        x = hashlib.sha256()
        with open(p, "rb") as fh:
            for ch in iter(lambda: fh.read(1 << 20), b""): x.update(ch)
        h[x.hexdigest()].append(p)
    groups += [(size, sorted(v)) for v in h.values() if len(v) > 1]
waste = 0
for size, ps in sorted(groups, key=lambda g: -g[0] * (len(g[1]) - 1)):
    waste += size * (len(ps) - 1); print("== %d bytes x %d  keep: %s" % (size, len(ps), os.path.basename(ps[0])))
    for p in ps[1:]: print("   dup:", p if "--selftest" not in sys.argv else os.path.relpath(p, args[0]))
print("groups=%d wasted_bytes=%d" % (len(groups), waste))
