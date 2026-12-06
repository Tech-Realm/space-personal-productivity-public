#!/usr/bin/env python3
import os, sys, shutil, time, shlex, tempfile
TYPES = {"documents": "pdf doc docx txt md rtf odt xls xlsx csv ppt pptx key pages numbers", "images": "jpg jpeg png gif heic webp svg tiff",
         "audio": "mp3 wav m4a flac aac ogg", "video": "mp4 mov mkv avi webm", "archives": "zip tar gz tgz rar 7z", "installers": "dmg pkg exe msi deb",
         "code": "py js ts json html css sh ipynb"}
EXT = {e: t for t, es in TYPES.items() for e in es.split()}
def plan(root):
    out = []
    for n in sorted(os.listdir(root)):
        p = os.path.join(root, n)
        if n.startswith(".") or not os.path.isfile(p) or n.endswith((".crdownload", ".part")): continue
        t = EXT.get(n.rsplit(".", 1)[-1].lower() if "." in n else "", "other")
        dest = os.path.join(root, t, time.strftime("%Y", time.localtime(os.path.getmtime(p))))
        out.append((p, dest))
    return out
def apply(root, moves):
    undo = ["#!/bin/sh"]
    for src, dd in moves:
        os.makedirs(dd, exist_ok=True); base, ext = os.path.splitext(os.path.basename(src)); dst = os.path.join(dd, base + ext); i = 1
        while os.path.exists(dst): dst = os.path.join(dd, "%s (%d)%s" % (base, i, ext)); i += 1
        shutil.move(src, dst); undo.append("mv %s %s" % (shlex.quote(dst), shlex.quote(src)))
    open(os.path.join(root, ".organize-undo.sh"), "w").write("\n".join(undo) + "\n")
if sys.argv[1] == "--selftest":
    r = tempfile.mkdtemp()
    for n in ("a.pdf", "b.jpg", "c.zip", "notes"): open(os.path.join(r, n), "w").write("x")
    os.utime(os.path.join(r, "a.pdf"), (1700000000, 1700000000))
    m = plan(r); print("dry_run_unchanged=%s" % (sorted(os.listdir(r)) == ["a.pdf", "b.jpg", "c.zip", "notes"]))
    apply(r, m); print("placed=%s" % sorted(os.path.relpath(os.path.join(d, f), r) for d, _, fs in os.walk(r) for f in fs if not f.startswith(".")))
    os.system("sh %s" % shlex.quote(os.path.join(r, ".organize-undo.sh"))); print("undone=%s" % all(os.path.exists(os.path.join(r, n)) for n in ("a.pdf", "b.jpg", "c.zip", "notes")))
    sys.exit(0)
root = sys.argv[1]; m = plan(root)
for s, d in m: print("%s -> %s/" % (os.path.basename(s), os.path.relpath(d, root)))
if "--apply" in sys.argv: apply(root, m); print("applied %d moves; undo: sh %s" % (len(m), os.path.join(root, ".organize-undo.sh")))
else: print("dry run: %d moves (add --apply)" % len(m))
