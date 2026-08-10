# Project 2 — Final Merge-Ready Handoff v6

## Status

**READY FOR CONTROLLED GITHUB MERGE.**

**Internal evidence score: 94/100.** No score increase was taken for documentation/validator consistency fixes.

## Final v6 corrections

Independent review of v5 verified almost everything it claimed — anchor validation, expanded secret scanning, workflow-hash reconciliation, graph invariants, and the 9/9 offline tests were all reproduced directly and confirmed genuine. Two things were not quite right. Both are fixed here. Score stays at **94/100** — neither fix is new evidence, both are consistency/CI-logic corrections.

## Fix 1: incomplete credential wording

v5's own summary said the "owner-confirmed not rotated" statement was removed and replaced with the evidence-safe "not evidenced / gate OPEN" framing. That was true in `README.md`, `CREDENTIAL_ROTATION_REQUIRED.md`, `docs/QUALITY_SCORECARD.md`, and `CHANGELOG.md` — but **`docs/SECURITY_EVIDENCE_BOUNDARY.md` still had the old wording**, unchanged. One file disagreed with the other four on the same fact. Now synced — verified with a repo-wide grep that the old phrasing doesn't appear anywhere.

## Fix 2: the scorecard check didn't verify what it claimed to verify

v5 claimed "scorecard arithmetic is machine-checked to 100 total weight / 94 total score." True, but only partially: the script recomputed the sum of the 11 dimension rows and compared that sum to a number **hardcoded in the Python script itself** — it never read or checked the document's own printed `**Total**` row against that sum.

Proven directly: left all 11 dimension rows untouched, changed only the printed Total from `**94**` to `**150**`, ran the validator — it printed `VALIDATION PASSED` regardless. A document visibly claiming 150/100 would have passed CI.

Fixed: the script now parses the `**Total**` row and asserts it equals the recomputed sum of the 11 dimensions, instead of comparing against a magic number that has to be manually remembered and updated every time the real score changes.

## Verification (rerun after both fixes, not just before)

```
$ python3 scripts/validate_remediation.py
VALIDATION PASSED
...
- Scorecard arithmetic reconciles: dimensions sum to 100 weight / 94 score, matching the printed Total row

$ python3 scripts/checksums.py --write && python3 scripts/checksums.py
SHA256SUMS PASSED

$ python3 scripts/validate_graph_invariants.py
GRAPH INVARIANTS PASSED

$ node tests/offline_exact_node_tests.js ...
(9/9 PASS, matches committed evidence)
```

Re-ran every negative test from the v5 review after making these two fixes, to confirm nothing regressed:
- broken anchor → still correctly fails
- fake secret in `.js` → still correctly fails
- real dimension-score tamper (94→95) → still correctly fails
- workflow drift without evidence regen → still correctly fails
- **new: Total-row-only tamper (94→150, dimensions untouched) → now correctly fails** (this is the bug that was just fixed)

## Nothing else changed

All v5 content otherwise carried forward unchanged — the offline test harness, graph invariants, Six Sigma fixture, competitive positioning, and every other file are identical to v5.

## Remaining live gates

- Push the final repository tree.
- Require the exact GitHub Actions run for that commit to pass.
- Recheck the live README/About/evidence links.
- Freeze Project 2.

Historical provider-side Gemini credential rotation/revocation remains an evidence/security action outside this repository package; the repository does not claim it has been completed.
