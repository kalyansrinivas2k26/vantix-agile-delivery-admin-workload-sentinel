# Import Runbook

1. Import `workflows/VANTIX-Agile-Delivery-Admin-Workload-Sentinel-v1.1.3-public.json` into n8n.
2. Keep the workflow inactive until environment configuration is complete.
3. Configure `GEMINI_API_KEY` in the target environment or replace the HTTP header with an n8n credential-backed equivalent.
4. Confirm the two Gemini HTTP Request nodes do not contain embedded secrets.
5. Execute the manual synthetic intake path only in a non-production environment.
6. Confirm the imported workflow contains `Mock Human Approval` and no obsolete Wait node.
7. Do not treat the demo backlog write or mock approval as production integrations.
