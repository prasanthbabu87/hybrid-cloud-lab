# Hybrid Cloud Lab

![CI](https://github.com/prasanthbabu87/hybrid-cloud-lab/actions/workflows/ci.yml/badge.svg)

The home page for a set of small Python projects about **hybrid cloud** governance. Hybrid cloud means a company's own data centre, AWS and Azure working together.

## The problem

Each of the three places has its own user list, server list, firewall rules and logs. Problems hide in the gaps between them: a leaver is removed from one system but not another, or a server is backed up in one place and forgotten in the next.

## Why an IT auditor cares

An auditor has to reach one conclusion about the whole company, not three separate ones. Each project here takes one audit question and answers it across all three places.

```mermaid
flowchart LR
    A[On-premises<br/>data centre] --> E[Exported lists,<br/>rules and logs]
    B[AWS] --> E
    C[Azure] --> E
    E --> T[Projects in this lab]
    T --> F[Findings an auditor<br/>can follow up]
```

The projects use made-up sample files. They never connect to a real cloud account.

## Hybrid cloud projects

| # | Project | What it does | Status |
|---|---|---|---|
| 1 | [hybrid-asset-inventory](https://github.com/prasanthbabu87/hybrid-asset-inventory) | Merges on-premises, AWS and Azure server lists into one asset register and flags unknown assets | In progress |
| 2 | hybrid-identity-drift | Compares Active Directory, AWS and Azure users to find leavers, orphaned accounts and excess admin rights | Planned |
| 3 | hybrid-firewall-auditor | Reads firewall rules from all three places and flags risky ones, such as remote login open to the internet | Planned |
| 4 | iac-guardrails | Checks Terraform files (cloud setup written as code) for unsafe settings before anything is deployed | Planned |
| 5 | hybrid-log-timeline | Combines on-premises, AWS and Azure logs into one timeline for investigations | Planned |
| 6 | backup-dr-checker | Checks backups against how much data and time the business can afford to lose | Planned |
| 7 | cloud-tag-governance | Checks that cloud resources carry the required owner and purpose labels | Planned |
| 8 | patch-compliance-tracker | Reports which servers are behind on security updates, compared with agreed deadlines | Planned |
| 9 | hybrid-change-tracker | Matches infrastructure changes to approved change tickets | Planned |

## Related IT audit projects

| Project | What it does |
|---|---|
| [access-review-agent](https://github.com/prasanthbabu87/access-review-agent) | AI agent that reviews who has access to a finance application and recommends what to remove |
| [audit-evidence-agent](https://github.com/prasanthbabu87/audit-evidence-agent) | AI agent that tests change management controls and writes an audit workpaper |

## Find your way around

- [ROADMAP.md](ROADMAP.md): what is being built, in order
- [JOURNAL.md](JOURNAL.md): a plain-English log of progress
- [docs/EXPLAINED.md](docs/EXPLAINED.md): what this repository is and how it stays accurate
- [docs/AUDIT-MAPPING.md](docs/AUDIT-MAPPING.md): which audit topic each project covers
- [AGENT.md](AGENT.md): the rules the AI assistant follows

## Check the pages

This repository has no tool to run. Its tests check that the project lists agree and that links between pages work.

```bash
git clone https://github.com/prasanthbabu87/hybrid-cloud-lab.git
cd hybrid-cloud-lab
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
ruff check .
pytest -q
```

Expected result:

```text
4 passed
```

Built with AI pair-programming (Claude) as part of a hands-on learning project.
