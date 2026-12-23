# Changelog — Geaex.github.io (Calvin's fork)

This file is the maintained, professional record of the significant work in
this repository: what was done, what changed, what was fixed, and why.
Pushed commit messages cannot be edited after the fact, so this changelog
carries the descriptions for the history below, per the project description
standard adopted Dec 23, 2026 (`round4/DESCRIPTION-STANDARD.md` in the
project record). It is updated in the same commit as any future significant
work.

This repository is Calvin Johns' fork of Austin Johns' Geaex.github.io. It
holds the consolidated GEAEXSMP website (site tree under `public/`): the
home hub, `/donate/`, `/shop/`, `/server/`, and the `/app/` discontinuation
notice. Austin's original repository is canonical and is never edited from
here. Nothing in this fork is production until Austin authorizes it.

## 2026-12-23

- **CHANGELOG.md added at the repository root** (outside `public/`, so the
  deployed site tree is byte-for-byte untouched, the same placement as the
  root LICENSE). Done under Calvin's Dec 23 description standard so the
  repo's history is readable without digging through commit logs.

## 2026-12-22

- **Decision 14 fixed the form-input border contrast failure (F-09 /
  NFA-69).** The two form-control rules in `public/assets/design.css` used
  the neutral border token (#26333d, measured 1.36–1.54:1 contrast — a
  WCAG 2.2 SC 1.4.11 failure). Austin chose the accent; the rules now use
  `var(--color-accent)` (#35ff72, 13.14–14.91:1). Validator 33 PASS /
  0 FAIL; served-byte verified on the Pages preview. Commit `eebc084f`.
- **Decision 28 closed the third-party attribution gap.**
  `public/THIRD-PARTY-NOTICES.txt` added with the full MIT text for
  qrcode-generator 1.4.4 (Kazuhiko Arase) and the Inter typeface's SIL
  OFL 1.1 attribution with full license text. Commit `4889dadb`.
- **Licensing recorded (B10).** Root LICENSE added: all-rights-reserved
  notice for Austin Johns (GEAEXSMP), Calvin's choice for the content
  sites. Commit `4e7e93ef`.

## 2026-12-21

- **Web-design fix pass F-01..F-06** (from the Dec 21 design audit):
  skip link and `<main id="main">` target on all six pages, section and
  donation titles converted to real `<h2>` headings, explore grids wrapped
  in a labelled `<nav>`, `theme-color #06090d` on all pages, a duplicated
  CSS block removed, and an inline style moved to a class. Payment scripts
  and `status.json` verified byte-identical before and after — the fixes
  changed presentation only. Commit `0533498a`.
- **`/server/` page added, and the validator grew to match.** The page
  documents the GEAEXSMP network (join address, cross-play, nodes).
  Validator v4.9 added the `/server/` route to the mandatory-route list
  (RTE-01) so the route cannot silently disappear. Commits `104540ec`,
  `5c5dad9d`.
- **Payment corrections round 2 (F-P01, F-P02, F-P03).** Fixed the Cash
  App amount handling: exact decimal-string-to-integer-cent parsing with
  interim $0.01–$1,000.00 bounds (sub-cent amounts are rejected, never
  rounded), stale QR codes cleared when the amount changes, the QR quiet
  zone corrected from 2 to 4 modules, and copy corrected so it no longer
  claims Cash App pre-fills anything — the link *may* prefill. Commit
  `c6dc8d22`; README status corrected the same day (F-P04a, `872a0d2d`).
- **Payment build round 1.** Cash App deep links (`cash.app/$iiGeaex/<amount>`,
  built at runtime from one base literal) and matching QR codes (vendored
  qrcode-generator 1.4.4, MIT) in both the shop checkout and donate flows,
  plus copy buttons and a custom donation amount. Commit `9070cb31`.
- **Pull request #1 merged** — the Copilot cloud agent's proof task added
  `CONTRIBUTING.md` (see the PR for its full description). Commit
  `8a25c71a`. A Codespaces devcontainer was added the same day (`5b367633`),
  and Dependabot for GitHub Actions followed on Dec 21 (`236ac820`, B1).

## 2026-12-20

- **Round 4 — owner decisions applied and the validator hardened.**
  Austin's decisions made the manual Cash App flow live on the preview
  ($iiGeaex), removed every BNC reference, marked LinkShare discontinued,
  and approved the community links. Validator v4.1 gained a parsed-URL
  payment check, visible-content checks and route/network checks; the
  accessibility defect fixes (real `<label for>` associations,
  `role="alert"` error regions, heading order) landed the same day, and
  the FIX-PACK deployment added the seller/Mojang notice block, the
  approved join steps and the footer variant.
- **Decisions batches 2 and 3 applied.** Batch 2: the unique order code
  joined the payment note format (D9), the shop's Discord field was
  removed in favour of ticket-based recognition (D7), purchase-history
  approach A adopted (D14). Batch 3: the three console friend-bot
  gamertags published in the join steps, the support email added, and an
  owner correction capped each rank at one per order and allowed combined
  payments.
- **Rounds 1–3 built the unified site.** Round 1 created the `public/`
  publication directory, the real README, a single SHA-pinned Pages
  workflow and `status.json`, with preview safeguards (payments disabled
  until the owner decided). Round 2 consolidated the three upstream repos
  into one site with a shared design system (`public/assets/design.css`,
  Inter, Austin's black #06090d + #35ff72 identity) and real artwork
  (Austin's logo and Discord key art). Round 3 delivered the fully working
  preview: shop cart and simulated checkout, simulated donation flow, and
  the validator v3 simulation checks.

## Before the fork (inherited history)

The August 2026 commits at the base of this fork are Austin's original
site work, inherited unchanged when the fork was created on Dec 20, 2026.
They are recorded here for completeness; they are not Calvin-side work.
