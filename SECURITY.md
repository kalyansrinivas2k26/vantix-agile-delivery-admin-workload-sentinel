# Security Policy

Public artifacts must not contain live credentials, OAuth secrets, provider API keys, webhook-resume tokens, customer records or unnecessary environment identifiers.

The included n8n workflow is inactive on import and uses `{{$env.GEMINI_API_KEY}}` rather than an embedded provider key.

An earlier archived development export contained a Gemini API key. That archived file must not be published, and the credential must be rotated before further use.

Any future secret exposure requires credential rotation, public-artifact remediation, a fresh secret scan and an auditable corrective-action record.
