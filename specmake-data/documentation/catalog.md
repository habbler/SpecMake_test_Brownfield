# Brownfield ledger catalog

Generated from identified sections. Edit the sources.

| ID | Section | Depends on |
|---|---|---|
| DOC-01 | [README.md](../../README.md) |  |
| GAP-01 | [Open discrepancies](../../specmake-data/specifications/findings.md) | OBS-03, PROBE-01 |
| INF-01 | [Possible tolerance](../../specmake-data/specifications/findings.md) | OBS-01, OBS-02 |
| OBS-01 | [Original documentation](../../specmake-data/specifications/findings.md) | DOC-01 |
| OBS-02 | [Actual comparison](../../specmake-data/specifications/findings.md) | SRC-01 |
| OBS-03 | [Coverage gap](../../specmake-data/specifications/findings.md) | OBS-02, TEST-01 |
| PROBE-01 | [probe.py](../../audit/probe.py) | PROP-01, SRC-01 |
| PROP-01 | [Candidate policy for review](../../specmake-data/specifications/findings.md) | INF-01, OBS-01 |
| SRC-01 | [ledger.py](../../src/ledger.py) |  |
| TEST-01 | [test_import.py](../../tests/test_import.py) | SRC-01 |
