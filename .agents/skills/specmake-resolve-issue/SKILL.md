---
name: specmake-resolve-issue
description: Resolve an accepted decision with code and evidence.
---

Work from the directory containing specmake.toml. Respect existing AGENTS.md instructions. Read the selected workspace's metadata/dependencies/trace.json and relevant source clauses. Treat generated reports as views. Keep unrelated work intact and never publish an issue or patch without authorization.

Use the project's Python environment. Keep import-time work minimal, test public behaviour and use the configured test runner. Read the project's guidance in AGENTS.md.

Use specmake explain github:NUMBER to find prerequisites. Confirm the decision, implement it and verify independent examples. Preview specmake resolution GROUP EVIDENCE before recording the reviewed receipt.
