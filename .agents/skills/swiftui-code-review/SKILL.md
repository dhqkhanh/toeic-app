---
name: swiftui-code-review
description: Use when reviewing Swift or SwiftUI changes for correctness, lifecycle/concurrency issues, architecture, accessibility, and maintainability. Do not use to implement a requested feature or to review unrelated non-iOS content.
---

# SwiftUI code review

## Review steps

1. Read applicable `AGENTS.md`, coding and SwiftUI standards, and the review request. Identify the exact diff/base and intended behavior.
2. Inspect surrounding code, callers, state ownership, persistence boundaries, and relevant tests; do not judge only isolated changed lines.
3. Check correctness and edge cases, including async work, actor isolation, navigation/state transitions, cancellation, and app lifecycle as relevant.
4. Check learner data integrity, error/empty/loading states, and offline behavior.
5. Check accessibility: labels and actions, Dynamic Type, VoiceOver order, contrast, and touch targets where applicable.
6. Check architectural boundaries, unnecessary dependencies/abstractions, and maintainability.
7. Report actionable findings first. For each, give severity, file/line, scenario, and impact. Distinguish confirmed defects from questions or suggestions.
8. If no findings are identified, say so and mention any meaningful review limits. State tests/builds only if actually run.

## Guardrails

- Do not edit files during a review unless the user separately asks for fixes.
- Do not report style preferences as defects without a project rule or concrete consequence.
- Treat content correctness and rights as unresolved unless supported by evidence.
- Do not imply a scaled score is official without an approved source.

## Completion criteria

The review covers the requested diff and relevant surrounding context, prioritizes concrete risks, cites locations, and reports limitations without claiming unrun checks.
