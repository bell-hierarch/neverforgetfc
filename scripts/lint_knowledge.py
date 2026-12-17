"""Mechanical knowledge checks. Run: python3 scripts/lint_knowledge.py

Checks:
1. Every page in _config/ and shared/ is listed in that folder's CONTEXT.md index.
2. Every page in _config/ and shared/ states a status (DECIDED, PROPOSED, OPEN or Status:).
3. Relative links in workspace markdown point at files that exist.
4. Every stage has a CONTEXT.md with Inputs, Process and Outputs sections.
5. shared/log.md is in Open Knowledge Format: "## YYYY-MM-DD" headings, newest first, entries
   "* **Ingest|Query|Lint|Setup**: title. text" (as hierarch-knowledge tools/kb_lint.py).

Reading for contradictions and stale claims is still a job for the agent.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP = {"site", "node_modules", ".git", "raw", "output"}  # outputs link to git-ignored mockups
problems = []

for folder in ("_config", "shared"):
    index = (ROOT / folder / "CONTEXT.md").read_text()
    for page in sorted((ROOT / folder).glob("*.md")):
        if page.name == "CONTEXT.md":
            continue
        if f"]({page.name})" not in index:
            problems.append(f"{folder}/{page.name}: not listed in {folder}/CONTEXT.md")
        if page.name != "log.md" and not re.search(r"DECIDED|PROPOSED|OPEN|Status:", page.read_text()):
            problems.append(f"{folder}/{page.name}: no status marker")

link = re.compile(r"\]\(([^)#\s]+)")
for md in ROOT.rglob("*.md"):
    if SKIP & set(md.relative_to(ROOT).parts):
        continue
    for target in link.findall(md.read_text()):
        if "://" in target or target.startswith("mailto:"):
            continue
        if not (md.parent / target).exists():
            problems.append(f"{md.relative_to(ROOT)}: broken link {target}")

for stage in sorted((ROOT / "stages").iterdir()):
    contract = stage / "CONTEXT.md"
    if not contract.exists():
        problems.append(f"stages/{stage.name}: missing CONTEXT.md")
        continue
    text = contract.read_text()
    for section in ("## Inputs", "## Process", "## Outputs"):
        if section not in text:
            problems.append(f"stages/{stage.name}/CONTEXT.md: missing {section}")

dates = []
for line in (ROOT / "shared" / "log.md").read_text().splitlines():
    if line.startswith("## ") and not re.match(r"^## \d{4}-\d{2}-\d{2}$", line):
        problems.append(f"shared/log.md: bad heading: {line}")
    elif line.startswith("## "):
        dates.append(line[3:])
    elif dates and line.startswith("* ") and not re.match(r"^\* \*\*(Ingest|Query|Lint|Setup)\*\*: .+", line):
        problems.append(f"shared/log.md: entry must start * **Ingest|Query|Lint|Setup**: {line[:60]}")
if dates != sorted(dates, reverse=True):
    problems.append("shared/log.md: date headings must run newest first")

print("\n".join(problems) or "OK: knowledge lint passed")
sys.exit(1 if problems else 0)
