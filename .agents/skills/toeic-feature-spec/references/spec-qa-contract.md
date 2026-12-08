# Feature specification and QA contract

## What the spec is

The feature spec is the approved source of truth for intended product behavior and scope. It is the design-level contract from which implementation tasks and acceptance tests are derived. It does not replace architecture ADRs, detailed visual design, or test execution reports.

For each feature, use a stable ID such as `SPEC-READING-P5-001` and a version such as `1.0`. Save approved specs in the app repository at `docs/features/<SPEC-ID>-<slug>.md`. Link relevant product requirement IDs and ADRs. Keep the previous decision history or link to version control; do not silently rewrite an approved decision.

## Work modes

Choose the mode that matches the user's intent:

- **MIGRATION:** port or replace an existing implementation while preserving explicitly selected behavior/data. Inspect the old source, docs, screenshots, and tests. Record what exists, what should remain, what should change, what should be removed, and any data compatibility/migration requirements. Legacy behavior is evidence, not automatic product approval.
- **GREENFIELD:** create a new feature without a behavior contract to preserve. Ask only for product decisions that materially change the learner experience or downstream architecture. The owner does not need to supply technical solutions; present understandable options and recommend one with a reason.
- **HYBRID:** reuse selected legacy behavior or data while creating a new UX/domain flow. Mark each reused and replaced area explicitly.

If it is unclear whether the user wants migration, greenfield, or hybrid and that choice affects scope, ask before freezing the spec. When a codebase exists but the user requests a fresh feature, do not assume the request is a migration.

For greenfield, the owner can start with only: (1) the feature idea/problem, (2) who it helps and when, and (3) what the learner should be able to do afterward. Helpful but optional references include a sketch, screenshot, sample content, or similar app. The coding assistant drafts the flow, states, acceptance criteria, and questions from repository conventions; it should not require the owner to know architecture, database, or testing terminology.

## Evidence and precedence

Use evidence in this order:

1. Current explicit user decisions for this feature.
2. Owner-approved feature specs and accepted ADRs.
3. Approved product requirements and repository policies.
4. Current source code, tests, old documents, screenshots, and user-provided references as evidence of existing behavior or context.
5. Proposed defaults from the coding assistant, clearly labeled as recommendations/assumptions.

When two sources disagree, do not choose one silently. Record the source pair, the incompatible statements, and the affected behavior. For TOEIC academic content, a source file may establish provenance but does not by itself establish answer correctness or reuse rights.

## QA gate question types

Every unresolved high-impact question must be tagged as one of these:

### `CONFLICT`

Use when two instructions, approved docs, reference materials, or existing behavior disagree. Explain both sides and ask which one governs. Example: a legacy flow requires account sign-in while an approved requirement says core practice works without an account.

### `APP_DIRECTION`

Use when there is no direct contradiction, but the owner must choose the product direction. Examples: whether a feature exists in MVP, whether learners can resume a session, which user flow to prioritize, or whether a feature is local-only or requires sync.

Implementation details with low user impact are not blocking QA questions. Recommend a reversible default and label it `ASSUMPTION`; do not burden the owner with framework or code-level choices unless they have product impact.

## Question format

For each blocking question, include:

- **ID and type:** `Q-01 — CONFLICT` or `Q-02 — APP_DIRECTION`.
- **Question:** one clear decision, in plain language.
- **Why it matters:** effect on learners, scope, data, privacy, schedule, or later work.
- **Options:** usually 2–3 mutually exclusive choices, each with a short consequence.
- **Recommendation:** the preferred option and why, labeled as the coding assistant's recommendation rather than an approved decision.
- **Impact:** spec sections, implementation areas, and acceptance criteria affected.
- **Decision:** `OPEN` until the owner answers; then record the chosen option and date/context.

Ask blocking questions together in one concise QA batch. Do not disguise a decision as a yes/no confirmation when meaningful alternatives exist. The user may choose an option, describe another option, or ask the coding assistant to recommend the lowest-risk path; keep high-impact direction decisions open until the owner accepts the recommendation.

## Spec status lifecycle

- `DRAFT`: evidence gathered, but QA not complete.
- `NEEDS_USER_DECISION`: one or more blocking QA questions remain open.
- `READY_FOR_APPROVAL`: all blocking decisions are resolved and acceptance criteria are testable.
- `APPROVED`: owner explicitly approves this version; code work may use it as its contract.
- `SUPERSEDED`: a newer approved version replaces it; retain a link to the replacement.

## Change control and relationship to tests

- Before implementation, reference the approved `SPEC-ID` and version in the feature task.
- If the user changes intended behavior, update the spec, rerun QA for affected decisions, increment its version, and obtain approval before dependent code changes.
- If implementation does not satisfy the approved spec, treat it as an implementation defect and fix code/tests to match the spec.
- If tests and the spec disagree, report the mismatch. Do not resolve it by changing tests or spec without determining which behavior the owner approved.
- Tests derive from acceptance criteria and provide evidence that code conforms. Passing tests do not make an unclear or unapproved spec authoritative.

## Ready-for-approval checklist

- [ ] Work mode and sources are identified.
- [ ] Legacy behavior is separated from desired behavior, when applicable.
- [ ] Scope, exclusions, flows, states, data/content, English UI, accessibility, offline/privacy, and error/recovery behavior are described as relevant.
- [ ] Blocking conflicts and product-direction questions have owner decisions recorded.
- [ ] Recommendations and low-risk assumptions are labeled, not presented as decisions.
- [ ] Acceptance criteria are observable and can drive test cases.
- [ ] Spec ID, version, status, affected requirements/ADRs, and downstream impact are recorded.
