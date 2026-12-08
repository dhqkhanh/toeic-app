# [Feature name]

- **Spec ID:** `SPEC-[AREA]-[NNN]`
- **Version:** `0.1`
- **Status:** `DRAFT` | `NEEDS_USER_DECISION` | `READY_FOR_APPROVAL` | `APPROVED` | `SUPERSEDED`
- **Work mode:** `MIGRATION` | `GREENFIELD` | `HYBRID`
- **Owner:** [name]
- **Related requirements/ADRs:** [IDs or links]
- **Supersedes / superseded by:** [spec ID or N/A]

## Learner problem and outcome

Who is the learner, what are they trying to do, and what observable outcome should this feature provide?

## Sources and evidence

List approved requirements, accepted ADRs, code/docs/screenshots inspected, and user-provided references. Label each source as a requirement, approved decision, or evidence only. Note conflicts.

## Current behavior and intended change

For migration/hybrid work, document what exists and classify behavior/data as **preserve**, **change**, or **remove**. For greenfield work, state that there is no behavior contract to preserve and list the proposed direction.

## Scope

### Included
- [observable behavior]

### Excluded
- [explicitly out-of-scope behavior]

## User flow and states

Describe entry point and normal flow. Include loading, empty, success, error, offline, interruption, and recovery states where relevant.

## UI and copy

Specify user-visible interface behavior and key English copy. Treat Vietnamese translations/explanations as separate learning content with provenance and review state.

## Data and content

List entities/fields, validation, persistence, source provenance, rights/review gates, migration, and compatibility impact as applicable.

## Accessibility, privacy, and quality

Describe VoiceOver, Dynamic Type, contrast, focus order, touch targets, offline expectations, data privacy, and performance constraints relevant to the feature.

## QA gate: decisions and conflicts

| ID | Type (`CONFLICT` / `APP_DIRECTION`) | Question and why it matters | Options and consequences | Recommendation | Impact | Decision/status |
|---|---|---|---|---|---|---|
| Q-01 | [type] | [plain-language question and effect] | A) ... B) ... | [option/reason; not yet approved] | [spec/code/tests affected] | OPEN |

If there are no blocking questions, write `No blocking QA questions.` Keep reversible implementation assumptions separate below.

## Assumptions and recommendations

| Item | Proposed default | Why low risk/reversible | Owner confirmation needed? |
|---|---|---|---|
| [item] | [default] | [reason] | No / Yes |

## Acceptance criteria

- [ ] Given [context], when [action], then [observable result].

## Test implications

List unit, integration, UI, migration, accessibility, and manual scenarios derived from the acceptance criteria. This section identifies evidence to collect; test results are recorded separately.

## Downstream impact

List affected screens, modules, content/schema, persistence, migration, analytics, accessibility, and later WBS tasks. If an upstream decision changes, identify which sections need re-approval.

## Decision log

| Date | Decision/question ID | Owner's answer | Spec sections updated |
|---|---|---|---|

## Approval

- **Status:** `NEEDS_USER_DECISION` until blocking questions are resolved; `READY_FOR_APPROVAL` afterward.
- **Approved by/date:** [owner confirmation or Pending]
- **Implementation may begin against this version:** Yes only when status is `APPROVED`.
