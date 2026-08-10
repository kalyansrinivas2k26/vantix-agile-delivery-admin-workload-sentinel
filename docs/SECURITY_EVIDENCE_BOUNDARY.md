# Security & Responsible-AI Evidence Boundary

## Control map

| Risk | Control in design/implementation | Current evidence class | Residual gap |
|---|---|---|---|
| Malformed / unsafe AI output | deterministic story and critique validators | static + positive path + offline exact-node malformed-output tests | provider/n8n runtime adversarial execution |
| Excessive AI agency | AI cannot approve or own persistence | workflow structure | production authorization integration |
| Unsupported AI content | separate critique checks invented/unsupported content | workflow + controlled evidence | larger adversarial corpus |
| Identity mismatch | intake/story/approval identity fields checked before write | workflow + offline exact-node mismatch/missing-field tests | authenticated production identity provider |
| Duplicate work entering backlog | deterministic duplicate thresholds and human duplicate route | regression evidence | production backlog corpus |
| Credential leakage | sanitized public export + repository scans | static/repository evidence | historical provider credential must be treated as requiring rotation unless proven otherwise |
| Sensitive input disclosure | critique request deliberately limits evidence fields | workflow implementation | formal data-classification testing |
| Fail-open model behavior | invalid/adverse critique cannot advance | workflow + offline exact-node malformed story/critique tests | executed provider/network failure catalogue in n8n |

## OWASP-aligned review lens

The project explicitly considers:
- prompt/instruction injection risk;
- insecure model-output handling;
- sensitive-information disclosure;
- excessive agency;
- governance and accountability.

Where an attack scenario has not been executed and captured, this document labels the control as **documented/implemented**, not **tested**.

## Credential statement

An archived development export previously exposed a Gemini credential. **Provider-side rotation/revocation of this credential is not evidenced; the security gate remains OPEN.** No file in this repository or the live GitHub repository contains the literal key (independently re-scanned), but repository cleanliness is not proof of provider-side revocation — anyone who obtained the key from the original exposure can still use it until it is revoked at the provider.

**This is not a documentation problem and cannot be closed by editing this file.** The only fix is rotating/revoking the key in Google AI Studio or Google Cloud Console. See `CREDENTIAL_ROTATION_REQUIRED.md` at the repository root for the exact steps and the claim rule governing when this section may say `CLOSED`.

No security score point is awarded for this item until the owner confirms rotation with a date.


## Newly executed offline controls

See `OFFLINE_TEST_EVIDENCE.md`. These tests increase confidence in the published deterministic JavaScript while remaining explicitly separate from n8n/provider runtime security evidence.
