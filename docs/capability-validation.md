# Capability validation

Baseline: e6ef07339cfcf865e3b94ee7eb46dc90186ec240. Historical CI run 38913201647: 56 tests passed on each of Python 3.10 and 3.12. This is not a fresh benchmark.

## Acceptance matrix

| Case | Expected evidence |
|---|---|
| API 500 | WEB004 or WEB005 on silent failure |
| Hung request | WEB002 on unresolved spinner |
| Failed save | WEB010 on lost input |
| Slow duplicate submit | WEB009 on duplicate request |
| Expired session | WEB000 or JNY000 |
| Mock fallback | JS003 or WEB005 |
| Missing recovery | WEB006 |
| Healthy controls | No corresponding defect finding |
| Regression export | Generated test reproduces finding and passes after fix |

Run existing suite first, then seeded defective and healthy fixtures in an isolated local environment. Record exact commit, command, expected and observed rule IDs, screenshots, raw findings, duration, false positives and false negatives. Repeat three times. Never count skipped or unexercised cases as passes. Do not mutate production or use paid APIs. Autonomous discovery and cross-agent ingestion are separate unproven capabilities; do not claim them based on scripted journeys.

## Release gate

All critical seeded cases detected, healthy controls clean, repeatable findings, CI green, and at least one regression test verified against broken and fixed fixtures. Publish only sanitized evidence. Until execution evidence exists, status is NOT VALIDATED.
