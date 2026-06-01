# CLAUDE.md

This project uses MySpec, a specification-driven development workflow for Claude Code.

## MySpec Workflow

Use the following commands in Claude Code:

1. `/constitution` - create or update project governance rules
2. `/specify` - generate requirements specification and Spec IR
3. `/plan` - generate technical plan, API, data model, quickstart and Plan IR
4. `/blueprint` - generate implementation blueprint, code skeleton and Blueprint IR
5. `/tasks` - generate implementation tasks and Tasks IR
6. `/implement` - implement tasks with TDD evidence
7. `/submit` - submit completed feature work

## Important Rules

- Follow `context/constitution.md` when it exists.
- Do not skip stage artifacts.
- Keep Markdown artifacts and `.ir.yaml` artifacts consistent.
- Run MySpec verification commands before moving to the next stage.
