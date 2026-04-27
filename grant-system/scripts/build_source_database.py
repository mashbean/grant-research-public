#!/usr/bin/env python3

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DEFAULT_MANIFEST = ROOT / "data" / "source-manifest.csv"
DEFAULT_OUTPUT = ROOT / "data" / "processed" / "source-index.md"


@dataclass(frozen=True)
class SourceRow:
    title: str
    source_type: str
    location: str
    public_status: str
    claims_supported: str
    do_not_publish: str


def read_manifest(path: Path) -> list[SourceRow]:
    if not path.exists():
        raise FileNotFoundError(f"Missing manifest: {path}")

    rows: list[SourceRow] = []
    with path.open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        required = {
            "title",
            "source_type",
            "location",
            "public_status",
            "claims_supported",
            "do_not_publish",
        }
        missing = required.difference(reader.fieldnames or [])
        if missing:
            raise ValueError(f"Missing manifest columns: {', '.join(sorted(missing))}")

        for row in reader:
            rows.append(
                SourceRow(
                    title=(row.get("title") or "").strip(),
                    source_type=(row.get("source_type") or "").strip(),
                    location=(row.get("location") or "").strip(),
                    public_status=(row.get("public_status") or "").strip(),
                    claims_supported=(row.get("claims_supported") or "").strip(),
                    do_not_publish=(row.get("do_not_publish") or "").strip(),
                )
            )
    return rows


def render_index(rows: list[SourceRow]) -> str:
    lines = [
        "# Source Index",
        "",
        "This generated index summarizes source metadata without copying private source content.",
        "",
        "| Title | Type | Location | Public status | Claims supported | Do not publish |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for row in rows:
        lines.append(
            "| "
            + " | ".join(
                [
                    row.title,
                    row.source_type,
                    row.location,
                    row.public_status,
                    row.claims_supported,
                    row.do_not_publish,
                ]
            )
            + " |"
        )
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build a sanitized Markdown source index from a CSV manifest."
    )
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    rows = read_manifest(args.manifest)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(render_index(rows), encoding="utf-8")
    print(args.output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
