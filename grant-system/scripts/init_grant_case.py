#!/usr/bin/env python3

from __future__ import annotations

import re
import shutil
import sys
from datetime import date
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
GRANT_SYSTEM = REPO_ROOT / "grant-system"
TEMPLATES = GRANT_SYSTEM / "templates"
CASES = REPO_ROOT / "cases"


def slugify(value: str) -> str:
    value = value.strip().lower()
    value = re.sub(r"\s+", "-", value)
    value = re.sub(r"[^a-z0-9\-_]+", "-", value)
    value = re.sub(r"-{2,}", "-", value).strip("-")
    return value or "grant-case"


def main() -> int:
    if len(sys.argv) < 2:
        print('Usage: python3 grant-system/scripts/init_grant_case.py "Grant Name"')
        return 1

    grant_name = " ".join(sys.argv[1:]).strip()
    case_name = f"{date.today().isoformat()}-{slugify(grant_name)}"
    case_dir = CASES / case_name

    if case_dir.exists():
        print(f"Case already exists: {case_dir}")
        return 1

    case_dir.mkdir(parents=True)

    files = {
        "grant-brief.md": "grant-brief-template.md",
        "requirements.md": "requirements-template.md",
        "research-notes.md": None,
        "evidence-register.md": "evidence-register-template.md",
        "open-questions.md": "open-questions-template.md",
        "draft-v1.md": None,
        "critique.md": "critique-template.md",
        "fact-check.md": "fact-check-template.md",
        "draft-v2.md": None,
        "submission-notes.md": None,
    }

    for output_name, template_name in files.items():
        target = case_dir / output_name
        if template_name is None:
            target.write_text("", encoding="utf-8")
        else:
            shutil.copyfile(TEMPLATES / template_name, target)

    summary = case_dir / "README.md"
    summary.write_text(
        "\n".join(
            [
                f"# {grant_name}",
                "",
                "## Workflow",
                "",
                "1. Fill in `grant-brief.md`.",
                "2. Researcher completes `requirements.md`, `research-notes.md`, and `evidence-register.md`.",
                "3. Drafter writes `draft-v1.md`.",
                "4. Critic writes `critique.md`.",
                "5. Fact Checker writes `fact-check.md`.",
                "6. Drafter revises into `draft-v2.md`.",
                "7. Final submission notes go into `submission-notes.md`.",
                "",
                "## Recommended shared sources",
                "",
                "- `../../grant-system/knowledge-base/source-index.md`",
                "- `../../grant-system/knowledge-base/reusable-assets.md`",
                "- `../../grant-system/workflow/multi-agent-grant-workflow.md`",
            ]
        )
        + "\n",
        encoding="utf-8",
    )

    print(case_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
