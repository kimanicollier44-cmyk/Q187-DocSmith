#!/usr/bin/env python3
"""Q187-DocSmith — README spec auditor (docs). Pure stdlib, offline, deterministic."""
import hashlib, json, os, sys
from pathlib import Path

WS = Path(os.environ.get("Q187_WS", Path.home() / "workspace"))

import re
SECTIONS = ["What is this about?", "What this does?", "How does this works?",
            "Requirements?", "Who is this for?", "Who is this against?",
            "Where to install this?", "How to install this?"]
EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF]")

def count_scripts(d):
    d = Path(d)
    n = sum(1 for p in d.rglob("*.py") if "__pycache__" not in str(p))
    if (d / "Dockerfile").exists():
        n += 1
    return n

def audit_readme(d):
    d = Path(d)
    text = (d / "README.md").read_text(errors="replace")
    items = []
    items.append(("cover pic referenced", "assets/cover.png" in text))
    items.append(("tech stack badges", "img.shields.io/badge" in text))
    for s in SECTIONS:
        items.append((f"section: {s}", s in text))
    mermaids = text.count("```mermaid")
    scripts = count_scripts(d)
    items.append((f"mermaid per script ({mermaids}>={scripts})", mermaids >= scripts))
    items.append(("structure tree present", "```text" in text and "\u251c" in text))
    items.append(("emojis throughout", len(EMOJI.findall(text)) >= 10))
    return items

def score(d):
    items = audit_readme(d)
    return sum(1 for _, v in items if v), len(items), items

def run_checks():
    items = []
    here = Path(__file__).parent
    got, total, _ = score(here)
    items.append((f"own README meets the full spec ({got}/{total})", got == total))
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        Path(td, "README.md").write_text("# Bare\nno sections here\n")
        Path(td, "main.py").write_text("pass\n")
        g2, t2, _ = score(td)
        items.append(("bare README fails the audit", g2 < t2))
    items.append(("spec has 8 question sections", len(SECTIONS) == 8))
    return items

def main(argv):
    mode = argv[1] if len(argv) > 1 else "checks"
    if mode == "checks":
        items = run_checks()
        ok = sum(1 for _, v in items if v)
        for label, v in items:
            print(("PASS " if v else "FAIL ") + label)
        print(f"CHECKS {ok}/{len(items)}")
        return 0 if ok == len(items) else 1
    if mode == "audit":
        got, total, items = score(argv[2])
        for label, v in items:
            print(("PASS " if v else "FAIL ") + label)
        print(f"score: {got}/{total}")
        return 0 if got == total else 1
    if mode == "report":
        targets = [("Quantum187", WS / "quantum187")]
        targets += [(f"Q187x{n}", WS / f"q187x{n}") for n in range(2, 52)]
        targets.append(("Repo-DivisionX", WS / "repo-divisions"))
        full = 0
        for name, d in targets:
            if (d / "README.md").exists():
                got, total, _ = score(d)
                full += got == total
                print(f"{name:<16} {got}/{total}")
        print(f"full-spec READMEs: {full}/{len(targets)}")
        return 0
    print(__doc__)
    return 1

if __name__ == "__main__":
    sys.exit(main(sys.argv))
