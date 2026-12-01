# Troubleshooting / समस्या का समाधान
| Symptom | What to check |
|---|---|
| Missing settings | Exact names and repository scope; secrets are not variables. |
| HTTP 401 / Meta 190 | Token validity, expiry/revocation, login mode and API host. Rotate exposed tokens. |
| Meta 100 | Correct Instagram numeric ID, supported API version, endpoint and asset relationship. |
| Meta 10 / 200 | App access, requested scopes, assigned Page/Instagram assets, content tasks, review requirements. |
| Account mismatch | Confirm exact username and numeric ID; never disable account guard. |
| Quota endpoint fails | Check current Meta reference for token/API mode and account permissions. |
| Green run, no post | Preview mode, publishing variable false, empty/unapproved queue or already used item. |
| Media container error | Direct public URL, correct JPEG/MP4 encoding, file size and dimensions per current Meta docs. |
| Git commit/push fails | Default branch protection, Actions write permissions or concurrent changes. If pending exists, reconcile before retry. |
| No scheduled runs | Workflow on default branch, Actions enabled, cron UTC, inactive public repository schedules and GitHub delays. |
| Pending publish | Check Instagram/Meta for actual post. Only after reconciliation update the ledger with confirmed status and media ID, or authorize a retry if no post occurred. |

Error numbers are clues, not proof of one specific cause. Read the latest log before editing. Do not paste credentials or raw response bodies. If the connector cannot access logs, share only a redacted screenshot of the failed step.
