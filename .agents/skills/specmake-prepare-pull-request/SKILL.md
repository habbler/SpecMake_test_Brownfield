---
name: specmake-prepare-pull-request
description: Draft a reviewable change summary.
---

Work from the directory containing specmake.toml. Respect existing AGENTS.md instructions. Read the selected workspace's metadata/dependencies/trace.json and relevant source clauses. Treat generated reports as views. Keep unrelated work intact and never publish an issue or patch without authorization.

Use the project's Python environment. Keep import-time work minimal, test public behaviour and use the configured test runner. Read the project's guidance in AGENTS.md.

Review the complete diff including generated files, changed tests and receipts. Link issue and artifact IDs. Report checks actually run, missing coverage, unresolved decisions and risks. Keep the draft local unless publication was requested.
