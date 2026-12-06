# Evidence: duplicate-file-finder

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check duplicate-file-finder`.

## Checks

```yaml
checks:
  - name: selftest
    run: "python3 code/dupes.py --selftest"
    expect_regex: "groups=2 wasted_bytes=250"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 9 of 9 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:18:36 | local-python | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T00:19:02 | local-python | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T00:21:02 | local-python | default | darwin-a8f040c2 | PASS | 0.05 |
| 2026-12-04T18:00:31 | local-python | default | darwin-a8f040c2 | PASS | 0.21 |
| 2026-12-04T18:00:31 | local-python | default | darwin-a8f040c2 | PASS | 0.14 |
| 2026-12-04T18:00:31 | local-python | default | darwin-a8f040c2 | PASS | 0.16 |
| 2026-12-04T18:13:34 | local-python | default | darwin-a8f040c2 | PASS | 0.73 |
| 2026-12-04T18:13:34 | local-python | default | darwin-a8f040c2 | PASS | 0.4 |
| 2026-12-04T18:13:35 | local-python | default | darwin-a8f040c2 | PASS | 0.38 |

