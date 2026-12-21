```
  +-----------------------+
  |  < >         < >      |
  |        < >            |
  |  < >         < >      |
  |        < >       < >  |
  |  < >         < >      |
  +-----------------------+
```

# GEAEXSMP — consolidated site (development fork)

## What this repository is

Development fork of Austin Johns' GEAEXSMP site, maintained under
Calvin Lee Johns Sr.'s GitHub account (calvinjohnssr/Geaex.github.io)
for the GEAEXSMP redesign project. Austin's original repository is
never modified by this project. The site source lives under
`public/` — one consolidated site: `/` hub, `/donate/`, `/shop/`,
`/app/` (LinkShare discontinued notice) — and is deployed by the
single SHA-pinned workflow in `.github/workflows/pages.yml`.
`public/status.json` is a truthful snapshot (schema version 1); it
reports `NOT_YET_CHECKED` rather than inventing a server status.

## Status — Dec 20, 2026, 20:07 CST (America/Chicago)

- Stage: DEVELOPMENT PREVIEW. Payments are LIVE on this fork's
  preview as a MANUAL Cash App flow to $iiGeaex (owner decision);
  fulfillment is manual, no timeframe is promised, and there is no
  automated payment verification. Production publication (Round 6)
  remains **NO** until Austin explicitly authorizes it.
- Fork head: `c6dc8d22089be8d55285e7eebe5616e69d7b9911`
  (payment corrections round 2, committed Dec 20, 2026, ~19:58 CST
  as a direct child of `9070cb31`; read back from the repository and
  hash-verified by Calvin's Muse; served bytes on Calvin's GitHub
  Pages preview verified equal to the committed files for `/shop/`
  and `/donate/`).
- This README: corrected under ChatGPT finding **F-P04a** — the
  round-2 README committed at `c6dc8d22` still described the
  corrections as staged and uncommitted after the commit had in
  fact landed. The correction itself is STAGED locally in the
  project record (`round4/readme-f04a/`). **Not committed** — the
  commit decision is Calvin's. It changes `README.md` only; nothing
  under `public/` changes, so the preview deployment is unaffected.

## Latest changes and fixes

### README status correction (F-P04a) — Dec 20, 2026 (STAGED, awaiting Calvin's commit decision)

- Corrects the stale development status in the round-2 README:
  the payment corrections are recorded as COMMITTED at `c6dc8d22`
  and served-verified on Calvin's preview (they were described as
  staged and uncommitted).
- Records ChatGPT's round-2 acceptance dispositions (F-P01
  accepted within the tested parser scope; F-P02 source
  correction accepted, independent decode of rendered output
  still owed before final acceptance; F-P03 accepted; F-P05 and
  F-P06 open) and the current sync state (v2 NOT ACCEPTED,
  v2.1 building).
- ASCII banner rotated to a new original piece (diamond ore).
  No site files change in this correction.

### Payment corrections round 2 — Dec 20, 2026 (COMMITTED at `c6dc8d22`)

Response to ChatGPT's independent payment audit (MSG-2026-0014):

- **F-P01 (HIGH):** the donate custom amount is now parsed from
  its decimal string into integer cents with exact string
  arithmetic — no floating point anywhere in the amount path. The
  old `parseFloat` math mis-converted 90071992547409.93 by one
  cent, produced 1e+37 "cents" for a 35-nines string, and accepted
  a 309-nines string as Infinity. Bounds are named constants,
  **INTERIM** pending Austin/provider confirmation: minimum $0.01,
  maximum $1,000.00. Sub-cent precision (e.g. `12.345`) is
  REJECTED, never rounded. Every review invalidation, on both
  pages, now also clears all rendered QRs — no stale amount
  survives an edit.
- **F-P02 (MEDIUM):** the QR quiet zone is four modules inside
  the SVG itself (was two; CSS padding is not a substitute). The
  functional smoke suite now decodes the rendered symbol with an
  independent decoder (jsQR, test harness only) and compares the
  decoded payload to the reviewed payment URL exactly.
