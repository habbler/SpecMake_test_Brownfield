---
name: specmake-maintain-traceability
description: Preserve artifact identities and dependency links through edits.
---

Work from the directory containing specmake.toml. Respect existing AGENTS.md instructions. Read the selected workspace's metadata/dependencies/trace.json and relevant source clauses. Treat generated reports as views. Keep unrelated work intact and never publish an issue or patch without authorization.

Use the project's Python environment. Keep import-time work minimal, test public behaviour and use the configured test runner. Read the project's guidance in AGENTS.md.

Compare the old and new fragment scope and text. Keep stable IDs on moves, record consumer-to-prerequisite edges and confirm ambiguous matches. Check specmake index, impact and explain before regenerating reports.
