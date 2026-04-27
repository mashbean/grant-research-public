# Grant System

This folder contains a reusable operating system for grant research and proposal drafting.

## Structure

- `agents/`: role specs for `Researcher`, `Drafter`, `Critic`, and `Fact Checker`
- `templates/`: starter files for each new application case
- `workflow/`: end-to-end multi-agent workflow
- `knowledge-base/`: public-safe reusable framing and source hygiene notes
- `scripts/`: helper scripts for scaffolding cases and building a sanitized source index

## Suggested Use

1. Read `workflow/multi-agent-grant-workflow.md`.
2. Review `knowledge-base/source-index.md` and `knowledge-base/reusable-assets.md`.
3. Create a new case:

```bash
python3 grant-system/scripts/init_grant_case.py "Grant Name"
```

4. Fill in the generated `grant-brief.md`.
5. Run the work in this order:

- `Researcher`
- `Drafter`
- `Critic`
- `Fact Checker`
- `Drafter` revision

## Publication Safety

Treat every case as private by default. Do not publish raw evidence, legal records, personal details, unreleased strategy, private metrics, or named partner claims unless they are already approved for public release.
