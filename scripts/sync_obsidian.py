#!/usr/bin/env python3
"""Sync Obsidian notes into Jekyll posts.

A note is published only if its frontmatter has `publish: true`.
Optional frontmatter: title, date (YYYY-MM-DD[ HH:MM]), tags, slug.
The vault is only ever read, never modified. Posts written by this script carry
`obsidian_sync: true`; only those are ever overwritten or deleted here.

Usage: scripts/sync_obsidian.py [--vault PATH] [--dry-run]
"""
import argparse, datetime as dt, os, re, shutil, sys, unicodedata
from pathlib import Path
import yaml

DEFAULT_VAULT = "/Users/hetthakkar/Desktop/Research/Obsidian"
BLOG = Path(__file__).resolve().parent.parent
POSTS, IMG = BLOG / "_posts", BLOG / "assets" / "obsidian"
IMG_EXT = {".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp"}
FM_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*(?:\n|\Z)", re.S)


# Blog section for each note (lowercase note stem). A `section:` key in the note's
# frontmatter wins; otherwise this map; otherwise the note's parent folder name.
SECTIONS = {
    "chaos and reductionism": "Chaos Theory", "hamiltonian phase space": "Chaos Theory",
    "principle of least action": "Chaos Theory", "higher dimensions vs configuration space": "Chaos Theory",
    "game of life- taxonomy": "Cellular Automata",
    "eigen decomposition": "Mathematics", "forward euler integration": "Mathematics",
    "linear algebra": "Mathematics", "the four fundamental subspaces": "Mathematics",
    "transpose of a matrix": "Mathematics", "differential equation orders": "Mathematics",
    "optimizer": "Deep Learning", "positional encoding": "Deep Learning",
    "tokenizer": "Deep Learning", "architectural paradigms": "Deep Learning",
    "beta waves 13-30hz": "EEG", "erd-ers": "EEG", "mu rhythm 7.5-12.5hz": "EEG",
    "ch2 the return of chaos": "Books", "preface": "Books", "chapter 2": "Books",
    "u.g. krishnamurti": "Reflections", "ponderings": "Reflections",
}


def slugify(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:80].strip("-") or "post"


def parse(path):
    text = path.read_text(encoding="utf-8", errors="replace")
    m = FM_RE.match(text)
    if not m:
        return {}, text
    try:
        fm = yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError:
        return {}, text
    return (fm if isinstance(fm, dict) else {}), text[m.end():]


def note_date(fm, path):
    d = fm.get("date")
    if isinstance(d, dt.datetime):
        return d
    if isinstance(d, dt.date):
        return dt.datetime(d.year, d.month, d.day, 12)
    if isinstance(d, str):
        for f in ("%Y-%m-%d %H:%M", "%Y-%m-%d"):
            try:
                return dt.datetime.strptime(d.strip(), f)
            except ValueError:
                pass
    st = path.stat()
    return dt.datetime.fromtimestamp(getattr(st, "st_birthtime", st.st_mtime))


