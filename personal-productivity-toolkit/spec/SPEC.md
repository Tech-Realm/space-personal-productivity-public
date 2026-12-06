# personal-productivity-toolkit

**Saves:** Looking for and vetting 5 separate small packs: one install, one set of checks.
**Insight:** Each tool is small on its own; together, with fixtures and checks, they cover the routine personal productivity jobs an agent otherwise rewrites each time.

This pack merges 5 earlier single-purpose packs. Nothing was rewritten: each tool keeps its own folder, spec, code, fixture and check.

## Goal

Pick the tool for the job, read its own spec, run it from its folder.

## Tools

| Tool | What it does | Spec |
|---|---|---|
| `budget-monthly-summary` | Turn a bank CSV export into a monthly budget summary by category with budget-vs-actual | `tools/budget-monthly-summary/spec/SPEC.md` |
| `duplicate-file-finder` | Find duplicate files (same content) across folders and see how much space removing them would free | `tools/duplicate-file-finder/spec/SPEC.md` |
| `habit-streaks` | Summarise a habit log into current and longest streaks and a 4-week completion rate per habit | `tools/habit-streaks/spec/SPEC.md` |
| `recurring-charges-finder` | Find subscriptions and other recurring charges in a bank CSV, with price changes and yearly cost | `tools/recurring-charges-finder/spec/SPEC.md` |
| `weekly-time-blocks` | Turn a task list with estimates and deadlines into a week of calendar time blocks around existing meetings | `tools/weekly-time-blocks/spec/SPEC.md` |

## Routes (free first)

1. `local` (free): `cd tools/<tool>` and run the command in that tool's spec.

## Steps

1. Find the tool in the table.
2. `cd tools/<tool>` and follow `spec/SPEC.md` there (commands are written relative to that folder).
3. `lp pack check` on this pack runs every tool's check.

## Edge cases

- Each tool states its own limits in its spec.
- The old pack ids are archived, not deleted: `archive-2026-12/<tool>` holds the original pack.

## Don'ts

- Don't treat a tool's output as professional advice (legal, medical, engineering sign-off); they are calculators and checkers.

## Evidence

Every tool's original check runs unchanged from its folder; see `outcome/checks.yaml`.
