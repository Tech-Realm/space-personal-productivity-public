# Summarise a habit log into current and longest streaks and a 4-week completion rate per habit

## Goal

Per habit: current streak, longest streak, completion % over the last 28 days (respecting each habit's target days), from a simple date,habit log.

Verified by: Synthetic log: daily 'read' current 3 / longest 5; Mon-Wed-Fri 'gym' current 5 (off days and not-yet-logged today don't break it).

## Steps

1. Keep a plain log (one line per done habit per day; a Shortcut or note works).
2. Run `python3 code/habits.py log.csv habits.csv --today 2026-12-04`.
3. Look at the 28-day rate, not just the streak.

## Edge cases

- Today counts only if already logged (otherwise the streak is counted up to yesterday).

## Don'ts

- Don't track more than 3-5 habits at once (practice advice, not a tool limit).
