#!/usr/bin/env python3
"""Add `publish: true` to every note in the vault (skipping .obsidian and template folders)."""
import re, sys
from pathlib import Path
vault = Path(sys.argv[1]); skip = {".obsidian", "04-Templates"}
FM = re.compile(r"\A---[ \t]*\n(.*?\n)---[ \t]*(?:\n|\Z)", re.S)
n = 0
for p in sorted(vault.rglob("*.md")):
    if skip & set(p.parts) or p.name.startswith("."):
        continue
    t = p.read_text(encoding="utf-8")
    m = FM.match(t)
    if m:
        fm = m.group(1)
        if re.search(r"^publish:", fm, re.M):
            fm = re.sub(r"^publish:.*$", "publish: true", fm, flags=re.M)
        else:
            fm = "publish: true\n" + fm
        t = "---\n" + fm + t[m.end(1):]
    else:
        t = "---\npublish: true\n---\n" + t
    p.write_text(t, encoding="utf-8"); n += 1
print(n, "notes tagged")
