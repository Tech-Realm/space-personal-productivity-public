# Evidence: budget-monthly-summary

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check budget-monthly-summary`.

## Checks

```yaml
checks:
  - name: october
    run: "python3 code/budget.py outcome/fixtures/tx.csv outcome/fixtures/rules.csv --budget outcome/fixtures/budget.csv"
    expect_regex: "== 2026-10 net 2796\\.41[\\s\\S]*groceries +-95\\.40 OVER budget 90\\.00[\\s\\S]*uncategorised +-4\\.50"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 9 of 9 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:18:36 | local-python | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T00:19:02 | local-python | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T00:21:01 | local-python | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T18:00:28 | local-python | default | darwin-a8f040c2 | PASS | 0.13 |
| 2026-12-04T18:00:28 | local-python | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T18:00:29 | local-python | default | darwin-a8f040c2 | PASS | 0.29 |
| 2026-12-04T18:13:32 | local-python | default | darwin-a8f040c2 | PASS | 0.18 |
| 2026-12-04T18:13:33 | local-python | default | darwin-a8f040c2 | PASS | 0.38 |
| 2026-12-04T18:13:33 | local-python | default | darwin-a8f040c2 | PASS | 0.14 |

## Inputs (fixtures)

- `outcome/fixtures/budget.csv`
- `outcome/fixtures/rules.csv`
- `outcome/fixtures/tx.csv`

