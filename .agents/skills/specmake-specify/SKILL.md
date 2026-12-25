---
name: specmake-specify
description: Translate a feature request into SpecMake requirements.
---

Work from the directory containing specmake.toml. Respect existing AGENTS.md instructions. Read the selected workspace's metadata/dependencies/trace.json and relevant source clauses. Treat generated reports as views. Keep unrelated work intact and never publish an issue or patch without authorization.

Use the project's Python environment. Keep import-time work minimal, test public behaviour and use the configured test runner. Read the project's guidance in AGENTS.md.

Find existing IDs. Write intent and a functional clause with a distinguishing example and a boundary. Keep open questions separate. Use stable level-two headings such as ## FR-01 Title and update trace links.
