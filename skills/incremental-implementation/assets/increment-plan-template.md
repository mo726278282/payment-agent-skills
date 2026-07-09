# Increment Plan: {{feature_name}}

Test command: `{{e.g. pytest tests/ -q}}`

| # | Increment (one concern) | Tested | Verified | Committed |
|---|-------------------------|:------:|:--------:|:---------:|
| 1 | {{...}}                 |  [ ]   |   [ ]    |    [ ]    |
| 2 | {{...}}                 |  [ ]   |   [ ]    |    [ ]    |
| 3 | {{...}}                 |  [ ]   |   [ ]    |    [ ]    |
| … | {{...}}                 |  [ ]   |   [ ]    |    [ ]    |
| N | End-to-end validation   |  [ ]   |   [ ]    |    [ ]    |

Rules:
- No increment exceeds ~100 lines before it is tested.
- System is green after every committed increment.
- One logical concern per commit.