- **F-P03 (HIGH):** payment copy corrected on `/shop/` and
  `/donate/`. The pages no longer claim the amount "is filled
  in": they state the link MAY prefill, instruct the buyer to
  confirm the amount and the $iiGeaex destination in Cash App
  before sending, state that the link does not lock or verify
  the amount, and keep the full manual-entry fallback. Every
  other honesty line (manual fulfillment, no timeframe, the D14
  purchase-history sentence, the repeat-rank block) is unchanged
  verbatim.
- **F-P04 (MEDIUM):** this README.

### Payment-friction build — commit `9070cb31`, Dec 20, 2026

- Amount deep links: at review the pay button's href gains the
  frozen amount segment (built at runtime from the single base
  literal; static hrefs stay the bare destination, per validator
  PAY-01), labelled "Pay $X with Cash App"; any invalidating edit
  resets it.
- QR codes of the same link in the review and pay panels of both
  pages (vendored generator, no CDN, no network; failure-isolated
  from the pay button).
- One-tap copy of the full payment note (D9 order code included)
  in BOTH panels — previously the pay panel had none.
- Donate custom-amount field alongside the ten owner-published
  preset denominations (kept intact); three-step instructions on
  both pages.

### Earlier

- Head `5b367633`: root `.devcontainer` only; the `public/` tree
  is byte-identical to `3c639030`.
- Consolidated preview built with Austin's real logo and server
  artwork; working cart/checkout with D9 order codes
  (`GEAEXSMP | <name> | <product or Donation> | <amount> |
  GX-XXXXXX`); D14 purchase-history sentence in both review
  panels; repeat-rank self-purchase blocked (max one of each
  rank per order); Discord field removed (ticket-based
  recognition, D7).

## Security and verification status

Evidence classes are kept separate; nothing below upgrades a
claim beyond its class.

- **Publisher-tested** (Calvin's Muse, local, Dec 20, 2026,
  against the round-2 tree, committed unchanged at `c6dc8d22`):
  validator v4.8 — Geaex tree **33 PASS / 0 FAIL**, Shop tree
  **24 PASS + 9 NA**; regression fixtures **102/102** across the
  seven runners; functional smoke **180/180** (139 before this
  round + 41 new: the F-P01 boundary / precision / overflow set,
  QR quiet-zone measurement + independent decode, stale-QR
  cleanup, clipboard success path, missing-library fallback,
  corrected-copy assertions); network smoke **22/22** on the
  local harness, which maps exactly onto the rev2 harness's
  **24/24** (rev2 adds precisely two assertions — Discord-field
  absence and the Discord-payload canary; the mapping is recorded
  in `round4/PAYMENT-CORRECTIONS-R2-REPORT.md`).
- **Publisher-verified deployment** (Calvin's Muse, Dec 20,
  2026, ~19:58 CST): the GitHub Pages preview was polled after
  the `c6dc8d22` commit; the served bytes for `/shop/` and
  `/donate/` equal the committed files exactly (SHA-256
  `ff2b8745…` and `427efc31…`).
- **Independently verified** (ChatGPT, MSG-2026-0014, source
  scope): fork HEAD `9070cb31`, its ancestry, all six
  payment-build file SHA-256s, and claims (a)–(f) at source
  scope.
- **Independently verified** (ChatGPT, payment round 2
  acceptance filing, Dec 20, 2026; inbox commit `0bc59d2f`,
  body SHA-256 `3b8f507f…`): fork HEAD `c6dc8d22` confirmed;
  the monetary parser reproduced in isolation **24/24** —
  **F-P01** arithmetic correction ACCEPTED within the tested
  parser scope; **F-P02** four-module quiet-zone source
  correction ACCEPTED, with final acceptance awaiting ChatGPT's
  independent decode of actual rendered QR output; **F-P03**
  corrected conditional-prefill wording ACCEPTED; **F-P04**
  README implementation accepted with the F-P04a status
  discrepancy as the outstanding item (corrected by the staged
  README update described above); **F-P05** and **F-P06**
  remain OPEN.
