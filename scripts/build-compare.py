#!/usr/bin/env python3
"""Write the network matrix in channels/compare.mdx from facts/facts.json.

The tables sit between {/* GENERATED:matrix */} and {/* /GENERATED:matrix */}.
Everything else on the page is written by hand. Run it after facts.json changes:

    python3 scripts/build-compare.py          # rewrites the block
    python3 scripts/build-compare.py --check  # fails if the block is out of date

`npm run check:facts` runs the same comparison, so a facts.json change without a
re-run fails CI.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "channels" / "compare.mdx"
START = "{/* GENERATED:matrix */}"
END = "{/* /GENERATED:matrix */}"
GROUPS = [
    ("social", "Social networks"),
    ("video", "Video and live"),
    ("business", "Business and discovery"),
    ("chat", "Chat and communities"),
    ("blog", "Blogs and newsletters"),
]


def cell(text: str) -> str:
    return text.replace("|", "\\|")


def render(facts: dict) -> str:
    out = [START, ""]
    for group, title in GROUPS:
        rows = [c for c in facts["channels"] if c["group"] == group]
        if not rows:
            continue
        out += [
            f"### {title}",
            "",
            "| Network | Text limit | How you connect | Text arrives as | Analytics | API `__type` |",
            "|---|---|---|---|---|---|",
        ]
        for c in rows:
            connect = c["connect"]
            how = f"**{connect['label']}**: {connect['text']}"
            api = ", ".join(f"`{name}`" for name in c["apiNames"])
            out.append(
                f"| [{cell(c['name'])}](/{c['docs']}) | {cell(c['textLimit'])} | {cell(how)} "
                f"| {cell(c['formatting'])} | {c['analyticsLabel']} | [{api}](/{c['api']}) |"
            )
        out.append("")
    notes = [c for c in facts["channels"] if c.get("statusNote")]
    if notes:
        out += ["Some networks have a condition of their own:", ""]
        out += [f"- **{c['name']}**: {c['statusNote']}" for c in notes]
        out.append("")
    out.append(END)
    return "\n".join(out)


def splice(text: str, block: str) -> str:
    i, j = text.find(START), text.find(END)
    if i < 0 or j < 0:
        raise SystemExit(f"{PAGE.relative_to(ROOT)}: the GENERATED:matrix markers are missing")
    return text[:i] + block + text[j + len(END):]


def main() -> int:
    facts = json.loads((ROOT / "facts" / "facts.json").read_text())
    text = PAGE.read_text()
    want = splice(text, render(facts))
    if "--check" in sys.argv:
        if want != text:
            print("channels/compare.mdx is out of date: run python3 scripts/build-compare.py")
            return 1
        print("channels/compare.mdx matches facts/facts.json")
        return 0
    PAGE.write_text(want)
    print("wrote channels/compare.mdx")
    return 0


if __name__ == "__main__":
    sys.exit(main())
