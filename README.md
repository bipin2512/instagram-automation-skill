# Instagram Automation Skill v1.0
**An open-source, preview-first AI agent playbook and GitHub Actions starter for authorized Instagram publishing.**

Created by **Bisastickverse** · MIT License

## What it does
- Guides ChatGPT or another compatible agent through professional account setup, content planning, troubleshooting and publishing verification.
- Publishes one approved photo or Reel per scheduled run using official Meta Graph API endpoints.
- Supports explicit Facebook Login or Instagram Login mode; verifies the exact target account and publishing quota endpoint.
- Records pending and published items in Git before/after the public action; blocks uncertain retries and repeated IDs/URLs.

It does **not** install a ChatGPT plugin, automatically obtain Meta permissions, create videos, host media, fetch live news, or guarantee growth. The agent can help plan or create content using separately available tools. This repository starts with an empty queue and live publishing disabled.

## Start here
| Guide | Link |
|---|---|
| English setup | [Quickstart](docs/QUICKSTART.en.md) |
| Hindi / Hinglish setup | [Quickstart Hindi](docs/QUICKSTART.hi.md) |
| Workflow diagram | [Workflow](docs/WORKFLOW.md) |
| AI instructions | [SKILL.md](SKILL.md) |
| Troubleshooting | [Errors](docs/TROUBLESHOOTING.md) |
| Security | [Security policy](SECURITY.md) |
| Sample queue | [Example](examples/queue.example.json) |
| 30-day content planning | [Prompt and calendar](examples/CONTENT_PLAN.md) |

## Install
Create a new repository, extract the ZIP and upload its contents including the hidden `.github` directory. Keep your operating repository private where possible; use separately hosted public direct media URLs. Do not put secrets in files. Alternatively use `git init`, commit, then push to your own new remote. For an existing project, merge carefully and disable competing schedules first. Run offline tests and verify the account before turning on publishing.

## Use with ChatGPT
Attach SKILL.md and say: “Use this skill to guide and automate my Instagram account using my authorized GitHub connector and official Meta API. Ask me only for essential authorization. Explain in simple Hinglish.” Native skill import is host-dependent; consult your host's instructions. This package does not itself provide connector access.

## Default schedule
12:15 PM Dubai (08:15 UTC): approved photo; 7:15 PM Dubai (15:15 UTC): approved Reel. Edit cron for other timezones (including daylight-saving changes). GitHub may delay scheduled runs or disable schedules in inactive public repositories. No eligible approved item means no post. Green workflow alone does not prove publication.

## Tests and release status
`python -m pip install -r requirements.txt` then `python -m unittest discover -s tests -v`. Tests use mocks only, no real credentials or publishing. Live API integration must be verified per account. Review action versions, dependency versions and official API docs before production. Use a protected repository and trusted collaborators; workflow commit permissions must allow ledger persistence.

## Credits
Bisastickverse — project concept and developer credit. Independent community starter, not an official Meta, Instagram, GitHub or OpenAI product. MIT applies to the original code and documentation, not third-party trademarks or media.
