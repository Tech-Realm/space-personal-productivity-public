# Evidence: habit-streaks

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check habit-streaks`.

## Checks

```yaml
checks:
  - name: streaks
    run: "python3 code/habits.py outcome/fixtures/log.csv outcome/fixtures/habits.csv --today 2026-12-04 | tr '\\n' ';'"
    expect_regex: "read +current=3 longest=5 last28=\\d+%;gym +current=5 longest=5 last28=\\d+%;"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 8 of 9 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:18:37 | local-python | default | darwin-a8f040c2 | FAIL | 0.06 |
| 2026-12-04T00:19:02 | local-python | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T00:21:02 | local-python | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T18:00:32 | local-python | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T18:00:32 | local-python | default | darwin-a8f040c2 | PASS | 0.12 |
| 2026-12-04T18:00:32 | local-python | default | darwin-a8f040c2 | PASS | 0.17 |
| 2026-12-04T18:13:36 | local-python | default | darwin-a8f040c2 | PASS | 0.24 |
| 2026-12-04T18:13:36 | local-python | default | darwin-a8f040c2 | PASS | 0.14 |
| 2026-12-04T18:13:36 | local-python | default | darwin-a8f040c2 | PASS | 0.14 |

## Inputs (fixtures)

- `outcome/fixtures/habits.csv`
- `outcome/fixtures/log.csv`

