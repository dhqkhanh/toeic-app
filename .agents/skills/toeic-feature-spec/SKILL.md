---
name: toeic-feature-spec
description: Use before implementing a TOEIC Master feature to create or update its authoritative, reviewable specification. Compare the request with approved decisions, legacy code/docs when present, and supplied references; surface contradictions and product-direction choices as questions with options and a recommendation. Do not generate app code.
---

# TOEIC feature specification

Use this Skill as the spec-first gate for app work. The approved feature spec is the product/behavior contract for implementation and verification; tests check conformance to it and do not decide product direction.

## Workflow

1. Read applicable `AGENTS.md`, approved specs, requirements, ADRs, and relevant code/docs. Follow [spec-qa-contract.md](references/spec-qa-contract.md) for source precedence, migration/greenfield modes, QA questions, and approval status.
2. Classify the work as `MIGRATION`, `GREENFIELD`, or `HYBRID`. If the request does not establish the mode and it changes what should be preserved, ask the user with options and a recommendation.
3. Draft a feature spec from [feature-spec-template.md](assets/feature-spec-template.md). Use plain language. State evidence, assumptions, scope, flows/states, English UI copy, data/content, accessibility, and measurable acceptance criteria.
4. Run the spec QA gate. List each blocking `CONFLICT` and `APP_DIRECTION` question with why it matters, concise answer options, a recommendation, downstream impact, and a place for the user's decision. Ask the questions together. Do not mark unresolved blocking choices approved.
5. Incorporate the user's answers, update affected requirements/acceptance criteria, and record the decision in the spec. For low-risk implementation details, give a recommended default and label it as an assumption.
6. Save the spec under the app repo's `docs/features/<SPEC-ID>-<slug>.md` unless existing repository conventions establish another location. Keep a stable ID and increment its version for approved behavior changes.
7. Set status to `READY_FOR_APPROVAL` only when blocking questions are resolved. Set `APPROVED` only after explicit owner approval. Do not implement app code in this Skill.

## Source-of-truth rules

- Current explicit user instructions and recorded owner decisions take precedence.
- The latest approved feature spec and accepted ADRs define intended behavior.
- Existing code, legacy docs, screenshots, and supplied references are evidence. They are not automatically requirements; report conflicts and ask what to preserve or replace.
- For migration, document current behavior/data, what to preserve/change/remove, and compatibility/migration needs.
- For greenfield, identify the minimum product/UX information needed and propose simple options where the owner has not chosen. Do not require a complete PRD or technical design before drafting.
- Do not let implementation or tests silently redefine an approved spec.

## Completion criteria

The spec contains traceable sources, mode, scope, user flow/states, English interface behavior, data/content and accessibility requirements, acceptance criteria, QA questions/decisions, assumptions, downstream impact, version, and approval status. No app source code is changed.
