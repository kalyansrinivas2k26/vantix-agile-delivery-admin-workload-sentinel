# Defect Register

## DEF-001 — Duplicate comparison data lost during normalization

**Observed:** A deliberate duplicate returned `recordsEvaluated=0`, `similarityScore=0` and `isDuplicate=false`.

**Root cause:** `existingOpenItems` was discarded by normalization, leaving Node 02 with no comparison records.

**Correction:** Preserve `existingOpenItems` after successful normalization and pass it to duplicate detection.

**Regression:** The duplicate fixture subsequently evaluated one comparison record with similarity `1.0` and routed through the duplicate True branch; the non-duplicate fixture with an empty comparison list subsequently routed to DoR scoring.

**Permanent control:** Keep both duplicate and non-duplicate cases in the test catalogue.

## DEF-002 — Wait-node portfolio approval dependency

**Observed:** The original wait/resume design created execution-specific webhook dependency and avoidable portfolio-demo friction.

**Correction:** Portfolio Preview uses a clearly labelled `Mock Human Approval` node while preserving deterministic approval validation and identity binding.

**Limitation:** Production implementation should use authenticated real reviewer identity and approval infrastructure.

## DEF-003 — Provider key present in archived development export

**Observed:** Earlier archived JSON contained an embedded Gemini API key.

**Correction:** Public export replaces embedded provider keys with `{{$env.GEMINI_API_KEY}}`, removes unnecessary workflow identifiers and remains inactive on import.

**Outstanding owner action:** Rotate the previously exposed credential before any further use.
