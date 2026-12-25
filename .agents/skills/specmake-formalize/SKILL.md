---
name: specmake-formalize
description: Express approved requirements as predicates and invariants.
---

Work from the directory containing specmake.toml. Respect existing AGENTS.md instructions. Read the selected workspace's metadata/dependencies/trace.json and relevant source clauses. Treat generated reports as views. Keep unrelated work intact and never publish an issue or patch without authorization.

Use the project's Python environment. Keep import-time work minimal, test public behaviour and use the configured test runner. Read the project's guidance in AGENTS.md.

Define units, input domain, permitted outputs and failure conditions. Evaluate one positive, negative and boundary case. Link formal clauses to their prerequisites. Distinguish reasoning from machine verification.
