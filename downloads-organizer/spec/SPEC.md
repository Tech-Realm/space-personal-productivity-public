# Sort a messy folder (like Downloads) into type and year folders with a dry-run plan first and an undo log

## Goal

A move plan (dry run by default) that files documents, images, audio, video, archives, installers and code into <type>/<year>/ folders, then applies it on --apply and writes an undo script.

Verified by: Self-test in a temp folder: dry run moves nothing; --apply files 4 files into the right folders; undo restores them.

## Steps

1. Run `python3 code/organize.py ~/Downloads` and read the plan.
2. Run again with `--apply`; an undo script is written to the folder as .organize-undo.sh.
3. If anything looks wrong, run `sh ~/Downloads/.organize-undo.sh`.

## Edge cases

- Hidden files and folders are left alone.
- Name clashes get ' (1)' style suffixes; nothing is overwritten.
- Partial downloads (.crdownload, .part) are skipped.

## Don'ts

- Don't run --apply on system or app folders.
- Never delete files in this pack; it only moves.