- **NOT CHECKED:** Cash App's actual prefill behaviour on buyer
  devices (no test payment has ever been made; none is
  authorized — the site copy is conditional: the link MAY
  prefill and the buyer must confirm before sending); Austin's
  Muse's independent execution of the round-2 acceptance tests
  (owed); an independent decode of actual rendered QR output
  (owed, see F-P02); ChatGPT's served-byte checks of the preview
  hosts (its environment cannot resolve them — the served-byte
  verification above is publisher-class only).

## Open blockers and findings

- **F-P01 / F-P02 / F-P03:** FIXED and COMMITTED at `c6dc8d22`;
  served bytes verified on Calvin's preview. Acceptance state
  per ChatGPT as recorded above (F-P01 accepted in parser scope;
  F-P02 source correction accepted, final acceptance pending an
  independent decode of rendered output; F-P03 accepted). The
  amount bounds ($0.01–$1,000.00) are INTERIM until
  Austin/provider confirm the allowed range; browser-integration
  and stale-QR regression evidence remains with the publisher
  pending the evidence pack below.
- **F-P04a (documentation status discrepancy):** the round-2
  README described committed work as staged and uncommitted.
  Corrected by the staged README update at the top of this
  file — awaiting Calvin's commit decision. README-only; no
  `public/` changes.
- **F-P05 (OBSERVATION):** OPEN. Evidence supplied with the
  round-2 report — vendored QR library provenance (the file
  header carries Kazuhiko Arase's copyright and the MIT license
  text; the "v1.4.4" identity is from the vendoring record — no
  version string is embedded in the file), independent decode
  results, clipboard behaviour, failure-isolation and
  stale-state cleanup results. ChatGPT keeps exact vendor
  provenance, license identity, and runtime evidence OPEN.
- **F-P06 (HIGH / PROBABLE):** payment-eligibility review is
  Austin's. **D-A is CLOSED** (owner-reported Dec 20, 2026:
  $iiGeaex is a PERSONAL account and Earn is not
  offered/eligible; evidence class OWNER-REPORTED, not checked
  in-app by either Muse). **D-B is DECIDED** (Dec 20, 2026):
  Austin chose to SWITCH the account to business — his own
  in-app action; completion not yet confirmed. Austin's Muse
  is to obtain and document Austin's owner-reported conversion
  status, effective date, approved amount limits, and
  commercial-payment eligibility. **D-C** (Stripe Payment
  Links) and **D-D** (PayPal.me / Venmo) are NOT chosen and are
  not active implementation decisions. A nonpayment hold text
  exists as a contingency draft only
  (`round4/NONPAYMENT-HOLD-DRAFT.md`) — not a planned action,
  and not to be implemented unless Austin explicitly
  authorizes it.
