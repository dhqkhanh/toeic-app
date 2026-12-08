# TOEIC Master iOS repository guidance

**Status:** Initial draft. Product and technical proposals remain unapproved unless the project owner records acceptance.

## Project scope

This repository is intended for the TOEIC Master iOS application. Read this file and relevant feature documentation before changing app code. If the companion documentation repository is available, consult its `AGENTS.md`, requirements, standards, and open decisions as well.

## Product and content guardrails

- Preserve learning-first, offline-first, incremental delivery goals.
- Do not add backend, cloud sync, AI API, paid service, or new product area without explicit approval.
- Do not invent questions, answers, transcripts, explanations, scoring conversions, or copyright status.
- Do not commit restricted exam PDFs/audio/answer keys/transcripts. Use only content with verified provenance, review, and distribution rights.
- Keep draft, uncertain, or rights-unresolved items out of approved content packs.
- Distinguish raw score from any estimated scaled score; never claim an estimate is official.

## Engineering guidance

- Inspect the existing Xcode project and code before assuming structure or toolchain.
- Keep business logic out of SwiftUI views; keep abstractions proportional to actual needs.
- Consider loading, empty, error, success, offline, accessibility, and app lifecycle states.
- Treat exam timer, answer persistence, resume, submission, and audio interruptions as correctness-sensitive behavior.
- Keep content/data schema versioned and plan compatibility before changing it.
- Do not add secrets to source control.

## Project baseline

- Xcode project `TOEICMaster.xcodeproj`, scheme `TOEICMaster`, iPhone only, iOS 17.0, Swift 5 language mode with default `MainActor` isolation (accepted owner decisions: personal study, iPhone, iOS 17; see the documentation repository's ADR-0002).
- Sources in `TOEICMaster/`, unit tests (Swift Testing) in `TOEICMasterTests/`, UI tests (XCTest) in `TOEICMasterUITests/`. Groups are folder-synchronized: new files in these folders join the target automatically; do not hand-edit `project.pbxproj` for ordinary file additions.
- Build and test: `xcodebuild test -project TOEICMaster.xcodeproj -scheme TOEICMaster -destination 'platform=iOS Simulator,name=iPhone 17'` (use any installed iPhone simulator). Run unit tests only with `-only-testing:TOEICMasterTests`.

## Workflow

1. Read relevant instructions, requirements, and implementation patterns.
2. For a new feature, run the `toeic-feature-spec` Skill (`$toeic-feature-spec` in Codex, `/toeic-feature-spec` in Claude Code) and save its approved contract in `docs/features/<SPEC-ID>-<slug>.md`. Existing code and old docs are evidence, not automatically the desired behavior.
3. Resolve and record `CONFLICT` and `APP_DIRECTION` QA questions with the owner. Do not implement against a spec with unresolved blocking questions.
4. Implement only against an approved spec ID/version. If desired behavior changes, update and reapprove the spec before dependent code changes.
5. Derive tests from the approved acceptance criteria. Tests establish conformance; they do not choose product direction.
6. Run relevant checks when requested or needed to support claims. Report exact commands and results; do not claim checks that were not run.
7. Review the diff for correctness, privacy, copyright, accessibility, and regressions.
8. Summarize spec ID/version, changes, verification, and unresolved decisions.

Do not commit, push, publish, release, or delete source material without explicit authorization. These instructions do not approve any proposed architecture or MVP scope by themselves.
