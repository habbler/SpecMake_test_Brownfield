---
name: specmake-generate-tests
description: Derive independent tests from an approved contract.
---

Work from the directory containing specmake.toml. Respect existing AGENTS.md instructions. Read the selected workspace's metadata/dependencies/trace.json and relevant source clauses. Treat generated reports as views. Keep unrelated work intact and never publish an issue or patch without authorization.

Use the project's Python environment. Keep import-time work minimal, test public behaviour and use the configured test runner. Read the project's guidance in AGENTS.md.

Read the clause before consulting implementation details. Derive controls, boundaries and a counterexample. Demonstrate that an old implementation or plausible mutation fails. Link test and source IDs, then run the checks.
