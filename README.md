# Grant Research

A public, privacy-safe grant research and proposal workflow.

This repository is designed as a reusable reference for people who need to research funders, structure proposal evidence, draft applications, and run reviews without exposing private organization, client, or personal information.

## What Is Included

- `grant-system/`: reusable workflow, role prompts, templates, and helper scripts
- `docs/`: public operating notes and publication safety guidance
- `examples/`: anonymized examples that show how the workflow fits together
- `cases/`: local working area for new grant cases
- `data/`: optional local source material and processed notes

## What Is Not Included

This public version intentionally excludes:

- private organization names and project-specific strategy
- personal names, contact details, legal entity records, and internal handoff notes
- raw source archives, media files, transcripts, and shared-drive symlinks
- funder-specific drafts that reveal an applicant's live strategy

## Quick Start

Create a new working case:

```bash
python3 grant-system/scripts/init_grant_case.py "Example Grant"
```

Then fill the generated files in this order:

1. `grant-brief.md`
2. `requirements.md`
3. `research-notes.md`
4. `evidence-register.md`
5. `draft-v1.md`
6. `critique.md`
7. `fact-check.md`
8. `draft-v2.md`
9. `submission-notes.md`

Before sharing any case publicly, run the publication checklist in `docs/publication-safety-checklist.md`.

## Core Principles

- Separate research, drafting, critique, and fact-checking.
- Treat every metric, deadline, amount, credential, and partnership claim as stale until verified.
- Use placeholders for private facts instead of publishing real applicant details.
- Keep raw evidence private unless it was already intended for publication.
- Publish methods and reusable structure, not confidential strategy.

## Repository Status

This is a public-safe template extracted from a private grant research workspace. It preserves the reusable workflow and removes applicant-specific materials.
