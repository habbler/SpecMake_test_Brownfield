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
specmake agents check
specmake verify
specmake check
```

The two original tests pass. The independent probe reports six differences in eight cases against a provisional policy. It is diagnostic and intentionally exits successfully after comparison. [Read the findings](specmake-data/specifications/findings.md) before treating a difference as a defect. The [catalog](specmake-data/documentation/catalog.md) maps the evidence. Report freshness does not establish conformance.

Compare [Greenfield](https://github.com/habbler/SpecMake_test_Greenfield) for the corresponding accepted policy. The baseline uses synthetic data and is unsuitable for actual postings.

## Three decisions remain open

| Decision | Probe differences | Discussion |
|---|---:|---|
| OBL-01 · Balance and tolerance | 3 | [Issue 1](https://github.com/habbler/SpecMake_test_Brownfield/issues/1) |
| OBL-02 · Amount types | 2 | [Issue 2](https://github.com/habbler/SpecMake_test_Brownfield/issues/2) |
| OBL-03 · Empty entries | 1 | [Issue 3](https://github.com/habbler/SpecMake_test_Brownfield/issues/3) |

The [obligations](specmake-data/metadata/obligations) describe the choices. [Bindings](specmake-data/metadata/github.json) link them to the tracker. Use the installed CLI from the repository root.

```sh
specmake unresolved --target python
specmake issues SRC-01
specmake explain github:1
specmake impact github:1
specmake github preview
```

These commands work offline. For a live comparison, run `specmake github reconcile` with an authenticated GitHub CLI. It reads the tracker without posting anything. Preserve the existing issues when their titles change. Closing one does not authorize a policy change. Record decisions and tests in Git using the [resolution workflow](https://github.com/habbler/SpecMake/blob/main/ISSUES.md).


## Verification scope

SpecMake 0.4 installs portable agent workflows separately from AGENTS.md. The unit validator explicitly covers TEST-01 and its upstream source. The diagnostic probe remains separate because its six discrepancies are open decisions. A passing validator records the legacy suite's actual scope. It must not be used to approve PROP-01. Use `specmake verify --affected` after a change and `specmake agents sync` after framework updates.
