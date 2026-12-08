---
name: ios-testing
description: Use when designing, adding, or running tests for TOEIC Master iOS behavior, especially answer validation, scoring, exam timers, persistence, content loading, or critical SwiftUI journeys. Do not use for general feature implementation or documentation-only validation.
---

# iOS testing

## Workflow

1. Read repository instructions and testing standards; inspect actual test targets and existing conventions before selecting a framework or command.
2. Identify the behavior and risk being tested. Prefer observable requirements and deterministic inputs.
3. Choose the narrowest useful level: domain/unit tests for rules, integration tests for persistence and resource loading, UI tests for critical learner journeys.
4. Cover success, boundaries, and failure/recovery paths. For exam timing, test deadline calculation and foreground/background or resume behavior without relying on wall-clock sleeps where avoidable.
5. Use an injected clock or equivalent deterministic seam when time affects behavior. Isolate storage and audio dependencies where the existing design permits.
6. Use synthetic or redistribution-cleared fixtures only. Never include private PDFs, audio, answer keys, or transcripts in tests.
7. Run the focused test command when requested or needed. Inspect output and report command, target, and result accurately; explain environmental blockers.
8. Review new tests for determinism, meaningful assertions, and independence from implementation details.

## Guardrails

- Do not change production behavior under a test-only request unless asked.
- Do not assert an answer key is academically correct unless its source has been verified.
- Structural validator success does not establish copyright permission or answer accuracy.
- Framework choice (Swift Testing/XCTest) follows the project actually present; this Skill does not finalize it.

## Completion criteria

Tests cover the stated behavior and important risks, use safe fixtures, are deterministic where practical, and include truthful execution results or an explicit not-run reason.
