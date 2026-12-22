# Roadmap

Projects are built in this order, one at a time. The aim is up to three new projects a month, each starting only after the one before it has a working first version.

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

## What the statuses mean

- **Planned**: not started, so there is no link yet.
- **In progress**: some of it works today. The project's README says which parts.
- **Finished**: every item on its first-version checklist is done. Improvements may continue.

## After project 9

New hybrid cloud governance ideas will be added here.
