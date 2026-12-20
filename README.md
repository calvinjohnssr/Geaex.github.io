# GEAEXSMP — Donations site (development fork)

Development fork of Austin Johns' GEAEXSMP donations site, maintained under
Calvin Lee Johns Sr.'s GitHub account for the GEAEXSMP redesign project.
Austin's original repository is never modified by this project.

- Server: play.geaexsmp.net
- Site source: `public/index.html` (the only directory deployed to GitHub Pages)
- Deployment: the single workflow in `.github/workflows/pages.yml`
- Server status snapshot: `public/status.json` (schema version 1; until the
  scheduled checker is enabled it truthfully reports `unavailable` /
  `NOT_YET_CHECKED` — no status is ever invented)

## Round status

- Round 1 (foundations): page moved to `public/index.html` unchanged, real
  README (the old README was a byte-for-byte duplicate of the page — ERR-19),
  one SHA-pinned Pages workflow.
- Round 3 redesigns this page properly, gated on Austin's answers.

Upstream original: https://github.com/dgzrhb7f67-commits/Geaex.github.io
