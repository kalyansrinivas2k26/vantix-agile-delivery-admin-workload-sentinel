# Changelog

## Unreleased — Project 2 evidence hardening v3

- Converted the proposed README into the merge-ready `README.md`.
- Corrected approval wording to **identity-field-bound**, not authenticated identity.
- Added an executable graph-invariant validator.
- Added 9 exact-node-code offline tests covering approval failures, malformed AI output, outcome verification and a 20-record Six Sigma fixture.
- Added machine-readable offline test results with explicit non-n8n evidence classification.
- Added GitHub presentation and freeze-gap checklists.
- Added root `SECURITY.md`.
- Reclassified the internal score from 90 to **94/100** based only on newly executed offline evidence and corrected rubric categorisation.
- Credential rotation, provider/n8n adversarial execution, demo and real business outcome remain unclaimed.

## Unreleased — Final merge-ready v5

- Corrected credential-status wording to evidence-safe `rotation/revocation not evidenced; gate OPEN`.
- Expanded secret scanning to JS/HTML and common assignment/query-string patterns.
- Added Markdown anchor validation.
- Added workflow-hash/evidence reconciliation.

## Unreleased — v6 consistency and CI-logic correction

Independent review of v5 found two real gaps, both fixed here — score unchanged at 94/100, since both are consistency/CI-logic fixes, not new evidence:

- **`docs/SECURITY_EVIDENCE_BOUNDARY.md`** still carried the old, stronger "confirmed NOT been rotated" wording after v5 claimed it was corrected everywhere. Now matches the evidence-safe wording used consistently across `README.md`, `CREDENTIAL_ROTATION_REQUIRED.md`, `docs/QUALITY_SCORECARD.md`, and `CHANGELOG.md`.
- **`scripts/validate_remediation.py`'s scorecard check** recomputed the sum of the 11 dimension rows and compared it only to a number hardcoded in the script — it never verified that the document's own printed `**Total**` row actually matched that sum. Demonstrated directly: changing only the printed Total from 94 to 150, with all 11 dimension rows untouched, still passed CI. Fixed: the script now parses the printed Total row and cross-checks it against the recomputed sum directly, so the expected score is no longer a magic number that has to be manually kept in sync.
- Added machine-check of scorecard arithmetic.
- Added GitHub About/topics action.
- Removed stale handoff/prompt files from the merge overlay.
- Score remains 94/100; no new evidence was fabricated.


## Canonical v6 document cleanup

- Removed the redundant version-suffixed v6 handoff/review copies after promoting their current content into the canonical `FINAL_HANDOFF.md` and `INDEPENDENT_REVIEW_PROMPT_FINAL.md`.
- No workflow logic, evidence result, score or architecture changed.
