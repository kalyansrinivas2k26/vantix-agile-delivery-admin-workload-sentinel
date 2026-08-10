# Security Policy

## Public Portfolio Preview

This repository is a sanitized portfolio artifact, not a production security certification.

### Report a problem

Do not open a public issue containing credentials, access tokens, customer data or exploitable secrets.

### Public-artifact rules

- no active credentials or provider keys;
- no customer-identifying production data;
- AI output remains non-authoritative for approval/persistence;
- malformed/adverse AI output must fail closed;
- human approval is required before backlog persistence;
- demo identity fields must not be described as authenticated production identity;
- documented security controls must not be described as executed unless test evidence exists.

### Historical credential status

A prior archived development export exposed a Gemini credential. The current public artifact is sanitized, but credential rotation/revocation remains **owner-confirmation required** unless independent evidence is supplied.

See `docs/SECURITY_EVIDENCE_BOUNDARY.md`.
