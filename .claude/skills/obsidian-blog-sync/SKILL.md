---
name: obsidian-blog-sync
description: Use when publishing, syncing, or troubleshooting the Jekyll blog in this repo, or when the user mentions their Obsidian vault, "publish: true", new blog posts from notes, GitHub Pages 404s, or the thakkarhet1/blog repo.
---

# Obsidian -> Jekyll blog sync

## Gotchas (not obvious from the code)
- The GitHub repo uses **SHA-256 objects**. A SHA-1 clone/init fails with "mismatched algorithms"; use `git init --object-format=sha256`.
- Remote is `git@github.com:thakkarhet1/blog.git`; local git email is `het.roadmap.4.7.24@gmail.com` (repo-local config).
- `gh` is logged in as other accounts, not `thakkarhet1`: it can read the repo but not change its settings. Pages/settings changes must be done by the user in the GitHub UI.
- Site: https://thakkarhet1.github.io/blog/ (needs the `/blog/`). Pages source must be `main` + `/ (root)`; a wrong source (e.g. `/docs`) gives a 404. GitHub's legacy build ignores our Gemfile and uses its own Jekyll 3.10, so stick to plugins it supports (minima, jekyll-feed, jekyll-seo-tag).
- Vault: `/Users/hetthakkar/Desktop/Research/Obsidian` (override via `--vault` / `OBSIDIAN_VAULT`).

- Theme: custom Jekyll port of hexo-theme-cactus (MIT), no gem theme. Layouts in `_layouts/`, all CSS in `assets/css/style.css` (CSS variables; four schemes dark/light/white/classic via `html[data-theme]`, chosen by a header toggle saved in localStorage, defaulting to the OS light/dark preference; Menlo monospace font; cactus icon in `_includes/cactus.html`; cacti side pattern via `html::before/::after`). Posts must use `layout: post` (the sync script sets it).

## Publishing rule
A note is published only if its frontmatter has `publish: true` (optional: `title`, `date`, `tags`, `slug`). Unpublishing = remove/false the flag, then re-sync; the stale post is deleted. Only posts containing `obsidian_sync: true` are ever overwritten or deleted, so hand-written posts are safe.

## Workflow
Run from the repo root; the converter is [sync_obsidian.py](../../../scripts/sync_obsidian.py).
```
python3 -I scripts/sync_obsidian.py --dry-run   # preview
python3 -I scripts/sync_obsidian.py             # writes _posts/ and assets/obsidian/
bundle exec jekyll build && rm -rf _site        # verify
```
Commit/push only when the user asks: posts go public. Pages rebuilds ~1-2 min after push. Preview: `bundle exec jekyll serve` -> http://localhost:4000/blog/.

[tag_publish.py](../../../scripts/tag_publish.py) (`<vault>` arg) bulk-adds `publish: true` (skips `.obsidian`, `04-Templates`); it edits the vault, so confirm first.

## Gaps
Sync is manual by design. Not converted: note embeds `![[note]]`, Excalidraw/canvas, PDFs, dataview blocks. Converter details live in [sync_obsidian.py](../../../scripts/sync_obsidian.py).
