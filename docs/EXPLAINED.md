# This repository, in plain English

Think of a museum. Each project is a room, and this repository is the entrance hall: it has the map, the opening plan and the visitor log. There is no exhibit here.

| File | Its job |
|---|---|
| `README.md` | The map: every project, what it does and whether it is ready |
| `ROADMAP.md` | The opening plan: what gets built and in what order |
| `JOURNAL.md` | The log: what was built and what was learned |
| `AGENT.md` | The house rules for the AI assistant |
| `docs/AUDIT-MAPPING.md` | Connects each project to the audit topics it covers |
| `tests/test_hub.py` | Checks the pages agree with each other |
| `.github/workflows/ci.yml` | Tells GitHub to run those checks on every change |
| `.agent/PROGRESS.md` | The assistant's to-do list and history for this repository |

## Why a set of pages has tests

The project list appears in two places, so it is easy to update one and forget the other. The tests compare them. They also check that links between pages work, and that a planned project has no link, so the page never suggests something exists when it does not.

This is a small example of a **detective control**: a check that catches a mistake after it is made. It is the same idea the projects apply to servers, users and firewall rules.
