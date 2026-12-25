---
name: specmake-verify
description: Check evidence for a SpecMake requirement or patch.
---

Work from the directory containing specmake.toml. Respect existing AGENTS.md instructions. Read the selected workspace's metadata/dependencies/trace.json and relevant source clauses. Treat generated reports as views. Keep unrelated work intact and never publish an issue or patch without authorization.

Use the project's Python environment. Keep import-time work minimal, test public behaviour and use the configured test runner. Read the project's guidance in AGENTS.md.

Inspect specmake status, check and the validator definitions. Run specmake verify ID only in a trusted checkout. Inspect the result, generated receipt and any obligations. Do not equate missing validators, timeout or fresh reports with proof.
