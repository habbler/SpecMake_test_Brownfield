---
name: specmake-manage-target
description: Add or retire generated project reports.
---

Work from the directory containing specmake.toml. Respect existing AGENTS.md instructions. Read the selected workspace's metadata/dependencies/trace.json and relevant source clauses. Treat generated reports as views. Keep unrelated work intact and never publish an issue or patch without authorization.

Use the project's Python environment. Keep import-time work minimal, test public behaviour and use the configured test runner. Read the project's guidance in AGENTS.md.

Inspect workspace targets and provenance before changing ownership. Choose a unique destination. Preview specmake plan --diff. Preserve modified outputs, mixed text and shared files. Review orphaned files separately.
