#!/usr/bin/env python3
"""Changelog check and release helper.

  changelog.py check [--base REF]  validate CHANGELOG.md; with --base, also require an entry
                                   when the change since REF touches roadmap content
  changelog.py version             print the newest released version
  changelog.py notes VERSION       print the notes of one version

Sections are `## Unreleased` (optional, first) or `## YYYY.MM (D Month YYYY)`, with
`YYYY.MM.N` for a further release in the same month. Newest first.
"""
import pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PATH = ROOT / "CHANGELOG.md"
CONTENT = ("roadmap/", "README.md", "assets/")   # a change here needs a changelog entry
HEADING = re.compile(r"^## (.+)$", re.M)
VERSION = re.compile(r"^(\d{4})\.(\d{2})(?:\.(\d+))? \((\d{1,2}) ([A-Z][a-z]+) (\d{4})\)$")
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
          "September", "October", "November", "December"]


def sections(text):
    """[(name, key, body)]: key is None for Unreleased, else (year, month, n)."""
    heads = list(HEADING.finditer(text))
    out, errors = [], []
    for i, h in enumerate(heads):
        title = h.group(1).strip()
        body = text[h.end():heads[i + 1].start() if i + 1 < len(heads) else len(text)].strip()
        if title == "Unreleased":
            if i:
                errors.append("`## Unreleased` must be the first section")
            out.append(("Unreleased", None, body)); continue
        m = VERSION.match(title)
        if not m:
            errors.append(f"bad heading `## {title}`: want `## YYYY.MM (D Month YYYY)`"); continue
        year, month, n, _day, month_name, date_year = m.groups()
        name = title.split(" ")[0]
        if not 1 <= int(month) <= 12:
            errors.append(f"{name}: month must be 01 to 12"); continue
        if month_name != MONTHS[int(month) - 1] or date_year != year:
            errors.append(f"{name}: the date in brackets is not in {MONTHS[int(month) - 1]} {year}")
        if not body:
            errors.append(f"{name}: empty section")
        out.append((name, (int(year), int(month), int(n or 0)), body))
    keys = [k for _, k, _ in out if k]
    if not keys:
        errors.append("no released version")
    if any(a <= b for a, b in zip(keys, keys[1:])):
        errors.append("versions must be newest first, with no repeats")
    return out, errors


def changed(base):
    diff = subprocess.run(["git", "diff", "--name-only", f"{base}...HEAD"], cwd=ROOT,
                          capture_output=True, text=True, check=True)
    return diff.stdout.split()


def main(argv):
    if not PATH.exists():
        sys.exit("CHANGELOG.md: missing")
    secs, errors = sections(PATH.read_text())
    cmd = argv[0] if argv else "check"

    if cmd == "check":
        if len(argv) == 3 and argv[1] == "--base":
            files = changed(argv[2])
            content = [f for f in files if f.startswith(CONTENT)]
            if content and "CHANGELOG.md" not in files:
                errors.append(f"{len(content)} roadmap file(s) changed with no CHANGELOG.md "
                              "entry: add a line under `## Unreleased`")
        if errors:
            sys.exit("\n".join(f"CHANGELOG.md: {e}" for e in errors))
        newest = next(name for name, key, _ in secs if key)
        print(f"OK: changelog valid, newest version {newest}")
    elif errors:
        sys.exit("\n".join(f"CHANGELOG.md: {e}" for e in errors))
    elif cmd == "version":
        print(next(name for name, key, _ in secs if key))
    elif cmd == "notes" and len(argv) == 2:
        body = next((b for name, key, b in secs if key and name == argv[1]), None)
        if body is None:
            sys.exit(f"CHANGELOG.md: no version {argv[1]}")
        print(body)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
