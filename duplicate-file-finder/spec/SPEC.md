# Find duplicate files (same content) across folders and see how much space removing them would free

## Goal

Groups of identical files (size then SHA-256), with the wasted bytes per group and in total; a keep-first suggestion, no deletion.

Verified by: Self-test: 3 copies of one file and 2 of another in a temp tree give 2 groups and the exact wasted bytes.

## Steps

1. Run `python3 code/dupes.py ~/Pictures ~/Downloads --min-size 1024`.
2. Review groups; delete or move extras yourself (Finder/trash) so it is recoverable.

## Edge cases

- Hard links show as duplicates but use no extra space (same inode is skipped).
- Cloud placeholder files (iCloud/Dropbox not downloaded) are skipped by size 0.

## Don'ts

- The tool never deletes; don't add auto-delete.
- Don't run on system folders or app bundles.
