"""Warn when a change makes the codebase bigger or messier than the task needs.

Usage: python3 check_lean_code.py [--base REF] [--max-lines N] [--exclude GLOB ...] [--strict]

Looks only at what this change touches, compared with --base (default HEAD^1,
which is the main branch side of a pull request's merge commit; check out with
fetch-depth: 2). Built output, data, lockfiles, images and fonts are skipped;
add --exclude for a repo's own generated folders.

  1. Size: code lines changed (default warn above 400), and files that look
     rewritten (half or more of the old file replaced).
  2. Copy-paste: new blocks of 8+ lines that already exist elsewhere.
  3. Python: unused imports and variables and over-complex functions (Ruff),
     and code nothing uses (Vulture), when those tools are installed.

Prints WARN lines (as GitHub annotations in Actions) and a summary. Exits 1
only with --strict and at least one warning, so it starts as a warn-only PR
check. Lean-changes skill in hierarch-skills explains the rules.
"""
import fnmatch
import os
import re
import shutil
import subprocess
import sys
from collections import defaultdict

CODE = (".py", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".css", ".html", ".sh")
# Static pages repeat their head and nav by design, so HTML counts toward size only.
PASTE_CODE = tuple(e for e in CODE if e != ".html")
MAX_EACH = 10       # warnings shown per kind; the rest are counted
ALWAYS_SKIP = ["*.min.js", "*.min.css", "node_modules/*", "dist/*", "build/*",
               "*/node_modules/*", "*/dist/*"]
WINDOW = 8          # lines in a copy-paste block
MIN_CHARS = 240     # ignore blocks too small to matter
REWRITE_MIN = 40    # deleted lines before a file can count as rewritten


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True, check=True).stdout


def parse_args(argv):
    opts = {"base": "HEAD^1", "max": 400, "exclude": [], "strict": False}
    it = iter(argv)
    for a in it:
        if a == "--base":
            opts["base"] = next(it)
        elif a == "--max-lines":
            opts["max"] = int(next(it))
        elif a == "--exclude":
            opts["exclude"].append(next(it))
        elif a == "--strict":
            opts["strict"] = True
        else:
            print(__doc__)
            sys.exit(2)
    return opts


def is_code(path, excludes):
    return path.endswith(CODE) and not any(fnmatch.fnmatch(path, g) for g in ALWAYS_SKIP + excludes)


def changed_files(base, excludes):
    """{path: (added, deleted)} for code files changed since base."""
    out = {}
    for line in git("diff", "--numstat", "-M", base, "HEAD").splitlines():
        added, deleted, path = line.split("\t", 2)
        if "=>" in path:  # rename: keep the new name
            path = re.sub(r"\{.*? => (.*?)\}", r"\1", path).replace("//", "/")
            path = path.split(" => ")[-1]
        if added != "-" and is_code(path, excludes):
            out[path] = (int(added), int(deleted))
    return out


def added_lines(base, paths):
    """{path: set of line numbers added in HEAD}."""
    lines = defaultdict(set)
    if not paths:
        return lines
    current = None
    for row in git("diff", "-U0", "-M", base, "HEAD", "--", *paths).splitlines():
        if row.startswith("+++ "):
            current = row[6:] if row.startswith("+++ b/") else None
        elif row.startswith("@@") and current:
            m = re.search(r"\+(\d+)(?:,(\d+))?", row)
            start, count = int(m.group(1)), int(m.group(2) or 1)
            lines[current].update(range(start, start + count))
    return lines


def old_length(base, path):
    try:
        return git("show", f"{base}:{path}").count("\n")
    except subprocess.CalledProcessError:
        return 0  # new file


def significant(path):
    """[(line number, normalised text)] skipping blank and trivial lines."""
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            rows = f.read().splitlines()
    except OSError:
        return []
    keep = []
    for n, text in enumerate(rows, 1):
        t = " ".join(text.split())
        if len(t) > 3 and not re.fullmatch(r"[\[\](){};,<>/\\\"'`#*=-]*", t):
            keep.append((n, t))
    return keep


