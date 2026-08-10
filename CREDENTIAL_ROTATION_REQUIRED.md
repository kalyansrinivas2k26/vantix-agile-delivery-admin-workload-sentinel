# ⚠️ CREDENTIAL ROTATION — SECURITY GATE NOT YET CLOSED

**Repository evidence status:** rotation/revocation of the previously exposed Gemini credential is **not evidenced in this package**.

The public package itself has been scanned and contains no credential-shaped Gemini key. That is repository hygiene; it is **not proof that the previously exposed provider credential has been revoked**.

## Security treatment

Until provider-side rotation/revocation evidence exists, treat the previously exposed credential as compromised and the security gate as **OPEN**.

## What this repository can prove

- The current public workflow export contains no embedded Gemini API key.
- Repository validation scans public text/code artifacts for common secret patterns.
- CI requires this security-status file so the unresolved gate cannot disappear silently.

## What this repository cannot prove

A repository cannot prove that a provider credential was revoked merely because the current files are sanitized.

## Owner action required outside GitHub

1. Open Google AI Studio / Google Cloud Console for the account that issued the exposed key.
2. Revoke the exposed key.
3. Generate a replacement only if still needed.
4. Store the replacement only in the n8n credential store / approved secret manager.
5. Retain provider-side evidence of the revocation/rotation date.
6. Only then update this file and the Security Evidence Boundary from **OPEN** to **CLOSED**.

## Claim rule

Do not write `rotated`, `revoked`, `closed`, or an effective date until provider-side evidence exists.
