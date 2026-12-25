# SpecMake_test_Brownfield

Legacy example for a single-currency ledger. Supply positive integer cents on both sides. A batch must balance exactly. The import tool takes two lists of amounts.

Run `python -m unittest discover -s tests` from the repository root.

## Adoption experiment

The paragraph above is the original description of a deliberately inconsistent synthetic ledger. The [baseline commit](https://github.com/habbler/SpecMake_test_Brownfield/commit/f7980125f8cd283cecf67ec3da98ee80184daaf4) preserves its code and incomplete tests. SpecMake was added with `init --existing`, followed by file discovery and manual classification. Neither the ledger nor its original tests changed.

Use Python 3.11+ in an activated virtual environment with Git available. From this repository root run

```sh
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -v
python -m audit.probe
specmake impact SRC-01
specmake explain GAP-01
specmake check
```

The two original tests pass. The independent probe reports six differences in eight cases against a provisional policy. It is diagnostic and intentionally exits successfully after comparison. [Read the findings](specmake-data/specifications/findings.md) before treating a difference as a defect. The [catalog](specmake-data/documentation/catalog.md) maps the evidence. Report freshness does not establish conformance.

Compare [Greenfield](https://github.com/habbler/SpecMake_test_Greenfield) for the corresponding accepted policy. The baseline uses synthetic data and is unsuitable for actual postings.
