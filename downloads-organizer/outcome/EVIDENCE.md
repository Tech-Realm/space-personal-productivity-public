# Evidence: downloads-organizer

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check downloads-organizer`.

## Checks

```yaml
checks:
  - name: selftest
    run: "python3 code/organize.py --selftest | tr '\\n' ' '"
    expect_regex: "dry_run_unchanged=True placed=\\['archives/\\d{4}/c\\.zip', 'documents/2023/a\\.pdf', 'images/\\d{4}/b\\.jpg', 'other/\\d{4}/notes'\\] undone=True"
rubric:
  - "The output answers the goal for a real input, not just the fixture."
```

## Version 1.0.0: 9 of 9 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:18:36 | local-python | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T00:19:02 | local-python | default | darwin-a8f040c2 | PASS | 0.08 |
| 2026-12-04T00:21:02 | local-python | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T18:00:30 | local-python | default | darwin-a8f040c2 | PASS | 0.38 |
| 2026-12-04T18:00:30 | local-python | default | darwin-a8f040c2 | PASS | 0.19 |
| 2026-12-04T18:00:30 | local-python | default | darwin-a8f040c2 | PASS | 0.2 |
| 2026-12-04T18:13:33 | local-python | default | darwin-a8f040c2 | PASS | 0.38 |
| 2026-12-04T18:13:34 | local-python | default | darwin-a8f040c2 | PASS | 1.46 |
| 2026-12-04T18:13:36 | local-python | default | darwin-a8f040c2 | PASS | 1.47 |

