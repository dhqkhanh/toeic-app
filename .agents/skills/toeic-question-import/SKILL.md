---
name: toeic-question-import
description: Use when extracting or preparing permitted TOEIC study material as structured draft questions with provenance, or when turning a reviewed source into an import-ready content draft. Do not use to guess missing answers, bypass copyright review, or publish unverified content.
---

# TOEIC question import

## Workflow

1. Read the content architecture and inspect the requested source and its permissions. If source identity or reproduction rights are unclear, stop before copying content into Git and report the missing evidence.
2. For annual ZIP bundles stored in `private-reference/originals/`, use `scripts/archive_inventory.py` to inventory them. Run `python3 codex/skills/toeic-question-import/scripts/archive_inventory.py` to list archives and nested ZIP contents without extracting. Use `--extract --extract-nested` only when extraction is requested or necessary; this writes into `private-reference/working/<year>/`, refuses to overwrite existing files, rejects unsafe ZIP paths and does not alter originals. Keep the year grouping and original filenames. If an archive name does not identify one unambiguous year, ask the owner where it belongs.
3. Report inventory by year and by evidence type: Reading/Listening PDFs, audio, answer-key candidates, transcript/script candidates, and other materials. A filename or file presence proves only that a file exists; do not claim it contains an answer key or transcript until its contents are reviewed. State “not found in this archive” rather than claiming the source never existed. Flag mixed-year bundles, unexpected nested archives, unreadable files, and mismatched counts.
4. Keep original PDFs/audio outside Git. Record source identifier, exam/form if known, page or location, intake date, origin type, rights status, and review state.
5. Extract/OCR only the material needed for the authorized task. Preserve uncertain text as uncertain; do not silently normalize ambiguous characters, punctuation, or choices.
6. Create structured **draft** content using the currently approved schema, if one exists. If no approved schema exists, do not invent a production contract; prepare a clearly labeled proposal or ask which draft format to use.
7. Capture the source answer key and its location only when present. Never infer or generate a missing correct answer. Leave it unresolved and set review state to `NEEDS_REVIEW`.
8. Distinguish source-extracted content from original human-authored and AI-proposed material. AI assistance does not count as verification.
9. Run available structural checks for IDs, fields, option membership, references, duplicates, OCR concerns, provenance, rights status, and approval gate. A passing structural check does not establish academic accuracy or legal rights.
10. Present uncertain fields and discrepancies for human review. Do not mark content `VERIFIED` or import it into an approved pack without authorized human verification and distribution clearance.

## Guardrails

- Do not add copyrighted PDF/audio, answer key, transcript, or substantial question content to a public repository without verified redistribution rights.
- Do not reconstruct missing source material or provide answers from model knowledge.
- Do not treat OCR confidence, model confidence, or a validator pass as human review.
- Keep identifiers traceable and stable; never overwrite a distinct source record to hide a discrepancy.

## Completion criteria

Every draft item has source provenance, origin, rights status, review status, and unresolved fields clearly represented. No answer or rights claim is fabricated; validation results and items needing human review are reported.
