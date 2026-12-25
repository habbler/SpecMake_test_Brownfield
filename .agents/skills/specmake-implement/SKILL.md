---
name: specmake-implement
description: Implement or repair behaviour for a SpecMake clause.
---

Work from the directory containing specmake.toml. Respect existing AGENTS.md instructions. Read the selected workspace's metadata/dependencies/trace.json and relevant source clauses. Treat generated reports as views. Keep unrelated work intact and never publish an issue or patch without authorization.

Use the project's Python environment. Keep import-time work minimal, test public behaviour and use the configured test runner. Read the project's guidance in AGENTS.md.

Run a distinguishing case first. If it already passes, look for a missing requirement or test. Change the smallest responsible unit and preserve independent expected values. Run specmake verify ID for mapped checks, then inspect specmake plan --diff, build and check.
