# Failure Mode Analysis

| Failure mode | Effect | Control | Evidence / gap |
|---|---|---|---|
| Invalid intake | Weak work progresses | Normalize/validate + schema stop | Positive path evidenced; dedicated negative case open |
| Duplicate request | Duplicate backlog work | Similarity detector + duplicate route | Manual duplicate regression passed |
| Not-ready work | Refinement waste | DoR thresholds + stop/refinement route | Ready path evidenced; negative path open |
| Malformed story AI | Unsupported draft advances | Parse/schema validator + fail closed | Malformed live-provider test open |
| Malformed/adverse critique | Unsafe story progresses | Critique validator + safe-review gate | Positive path evidenced; negative test open |
| Forged/mismatched approval | Unauthorized persistence | Identity binding | Positive binding evidenced; mismatch test open |
| Duplicate re-run | Duplicate backlog record | Idempotency | Initial create evidenced; replay test open |
| Missing approved AC at verification | False completion claim | Fail closed to human review | Observed fail-closed behavior |
| Embedded secret | Credential compromise | Env-backed secret, CI secret scan | Public export passes; old key rotation open |
