# Evidence: weekly-time-blocks

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check weekly-time-blocks`.

## Checks

```yaml
checks:
  - name: plan
    run: "python3 code/plan.py outcome/fixtures/tasks.csv outcome/fixtures/busy.csv 2026-12-07 --hours 9-17 --buffer 1 --ics out/week.ics"
    expect_regex: "DOES NOT FIT Big migration: \\d+\\.\\dh left[\\s\\S]*Mon 12-07 09:00-11:00 Write proposal\\nMon 12-07 12:00-16:00 Write proposal\\n"
  - name: ics
    run: "grep -c BEGIN:VEVENT out/week.ics"
    expect_regex: "^[3-9]|^\\d\\d"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 9 of 9 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:18:37 | local-python | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T00:19:03 | local-python | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T00:21:03 | local-python | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T18:00:33 | local-python | default | darwin-a8f040c2 | PASS | 0.29 |
| 2026-12-04T18:00:34 | local-python | default | darwin-a8f040c2 | PASS | 0.15 |
| 2026-12-04T18:00:34 | local-python | default | darwin-a8f040c2 | PASS | 0.14 |
| 2026-12-04T18:13:37 | local-python | default | darwin-a8f040c2 | PASS | 0.22 |
| 2026-12-04T18:13:37 | local-python | default | darwin-a8f040c2 | PASS | 0.34 |
| 2026-12-04T18:13:38 | local-python | default | darwin-a8f040c2 | PASS | 0.64 |

## Inputs (fixtures)

- `outcome/fixtures/busy.csv`
- `outcome/fixtures/tasks.csv`

