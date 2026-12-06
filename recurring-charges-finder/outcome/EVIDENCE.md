# Evidence: recurring-charges-finder

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check recurring-charges-finder`.

## Checks

```yaml
checks:
  - name: detects
    run: "python3 code/recurring.py outcome/fixtures/tx.csv"
    expect_regex: "GYM CLUB +monthly[\\s\\S]*NETFLIX.COM +monthly +last 17\\.99 .*PRICE UP 15\\.49 -> 17\\.99[\\s\\S]*recurring=3"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 8 of 9 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:18:37 | local-python | default | darwin-a8f040c2 | FAIL | 0.04 |
| 2026-12-04T00:19:02 | local-python | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T00:21:02 | local-python | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T18:00:33 | local-python | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T18:00:33 | local-python | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T18:00:33 | local-python | default | darwin-a8f040c2 | PASS | 0.1 |
| 2026-12-04T18:13:37 | local-python | default | darwin-a8f040c2 | PASS | 0.34 |
| 2026-12-04T18:13:37 | local-python | default | darwin-a8f040c2 | PASS | 0.25 |
| 2026-12-04T18:13:37 | local-python | default | darwin-a8f040c2 | PASS | 0.23 |

## Inputs (fixtures)

- `outcome/fixtures/tx.csv`

