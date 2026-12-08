# Claude Code instructions

The standing rules for this app repository are shared with Codex and live in `AGENTS.md`. Follow them exactly; this file only adds Claude Code specifics.

@AGENTS.md

## Claude Code specifics

- Project Skills live in `.claude/skills/` and are invoked as `/<skill-name>`: `/toeic-feature-spec`, `/ios-feature-development`, `/ios-testing`, `/swiftui-code-review`, `/toeic-question-import`. Codex uses the same Skills from `.agents/skills/` as `$<skill-name>`.
- Skills are synchronized from the documentation repository's canonical `codex/skills/`. Do not edit the copies here directly; change the canonical source and re-sync both `.agents/skills/` and `.claude/skills/`.
- Run spec → owner approval → implementation → tests → review as separate requests. Use `/code-review` for the built-in review and `/swiftui-code-review` for the project checklist.