def split_code(text):
    """Yield (is_code, chunk) so transforms skip fenced code."""
    out, buf, fence, code = [], [], None, False
    for line in text.splitlines(keepends=True):
        m = re.match(r"\s*(`{3,}|~{3,})", line)
        if fence is None and m:
            if buf: out.append((False, "".join(buf)))
            buf, fence = [line], m.group(1)[0] * 3
        elif fence and line.lstrip().startswith(fence):
            buf.append(line); out.append((True, "".join(buf))); buf, fence = [], None
        else:
            buf.append(line)
    if buf: out.append((bool(fence), "".join(buf)))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--vault", default=os.environ.get("OBSIDIAN_VAULT", DEFAULT_VAULT))
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    vault = Path(a.vault)
    if not vault.is_dir():
        sys.exit(f"Vault not found: {vault}")

    files = {}  # basename -> path, for attachments & notes (Obsidian resolves by name)
    notes = []
    for p in vault.rglob("*"):
        if ".obsidian" in p.parts or not p.is_file() or p.name.startswith("."):
            continue
        files.setdefault(p.name.lower(), p)
        if p.suffix == ".md":
            notes.append(p)

    # pass 1: choose published notes and their post filenames
    pubs, used = {}, set()
    for p in sorted(notes):
        fm, body = parse(p)
        if fm.get("publish") is not True:
            continue
        date = note_date(fm, p)
        slug = slugify(str(fm.get("slug") or p.stem))
        name = f"{date:%Y-%m-%d}-{slug}"
        while name in used:
            name += "-2"
        used.add(name)
        pubs[p.stem.lower()] = name
        pubs[p] = (name, fm, body, date)

    def convert(chunk, stem_map, copied):
        # protect inline code
        codes = []
        def keep(m): codes.append(m.group(0)); return f"\x00{len(codes)-1}\x00"
        chunk = re.sub(r"`[^`\n]*`", keep, chunk)
        chunk = re.sub(r"%%.*?%%", "", chunk, flags=re.S)          # obsidian comments
        # leading zero-width-space/tab/nbsp paragraph indents are collapsed by HTML; CSS indents instead
        chunk = re.sub(r"^[\u200b\u00a0\t ]*\u200b[\u200b\u00a0\t ]*", "", chunk, flags=re.M)
        chunk = re.sub(r"==(.+?)==", r"<mark>\1</mark>", chunk)     # highlights
        # inline math $x$ -> $$x$$ (kramdown inline); leave $$ blocks alone
        chunk = re.sub(r"(?<![\$\\])\$(?!\$)([^\$\n]+?)(?<![\s\\])\$(?!\$)", r"$$\1$$", chunk)

        def embed(m):
            target, _, size = m.group(1).partition("|")
            target = target.split("#")[0]
            f = files.get(Path(target).name.lower())
            if f and f.suffix.lower() in IMG_EXT:
                copied.add(f)
                alt = "" if size.isdigit() else size
                return f"![{alt}]({{{{ '/assets/obsidian/{slugify(f.stem)}{f.suffix.lower()}' | relative_url }}}})"
            return f"*(embedded: {Path(target).stem})*"
        chunk = re.sub(r"!\[\[([^\]]+)\]\]", embed, chunk)

        def link(m):
            target, _, alias = m.group(1).partition("|")
            page, _, _ = target.partition("#")
            label = alias or target.replace("#", " > ")
            key = Path(page).stem.lower() if page else ""
            if key in stem_map:
                return f"[{label}]({{% post_url {stem_map[key]} %}})"
            return label
        chunk = re.sub(r"\[\[([^\]]+)\]\]", link, chunk)
        # callouts: > [!TYPE] Title  -> styled div
        def callout(m):
            kind, title, rest = m.group(1), m.group(2).strip(), m.group(3)
            inner = re.sub(r"^> ?", "", rest, flags=re.M)
            return (f'<div class="callout callout-{kind.lower()}" markdown="1">\n'
                    f'<p class="callout-title">{title or kind.title()}</p>\n\n{inner}\n</div>\n')
        chunk = re.sub(r"^> \[!(\w+)\][+-]?[ \t]*(.*)\n((?:>.*\n?)*)", callout, chunk, flags=re.M)
        return re.sub(r"\x00(\d+)\x00", lambda m: codes[int(m.group(1))], chunk)

    results, copied = [], set()
    stem_map = {k: v for k, v in pubs.items() if isinstance(k, str)}
    for p, v in pubs.items():
        if isinstance(p, str):
            continue
        name, fm, body, date = v
        parts = []
        for is_code, chunk in split_code(body):
            if is_code:
                parts.append("{% raw %}\n" + chunk + "{% endraw %}\n")
                continue
            # escape liquid before we add our own tags
            chunk = chunk.replace("{{", "\x01").replace("{%", "\x02")
            chunk = convert(chunk, stem_map, copied)
            chunk = chunk.replace("\x01", "{{ '{{' }}").replace("\x02", "{{ '{%' }}")
            parts.append(chunk)
        tags = fm.get("tags") or []
        tags = [tags] if isinstance(tags, str) else [str(t) for t in tags]
        head = {"layout": "post", "title": str(fm.get("title") or p.stem),
                "date": date.strftime("%Y-%m-%d %H:%M:%S"),
                "obsidian_sync": True, "obsidian_source": str(p.relative_to(vault))}
        head["section"] = str(fm.get("section") or SECTIONS.get(p.stem.lower()) or p.parent.name)
        if tags: head["tags"] = tags
        out = "---\n" + yaml.safe_dump(head, allow_unicode=True, sort_keys=False) + "---\n\n" + "".join(parts)
        results.append((name, out))

    keep = {n + ".md" for n, _ in results}
    stale = [f for f in POSTS.glob("*.md") if f.name not in keep
             and "obsidian_sync: true" in f.read_text(encoding="utf-8")[:600]]
    print(f"{len(results)} published note(s); {len(copied)} image(s); {len(stale)} stale post(s) to remove")
    for n, _ in results: print("  +", n)
    for f in stale: print("  -", f.name)
    if a.dry_run:
        return
    POSTS.mkdir(exist_ok=True)
    for n, out in results:
        (POSTS / f"{n}.md").write_text(out, encoding="utf-8")
    for f in stale: f.unlink()
    if copied: IMG.mkdir(parents=True, exist_ok=True)
    for f in copied:
        shutil.copy2(f, IMG / f"{slugify(f.stem)}{f.suffix.lower()}")


if __name__ == "__main__":
    main()