def copy_paste(changed, new_lines, excludes):
    """Blocks added in this change that match a block somewhere else."""
    files = [p for p in git("ls-files").splitlines()
             if is_code(p, excludes) and p.endswith(PASTE_CODE) and os.path.exists(p)]
    seen = defaultdict(list)  # window text -> [(path, first line)]
    sig = {p: significant(p) for p in files}
    for path, rows in sig.items():
        for i in range(len(rows) - WINDOW + 1):
            chunk = rows[i:i + WINDOW]
            text = "\n".join(t for _, t in chunk)
            if len(text) >= MIN_CHARS:
                seen[text].append((path, chunk[0][0], chunk[-1][0]))
    found, reported = [], set()
    for text, places in seen.items():
        if len(places) < 2:
            continue
        for path, first, last in places:
            if path not in changed or not set(range(first, last + 1)) & new_lines.get(path, set()):
                continue
            other = next(p for p in places if p[:2] != (path, first))
            key = (path, first // WINDOW, other[0])
            if key not in reported:
                reported.add(key)
                found.append((path, first, f"lines {first}-{last} repeat {other[0]}:{other[1]}; reuse or share that code instead of copying it"))
    return found


def python_checks(changed, excludes):
    py = [p for p in changed if p.endswith(".py") and os.path.exists(p)]
    found, notes = [], []
    if not py:
        return found, notes
    if shutil.which("ruff"):
        res = subprocess.run(["ruff", "check", "--isolated", "--select", "F401,F841,C901",
                              "--output-format", "concise", "--exit-zero", *py],
                             capture_output=True, text=True)
        for row in res.stdout.splitlines():
            m = re.match(r"(.+?):(\d+):\d+: (\w+) (.+)", row)
            if m:
                found.append((m.group(1), int(m.group(2)), f"{m.group(3)} {m.group(4).replace('[*] ', '')}"))
    else:
        notes.append("Ruff not installed, Python lint skipped (pip install ruff)")
    if shutil.which("vulture"):
        all_py = [p for p in git("ls-files", "*.py").splitlines()
                  if is_code(p, excludes) and os.path.exists(p)]
        res = subprocess.run(["vulture", "--min-confidence", "80", *all_py], capture_output=True, text=True)
        for row in res.stdout.splitlines():
            m = re.match(r"(.+?):(\d+): (.+)", row)
            # Ruff already reports unused imports and variables; keep Vulture's other finds.
            if m and m.group(1) in changed and not m.group(3).startswith(("unused import", "unused variable")):
                found.append((m.group(1), int(m.group(2)), m.group(3)))
    else:
        notes.append("Vulture not installed, dead-code check skipped (pip install vulture)")
    return found, notes


def main(argv):
    opts = parse_args(argv)
    try:
        git("rev-parse", "--verify", opts["base"])
    except subprocess.CalledProcessError:
        print(f"lean-code: base '{opts['base']}' not found; check out with fetch-depth: 2. Skipped.")
        return 0
    changed = changed_files(opts["base"], opts["exclude"])
    warns = []  # (path or None, line or None, message)

    total = sum(a + d for a, d in changed.values())
    if total > opts["max"]:
        warns.append((None, None, f"{total} code lines changed across {len(changed)} files "
                      f"(over {opts['max']}). Split it into smaller PRs, or say in the PR why it must be one."))
    for path, (added, deleted) in sorted(changed.items()):
        before = old_length(opts["base"], path)
        if before and deleted >= REWRITE_MIN and deleted >= before / 2:
            warns.append((path, 1, f"{deleted} of {before} lines replaced: this looks like a rewrite. "
                          "Change only what the task needs, or get James's OK for a rewrite."))

    new_lines = added_lines(opts["base"], list(changed))
    py_found, notes = python_checks(changed, opts["exclude"])
    for kind, found in (("copy-paste", copy_paste(changed, new_lines, opts["exclude"])), ("Python", py_found)):
        warns += found[:MAX_EACH]
        if len(found) > MAX_EACH:
            notes.append(f"{len(found) - MAX_EACH} more {kind} warning(s) not shown; run the script locally for all")

    in_actions = os.environ.get("GITHUB_ACTIONS") == "true"
    for path, line, msg in warns:
        if in_actions:
            loc = f" file={path},line={line}" if path else ""
            print(f"::warning{loc}::{msg}")
        else:
            print(f"WARN {path + ':' + str(line) + ': ' if path else ''}{msg}")
    for note in notes:
        print(f"NOTE {note}")
    print(f"lean-code: {total} code lines changed in {len(changed)} files, {len(warns)} warning(s)")
    return 1 if opts["strict"] and warns else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
