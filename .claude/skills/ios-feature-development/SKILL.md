---
name: ios-feature-development
description: Use to implement an approved TOEIC Master iOS feature in Swift or SwiftUI. Requires an approved feature spec ID/version; if the spec is missing, stale, or has unresolved blocking decisions, use toeic-feature-spec first. Do not use for isolated review, docs-only changes, or content import.
---

# iOS feature development

## Workflow

1. Read applicable `AGENTS.md`, the feature spec, its linked requirements/ADRs, and relevant code/tests.
2. Confirm the spec status is `APPROVED` and record its ID/version in the task. If absent, ambiguous, or stale relative to the request, stop before app code and route to the `toeic-feature-spec` Skill (`$toeic-feature-spec` in Codex, `/toeic-feature-spec` in Claude Code).
3. Treat approved spec behavior as the source of truth. Existing code/docs describe current behavior but do not override the approved spec. Do not let tests silently decide product behavior.
4. Map acceptance criteria to affected code, data flow, states, failure/recovery cases, accessibility, and tests. Identify any new mismatch with the spec before coding.
5. Implement the smallest coherent increment within the approved scope. Keep business logic out of SwiftUI views and add abstractions only when useful.
6. If implementation reveals a genuine product-direction gap or the user requests changed behavior, pause dependent changes and send it back to the spec QA gate. Do not edit an approved spec unilaterally.
7. Run relevant checks when requested or needed to substantiate the report. Report exact commands and results.
8. Review the diff for conformance to spec, regressions, accessibility, secrets, and restricted content.

## Guardrails

- Do not add backend, cloud sync, AI APIs, paid services, or new product areas without approval in the spec/decision record.
- Do not invent TOEIC questions, answer keys, transcripts, explanations, rights status, or scaled-score mappings.
- Use only content verified and permitted for the intended distribution.
- If tests and the approved spec disagree, report the mismatch; resolve the spec with the owner before changing intended behavior.
- Never claim a build or test passed if it was not run.

## Completion criteria

The approved spec ID/version is implemented; relevant acceptance criteria have test evidence or explicit test gaps; no unapproved behavior change or restricted content is introduced; remaining deviations are reported.
