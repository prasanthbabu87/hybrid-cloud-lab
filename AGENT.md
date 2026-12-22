# How the AI assistant works here

These projects are built with an AI assistant (Claude) that runs on a schedule. This is a summary of its rules.

## What it builds

- Small, useful Python projects from [ROADMAP.md](ROADMAP.md), in order.
- One small, real change per commit. No filler commits and no backdating.
- Two commits per run on Monday, Tuesday, Thursday and Friday. Friday adds a journal entry.

## Safety

- No real cloud accounts, credentials or paid services. Nothing is deployed.
- Sample data is fictional. No secrets or real personal data are committed.
- No force-pushes, and no deleting branches or repositories.

## Quality

- Every change passes the linter, the tests and the demo in a fresh environment before it is pushed. A change that cannot be made to pass is discarded.
- Each project has a README, a plain-English `docs/EXPLAINED.md`, a `docs/AUDIT-MAPPING.md`, an MIT licence and automatic checks on GitHub.
- Each project keeps its plan and history in `.agent/PROGRESS.md`.

## When a project changes status

Update the table in both [README.md](README.md) and [ROADMAP.md](ROADMAP.md). The tests fail if they disagree.
