# Security
- Never commit tokens, app secrets, passwords, private media or signed URLs. GitHub Secrets only. Rotate/revoke exposed credentials immediately.
- Use official OAuth/Meta authorization; no browser password automation, scraping or fake engagement. Assign least necessary privileges and restrict repository write access. Workflow edits can access repository secrets, so trust contributors and review changes.
- Starter queue is empty and publishing is off by default. Manual preview does not make API calls. Live requires explicit variable and authorized content; the username guard blocks a wrong account.
- Shared concurrency group serializes this repository's publisher; other repositories are not covered. Do not run overlapping schedulers. Duplicate protection checks IDs and exact URL hashes, not perceptually identical media at different URLs. Pending state is persisted before publishing; uncertain outcomes must be reconciled.
- Public media URLs intentionally expose the approved media; avoid sensitive content. Git history and logs may retain information. Keep an operational repository private when feasible, with a separate public media host.
- Report security issues privately to the repository maintainer through GitHub private vulnerability reporting if enabled; do not file public issues containing credentials.
- Review third-party dependencies and pin action commit SHAs for hardened deployments. This starter uses maintained major action tags for readability and has not received an independent security audit.
