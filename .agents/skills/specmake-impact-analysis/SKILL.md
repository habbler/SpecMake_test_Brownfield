---
name: specmake-impact-analysis
description: Trace the consequences of changing a SpecMake artifact.
---

Work from the directory containing specmake.toml. Respect existing AGENTS.md instructions. Read the selected workspace's metadata/dependencies/trace.json and relevant source clauses. Treat generated reports as views. Keep unrelated work intact and never publish an issue or patch without authorization.

Use the project's Python environment. Keep import-time work minimal, test public behaviour and use the configured test runner. Read the project's guidance in AGENTS.md.

Run specmake impact ID and specmake explain ID. Inspect specmake plan --diff. Separate declared paths from inferred ones and list untracked dependencies. Report risks without editing files.
