---
name: specmake-architecture-review
description: Review a project change for coupling and duplicated decisions.
---

Work from the directory containing specmake.toml. Respect existing AGENTS.md instructions. Read the selected workspace's metadata/dependencies/trace.json and relevant source clauses. Treat generated reports as views. Keep unrelated work intact and never publish an issue or patch without authorization.

Use the project's Python environment. Keep import-time work minimal, test public behaviour and use the configured test runner. Read the project's guidance in AGENTS.md.

Trace one changed rule across storage, adapters and callers. Identify leaked assumptions with a concrete failure case. Preserve independent test oracles. Report locations and the smallest corrective boundary without editing.
