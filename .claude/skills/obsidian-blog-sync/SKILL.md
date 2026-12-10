---
name: obsidian-blog-sync
description: Use when publishing, syncing, or troubleshooting the Jekyll blog in this repo, when the user says "sync my notes/Obsidian", mentions their Obsidian vault, "publish: true", new blog posts from notes, theme or styling changes, GitHub Pages 404s, or the thakkarhet1/blog repo.
---

# Obsidian -> Jekyll blog sync

## Syncing new notes (the routine)
1. In Obsidian, the note needs `publish: true` in its frontmatter (optional: `title`, `date`, `tags`, `slug`). Remove the line or set `false` to unpublish; the stale post is deleted on the next sync. Edits to already-published notes are picked up on every sync.
2. From the repo root ([sync_obsidian.py](../../../scripts/sync_obsidian.py) does the work):
   ```
   python3 -I scripts/sync_obsidian.py --dry-run   # preview: lists + / - posts
   python3 -I scripts/sync_obsidian.py             # writes _posts/ and assets/obsidian/
   bundle exec jekyll build && rm -rf _site        # verify no errors
   git add -A && git commit -m "sync notes" && git push
   ```
3. Pages rebuilds in ~1-2 min; then hard-refresh (Cmd+Shift+R) https://thakkarhet1.github.io/blog/ (needs the `/blog/`).

When the user asks Claude to sync: run steps 2 (through the build), report what was added/removed, and ask before committing/pushing: posts go public. The user usually commits and pushes themselves. Nothing syncs automatically, by design.

Only posts containing `obsidian_sync: true` are ever overwritten or deleted, so hand-written posts (e.g. the Welcome post) are safe. The vault is only read, except by [tag_publish.py](../../../scripts/tag_publish.py) (`<vault>` arg), which bulk-adds `publish: true` (skips `.obsidian`, `04-Templates`); confirm before running it.

## Setup facts
- Vault: `/Users/hetthakkar/Desktop/Research/Obsidian` (override via `--vault` / `OBSIDIAN_VAULT`).
- Repo: `git@github.com:thakkarhet1/blog.git`, **SHA-256 objects** (a SHA-1 clone/init fails with "mismatched algorithms"; use `git init --object-format=sha256`). Local git email: `het.roadmap.4.7.24@gmail.com` (repo-local).
- `gh` is logged in as other accounts, not `thakkarhet1`: it can read this public repo but not change settings. Pages/settings changes must be done by the user in the GitHub UI.
- Pages source must be `main` + `/ (root)`; a wrong source (e.g. `/docs`) gives a 404. GitHub's legacy build ignores our Gemfile and uses its own Jekyll 3.10, so use only plugins it supports (jekyll-feed, jekyll-seo-tag, jekyll-remote-theme, etc.).
- Local preview: `bundle exec jekyll serve` -> http://localhost:4000/blog/.

## Theme
Custom port of hexo-theme-cactus (MIT); no gem theme. Layouts in `_layouts/` (default, home, post, page, archive), all CSS in `assets/css/style.css`, cactus icon in `_includes/cactus.html`, MathJax in `_includes/custom-head.html`. Posts must use `layout: post` (the sync script sets it).
- Four schemes via CSS variables on `html[data-theme]`: dark, light, white, classic (classic = yellowish parchment with brown text). A round swatch in the nav cycles them, saved in localStorage; default follows the OS light/dark preference.
- Menlo monospace font (`--font`). Code highlighting is Rouge, generated per scheme.
- The stylesheet link has a `?v=` build-time cache-buster. Without it, browsers showed new HTML with an old cached CSS (giant unstyled SVG, plain button). If styling looks broken after a push, suspect cache first and hard-refresh.
- The user rejected a cacti side-margin pattern; don't re-add it.
- When testing UI changes, screenshot with headless Chrome (`--headless=new --screenshot`) and actually click interactive bits; don't assume.

## Gaps
Not converted: note embeds `![[note]]`, Excalidraw/canvas, PDFs, dataview blocks. A missing image file in the vault renders as `(embedded: name)`. Post dates default to file creation time (set `date:` to override).
