# TOEIC Master (iOS)

Personal TOEIC Listening & Reading study app for iPhone. Built with Swift and SwiftUI; minimum iOS 17.0. Not distributed.

Product requirements, standards, ADRs, and open decisions live in the companion documentation repository. Feature specs for this app are saved in `docs/features/`.

## Requirements

- Xcode 26 or later with an iOS Simulator runtime

## Build and test

```sh
xcodebuild test -project TOEICMaster.xcodeproj -scheme TOEICMaster \
  -destination 'platform=iOS Simulator,name=iPhone 17'
```

Pick any installed iPhone simulator (`xcrun simctl list devices available`). To run on your own iPhone, open the project in Xcode and select your Personal Team under Signing & Capabilities.

## Layout

```text
TOEICMaster/          app sources and assets (folder-synchronized with Xcode)
TOEICMasterTests/     unit tests (Swift Testing)
TOEICMasterUITests/   UI tests (XCTest)
docs/features/        approved feature specs
```

## Content

Exam PDFs, audio, answer keys, and transcripts are never committed. See `AGENTS.md`.