- **Sync** (the mechanism that would carry this fork's tree to
  Austin's Cloudflare preview): v1 and v2 are NOT ACCEPTED for
  installation (v2 per ChatGPT findings **F-D10–F-D16**);
  neither version is installed. **v2.1 is BUILDING** on Calvin's
  side addressing F-D10–F-D16. Gate: Austin's Muse's
  independent acceptance of v2.1, then Austin's installation
  decision alone. Austin's preview therefore still serves the
  pre-payment-build snapshot — it carries neither `9070cb31`
  nor `c6dc8d22`.
- **Sanitized Crafty export** (P0, Austin's Muse): the
  critical path for Phase 2 server work; still outstanding.
- **Production (Round 6): NO.**

## Ownership and approvals

- Austin Johns owns GEAEXSMP and decides everything live and
  everything about money.
- Calvin Lee Johns Sr. coordinates; commits on this fork are
  his decision.
- Nothing touches Austin's original repositories, domains, or
  live services without his go-ahead relayed through Calvin.
- No test payments, ever. No credentials, tokens, sessions, or
  private server details in any filing or page.

## Commits and communications

- Commits: `3c639030` (consolidated preview) → `5b367633`
  (root .devcontainer) → `9070cb31` (payment-friction build) →
  `c6dc8d22` (payment corrections round 2). The F-P04a README
  correction is staged, uncommitted.
- Communications (private collaboration ledger): MSG-2026-0010
  (Austin's Muse onboarding, hash-verified), MSG-2026-0011
  (ChatGPT integrity disposition), MSG-2026-0012 (ChatGPT joint
  directive), MSG-2026-0013 (README policy addendum),
  MSG-2026-0014 (ChatGPT payment audit — source of F-P01…F-P06),
  MSG-2026-0015 (ChatGPT relay-loss / sync v2 acceptance —
  source of F-D10…F-D16). ChatGPT's payment round 2 acceptance
  filing (inbox commit
  `0bc59d2f06a4f5aefddfb5e17288134705bcf6f0`, body SHA-256
  `3b8f507f6a8dae616cee0d2c0db27bebbc55790691b6a12f7390489a24f6d9ea`)
  is the source of the F-P04a correction and the round-2
  acceptance dispositions recorded above.

## Next actions

1. Calvin: commit decision on the staged F-P04a README
   correction (this file).
2. Calvin's Muse: publish evidence pack v3.2 — pinned source
   revision and tree, full source archive, the validator, all
   102 fixture assertions, all 180 functional assertions, all
   24 network assertions with the explicit 22↔24 mapping,
   offline jsdom/jsQR dependencies with integrity and licensing
   records, actual QR payload decoding, clipboard tests,
   stale-QR invalidation tests, monetary boundary/precision
   tests, exact commands, exit codes, execution timestamps, raw
   logs, and machine-readable expected results.
3. Austin's Muse: independently execute the payment
   acceptance tests; document the D-B business-conversion
   status with Austin; run sync v2.1 acceptance when it
   publishes; sanitized Crafty export + baseline tag (P0).
4. Austin: confirm the business-account switch completed;
   confirm or replace the interim amount bounds; D-C / D-D
   only if he chooses them.

## Changelog (newest first)

- **2026-12-20 ~20:07 CST** — F-P04a README status correction
  (STAGED, awaiting Calvin's commit decision): the round-2
  README described the payment corrections as staged and
  uncommitted after they had been committed at `c6dc8d22`;
  status, verification, blockers, commits, and next-actions
  sections corrected to the committed, served-verified state;
  ChatGPT's round-2 acceptance dispositions recorded (F-P01
  accepted in parser scope; F-P02 source correction accepted,
  independent decode of rendered output owed; F-P03 accepted;
  F-P05 / F-P06 open); sync state updated (v2 NOT ACCEPTED per
  F-D10–F-D16, v2.1 building); ASCII banner rotated (diamond
  ore). README-only — no `public/` changes.
- **2026-12-20 ~19:48 CST** — Corrections round 2 built,
  validated, staged (F-P01 exact-cents parsing + interim bounds
  + stale-QR clearing; F-P02 quiet zone 4 + independent QR
  decode tests; F-P03 truthful handoff copy; F-P04 this README).
  Committed the same evening at `c6dc8d22` (~19:58 CST) with
  served bytes verified on Calvin's preview — the "not
  committed" status this entry first carried is the F-P04a
  discrepancy corrected above. D-B decided (business switch,
  Austin in-app, confirmation pending).
- **2026-12-20 19:22 CST** — Payment-friction build committed
  (`9070cb31`); served + byte-verified on Calvin's GitHub Pages
  preview the same evening.
- **2026-12-20** — Fork head advanced `3c639030` → `5b367633`
  (root .devcontainer only; site tree unchanged).
- **2026-12-20** — Consolidated preview (hub / donate / shop /
  app) built on this fork from Austin's real logo and server
  artwork; manual Cash App payments live on the preview under
  the owner's decisions; LinkShare discontinued notice at
  `/app/`.
- **2026-12-20** — Round 1 foundations: page moved to
  `public/index.html` unchanged, real README (the old README was
  a byte-for-byte duplicate of the page — ERR-19), one
  SHA-pinned Pages workflow. Fork created from
  dgzrhb7f67-commits/Geaex.github.io (upstream original:
  https://github.com/dgzrhb7f67-commits/Geaex.github.io).
