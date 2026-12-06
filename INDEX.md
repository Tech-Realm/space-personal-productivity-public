<!-- lp:generated:start -->
# Personal productivity (public packs): pack index

Space `personal-productivity-public` · category personal-tools · visibility public-approved · owner waleed

## personal-productivity

### budget-monthly-summary 1.0.0

Turn a bank CSV export into a monthly budget summary by category with budget-vs-actual

Goal: A month-by-category table (income, spending per category, net) from a bank CSV, using simple keyword rules, with overspend against a budget file flagged. Verified by: Synthetic 3-month export: October groceries 95.40 vs budget 90 is flagged OVER; uncategorised spending is listed.

- path: `budget-monthly-summary/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via local-python · reliability 9/9

### downloads-organizer 1.0.0

Sort a messy folder (like Downloads) into type and year folders with a dry-run plan first and an undo log

Goal: A move plan (dry run by default) that files documents, images, audio, video, archives, installers and code into <type>/<year>/ folders, then applies it on --apply and writes an undo script. Verified by: Self-test in a temp folder: dry run moves nothing; --apply files 4 files into the right folders; 

- path: `downloads-organizer/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via local-python · reliability 9/9

### duplicate-file-finder 1.0.0

Find duplicate files (same content) across folders and see how much space removing them would free

Goal: Groups of identical files (size then SHA-256), with the wasted bytes per group and in total; a keep-first suggestion, no deletion. Verified by: Self-test: 3 copies of one file and 2 of another in a temp tree give 2 groups and the exact wasted bytes.

- path: `duplicate-file-finder/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via local-python · reliability 9/9

### habit-streaks 1.0.0

Summarise a habit log into current and longest streaks and a 4-week completion rate per habit

Goal: Per habit: current streak, longest streak, completion % over the last 28 days (respecting each habit's target days), from a simple date,habit log. Verified by: Synthetic log: daily 'read' current 3 / longest 5; Mon-Wed-Fri 'gym' current 5 (off days and not-yet-logged today don't break it).

- path: `habit-streaks/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via local-python · reliability 8/9

### recurring-charges-finder 1.0.0

Find subscriptions and other recurring charges in a bank CSV, with price changes and yearly cost

Goal: A list of merchants charged on a regular cadence (monthly/weekly/yearly), their usual amount, yearly cost, and any price increase, so unused subscriptions can be cancelled. Verified by: Synthetic export: NETFLIX (price rise 15.49 -> 17.99), GYM CLUB and GROCER MART detected as monthly; CITY POWER (o

- path: `recurring-charges-finder/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via local-python · reliability 8/9

### weekly-time-blocks 1.0.0

Turn a task list with estimates and deadlines into a week of calendar time blocks around existing meetings

Goal: A week plan (.ics + text) that places tasks into free working hours by deadline then priority, splits long tasks into blocks, keeps a daily buffer, and lists what does not fit. Verified by: Synthetic week: the deadline-Tuesday task is fully placed by Tuesday, blocks avoid the busy meeting, an oversi

- path: `weekly-time-blocks/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via local-python · reliability 9/9
<!-- lp:generated:end -->
