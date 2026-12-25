---
name: specmake-design
description: Document a design choice for an approved requirement.
---

Work from the directory containing specmake.toml. Respect existing AGENTS.md instructions. Read the selected workspace's metadata/dependencies/trace.json and relevant source clauses. Treat generated reports as views. Keep unrelated work intact and never publish an issue or patch without authorization.

Use the project's Python environment. Keep import-time work minimal, test public behaviour and use the configured test runner. Read the project's guidance in AGENTS.md.

Compare two viable designs using the same change and failure cases. Record the selected owner, interface, rejected alternative and conditions for revisiting the choice. Link the decision to its requirements.
