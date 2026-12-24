#!/usr/bin/env python3
"""GEAEXSMP deterministic static validator — v4.9 (Round 4 + CG-R4 + CG-R41 + CG-R43 hardening + FIX-PACK deployment + decisions batches 2-3 + RTE-01 server-route amendment).

v4.9 amends one check, RTE-01 (route inventory), and
nothing else. The /server/ page joined the unified tree on
Dec 20, 2026 (commit 104540ec on calvinjohnssr/Geaex.github.io)
but RTE-01's hard-coded mandatory-route list — home, donate,
shop, app, status.json — was not updated with it, so a
future deletion of public/server/index.html would NOT have
failed validation: reproduced against the 104540ec tree
before this amendment, v4.8 reported 33 PASS with and
without the server route present. The unified-tree list
now also requires public/server/index.html. The
link-through list is unchanged, and no other check's
logic, scope or wording changes: on the current tree every
other check's result is identical to v4.8 (33 PASS). All
seven prior fixture runners' compliant unified baselines
were modernized to carry the server route (the same
recorded baseline-moves-with-policy treatment as the v4
banner wording, the v4.3 CSP meta and the v4.8 join-steps
section); every prior mutation and expected outcome is
unchanged.
Regression fixtures: fixtures/run_fixtures_r49.py
(CG-VT94..CG-VT95). v4.9 builds directly on v4.8
(validate.py SHA-256 77ada83e6180dd976aa0ee712857b21aa5e3c
0149f092d1083b9c9aeefceca2e).

v4.8 deploys Austin's decisions batch 3 (Dec 20, 2026;
AUSTIN-DECISIONS-3.md, relayed via Calvin — Austin confirmed
all five picks):
  JOIN-01 (new): Pick 3 — the friend-bot gamertags are
         APPROVED FOR PUBLICATION (owner decision). On the
         unified tree the homepage join-steps section (the
         JOIN-STEPS:BEGIN/END span) must name all three bots —
         GNCJoin, GNetworkConnect, JoinGSN — in VISIBLE text,
         and the superseded generic line ("bot names are
         pinned in") must be absent: the placeholder copy the
         fix-pack round shipped while publication was
         unconfirmed is now itself a failure. Non-unified
         tree -> NA (PAY-02 tree logic).
  CNT-01 (new): standing addition from the same relay —
         support@geaexsmp.net is an official contact. On the
         unified tree both flow pages must carry it in VISIBLE
         text (the FIX-PACK (a) purchase-contact block and the
         footer variant). A mailto: href is not an external
         navigation destination under PAY-01 (only ^https?://
         and protocol-relative URLs are governed), so the
         block's mailto link needs no allowlist entry; the
         address itself is what CNT-01 binds. Non-unified
         tree -> NA.
  HUB-01 amended (strengthening, not a re-scope): the port
         scans now cover EVERY JOIN-STEPS span in the homepage
         (previously only the first match). A second marked
         section must not become a blind spot; the real page
         has exactly one. This keeps the fixpack suite's
         appended-section cases (CG-VT70..77) testing what
         they tested before the fixture baselines gained the
         section in this round's recorded modernization.
Regression fixtures: fixtures/run_fixtures_r48.py
(CG-VT87..CG-VT93). All six prior fixture runners' compliant
baselines were modernized to carry the join-steps section
(with the three gamertags) on the unified homepage and the
support email in the shared flow panel (the same recorded
baseline-moves-with-policy treatment as the v4 banner
wording, the v4.3 CSP meta and the v4.7 visible-text lines);
every prior mutation and expected outcome is unchanged.
v4.8 builds directly on v4.7 (Geaex 4ac20e51 / Shop
0114c213).

v4.7 deploys Austin's decisions batch 2 (Dec 20, 2026;
AUSTIN-DECISIONS-2.md, relayed via Calvin): D9 order code
APPROVED (FIX-PACK (d) Variant A — amends decision 7), D7
ticket-based recognition APPROVED (FIX-PACK (c) Option 1), D14
purchase-history approach A APPROVED (FIX-PACK (b)), D5
reconciliation procedure APPROVED. Changes:
  DSC-01 rewritten for D7 Option 1: the shop page must collect
         NO Discord username — a discordName input FAILs, closing
         the silent-collection route by removing the field — and
         the ticket-recognition line ("Want a thank-you
         shout-out?") must appear in the shop page's visible
         text, because recognition now happens when the buyer
         opens a Discord ticket after paying. The v4.2
         recognition-label branch (field present + optional +
         labelled) is RETIRED: the owner has since chosen
         Option 1, under which the field itself is gone. The
         superseded Round 4 purpose-text ban is retained
         unchanged. Recorded honestly: DSC-01's expected end
         state changed because the owner's decision changed,
         not because the old check was wrong — under B2d the
         labelled field was the owner's instruction; under
         batch-2 Ask 3 the field's removal is.
  ORD-01 (new): both flow pages must carry the order-reference
         line ("Your order reference" / "quote it in any
         support ticket") in VISIBLE text, so the buyer is told
         at review (and again in the pay panel) to quote the
         D9 code. The code's generation, freezing and presence
         as the note's fifth segment are behaviour the static
         validator cannot see; the jsdom smoke test asserts
         them (the same static/behaviour split DSC-01 has
         always used).
  HIS-01 (new): both flow pages must carry the D14
         purchase-history sentence ("Your purchase history is
         kept in a private register" / "transaction ID or
         order reference") in VISIBLE text — the buyer-facing
         explanation of the approved private-register + ticket
         history route.
  ORD-01 and HIS-01 follow PAY-02's tree logic: on the
  unified tree both flow pages are REQUIRED (absence FAILs);
  on a non-unified tree the checks are NA, not PASS.
Regression fixtures: fixtures/run_fixtures_r47.py
(CG-VT80..CG-VT86). The five prior fixture runners' compliant
baselines were modernized to carry the three new visible-text
lines in their shared flow panel (the same recorded
baseline-moves-with-policy treatment as the v4 banner wording
and the v4.3 CSP meta); every prior mutation and expected
outcome is unchanged. v4.7 builds directly on v4.6
(Geaex 85c3bf0f / Shop 80b5b3d4).

v4.6 deploys Austin's approved D13 fix pack (FIX-PACK.md items
(a)/(e)/(f)/(g)/(i); approval via Austin's Muse, Dec 20, 2026),
recorded in round4/FIXPACK-DEPLOY-REPORT.md. Two checks are
re-scoped, neither weakened beyond its recorded scope:
  HUB-01 re-scoped for Calvin's scoped ports relaxation (Dec 20,
         2026; FIX-PACK (f)): the DEFAULT Java/Bedrock ports may
         appear ONLY inside the homepage join-steps section
         (delimited by the JOIN-STEPS:BEGIN/END markers in
         public/index.html) — the Java address form
         play.geaexsmp.net:25566 and the Bedrock port number
         25567. The Hub address and any raw IPv4:port remain
         banned everywhere including that section; the server
         address with ANY port outside the section (or with any
         port other than 25566 inside it) FAILs; any other port
         number inside the section FAILs.
  EXT-01 scoped by link type for FIX-PACK (i): a
         <link rel="canonical"> is metadata, not a loaded
         resource, so EXT-01 (which governs loaded resources)
         skips it; the canonical href remains an href attribute
         and is governed by PAY-01's external-navigation
         allowlist, which is where its destination is enforced.
         Every other <link> keeps the exact v4.5 behaviour.
Regression fixtures: fixtures/run_fixtures_fixpack.py
(CG-VT69..CG-VT79). Sequencing: v4.5 (CG-R43-02) deployed first
(Geaex 6e7bf606 / Shop b0e0c188); v4.6 builds directly on it.

v4.5 answers ChatGPT's full-execution-attempt filing
(MSG-2026-0008, finding CG-R43-02 HIGH), dispositioned in
round4/CG-R43-DISPOSITIONS.md. ChatGPT extracted the exact v4.3
_classify_destination helper (1,454 bytes, hash-verified before
execution) and ran 7 destination expressions through it: 4
matched, 3 were FALSE ACCEPTANCES — (i) a conditional expression
('status.json' ? 'external' : 'status.json': the old code read
the first literal and ignored the rest), (ii) a whitespace-
prefixed protocol-relative destination (' //example.invalid/':
the old code never normalized the value the way a browser does,
and WHATWG URL parsing strips the leading space and resolves it
off-origin), and (iii) a concatenated template literal
(`status.json` + suffix: the template branch never examined
trailing tokens). A demonstrated classifier deficiency, NOT a
live incident: the deployed code's only network call remains
the same-origin status.json read. Changes:
  NET-01 destination grammar completed: the destination must be
         EXACTLY ONE string-literal token — an escape-aware scan
         takes the literal, and ANY trailing token (conditional,
         concatenation, identifier, second literal) FAILS, in
         both the quoted and template branches. The literal's
         value is normalized with WHATWG URL semantics before
         classification (ASCII tab/LF/CR removed; leading and
         trailing C0 controls and spaces stripped), so a padded
         external destination classifies as external and FAILS.
  NET-01 allowlist (ChatGPT's suggestion, adopted): the only
         permitted destination is the one reviewed network
         request in the deployed code — the relative literal
         "status.json". Any other literal, even a benign
         same-origin relative reference or an absolute URL to
         the site's own origin, FAILS and requires re-review.
         The runtime leg's positive control IS that request, so
         the harness is unaffected. Regression fixtures:
         fixtures/run_fixtures_r45.py (CG-VT58..CG-VT68),
         including ChatGPT's seven exact cases (CG-VT58..64).

v4.4 answers ChatGPT's v4.3 archive verification filing
(MSG-2026-0007, finding CG-R43-01 HIGH), dispositioned in
round4/CG-R43-DISPOSITIONS.md. ChatGPT replicated the v4.3 CSP-01
directive comparison in isolation and demonstrated two false
acceptances (1 of its 3 cases matched): (1) a policy with a
DUPLICATE directive — a permissive first connect-src followed by
the required restrictive one — was accepted, because v4.3 stored
directives in a dict and the later occurrence silently overwrote
the earlier, while a browser applies the FIRST occurrence and
ignores the duplicate (W3C CSP parsing); (2) an otherwise exact
policy on a <meta> located in <body> was accepted, because v4.3
searched the whole document for the meta, while the HTML spec
only honours a CSP meta that is a child of <head>. A demonstrated
validation-mechanism deficiency, NOT a live security incident:
the deployed pages exhibit neither pattern (verified against the
strengthened check in the CG-R43 round — every deployed page's
single CSP meta is a direct child of <head>, precedes every
resource load, and carries the exact approved policy).
  CSP-01 rewritten: the meta is located with a real HTML parser
         (stdlib html.parser, a document-order scanner recording
         each element's parent) — not by document-wide search.
         The check now requires ALL of: exactly ONE CSP meta in
         the document; that meta a DIRECT CHILD of <head>; the
         meta positioned BEFORE the first resource-loading
         element (script, link, img, style, iframe, embed,
         object, media) in document order; a strict serialized-
         policy parse in which duplicate directive names FAIL,
         empty segments (stray separators, trailing semicolon)
         FAIL, a directive with no value FAILS, and duplicate
         value tokens inside one directive FAIL; and exact-set
         equality of BOTH the directive-name set and every
         directive's value set against the approved policy (an
         added directive now FAILS — v4.3 only checked the
         required ones). Regression fixtures: fixtures/
         run_fixtures_r43.py (CG-VT43..CG-VT57).

v4.3 answers ChatGPT's Round 4.1 independent evidence review
(MSG-2026-0005, findings CG-R41-01..03), dispositioned in
round4/CG-R41-DISPOSITIONS.md. ChatGPT's tests were isolated
component tests: three demonstrated detection gaps in the v4.1
mechanisms — component-level coverage limitations, NOT live
security incidents (no networking, payment or diversion was
demonstrated). Changes:
  PAY-01 extraction replaced (CG-R41-03): attribute URLs are no
         longer regex-extracted. A real HTML parser (stdlib
         html.parser) collects every attribute of every element,
         so quoted, unquoted, single-quoted and case-variant
         attributes parse correctly and a data-* attribute can
         never shadow the real href/src/action. PAY-02's payment
         anchor detection uses the same parser. All destination
         policy (exact parsed URL, allowlist, form-action ban,
         bare-token scan) is unchanged.
  NET-01 rewritten as call-site analysis (CG-R41-02): every
         fetch / XMLHttpRequest.open / sendBeacon / WebSocket /
         EventSource / dynamic-import call site in public/ has
         its destination argument classified — it must be a
         provably same-origin STRING LITERAL (relative reference
         with no scheme and no leading //). Variable destinations,
         template literals with interpolation, string
         concatenation and any non-literal expression FAIL,
         because a static check cannot prove where they point;
         ws:// and wss:// literals anywhere FAIL. Detection
         scope, stated honestly: this is static call-site
         analysis of the served sources, not a proof about all
         possible runtime behaviour; the executable leg is the
         browser-level network-interception smoke run
         (round4/smoke-network.js), which records every request
         the real pages make while driving the full flows with
         synthetic values and FAILs on any non-allowlisted
         external request or any request carrying the synthetic
         identifiers.
  CSP-01 (new; CG-R41-02 safeguard): every public/*.html page
         carries a Content-Security-Policy <meta> with the
         required directives (see the check list below). GitHub
         Pages cannot set response headers, so the meta form is
         the available mechanism; directives that the meta form
         ignores (frame-ancestors, report-uri, sandbox) are not
         used or claimed. To make script-src 'self' real, the
         three flow pages' inline scripts were extracted to
         public/assets/{home,shop,donate}.js and the 404 pages'
         inline styles moved into design.css (body.page-404).

v4.2 (Round 4 + CG-R4 hardening + owner correction).

v4.2 answers Austin's owner correction of Dec 20, 2026
(AUSTIN-CLAUDE-GITHUB-ROUND.md B2d): the Shop Discord field's
purpose is RECOGNITION — so the team can thank the buyer — NOT
fulfillment contact/support, and the field is OPTIONAL. This
supersedes the Round 4 served label ("Collected for one purpose
only: so the owner can contact you about fulfilling your order.
Support is handled through Discord tickets."), which CG-R4-04 had
verified as the field's stated purpose (CG-R4-DISPOSITIONS.md §7);
the owner has since corrected the purpose itself, so the label —
and this validator — follow the owner. Changes:
  DSC-01 (new): the superseded purpose text is banned in every
         public/ file; and where the shop page collects a Discord
         username (a discordName input), the field must not be
         marked required and the recognition label ("Discord
         username (optional — so we can thank you)") must appear
         in the shop page's visible text. Whether checkout
         actually completes with the field empty is a behaviour
         the static validator cannot see; the jsdom smoke test
         asserts it.
  Recorded honestly: PAY-02 never asserted the old purpose text —
  it checks the manual-fulfillment disclosures around the payment
  anchor, which are unchanged and still required. No PAY-02
  expectation moved. CG-R4-04's Discord item is resolved by the
  owner (recognition/thanks, optional), not by this code.

v4.1 answers ChatGPT's Round 4 independent source review

v4.1 answers ChatGPT's Round 4 independent source review
(MSG-2026-0004, findings CG-R4-01 / CG-R4-02), dispositioned in
round4/CG-R4-DISPOSITIONS.md:
  PAY-01 rewritten: payment destinations are PARSED URLs, not
         substrings — scheme must be https, host exactly cash.app,
         path exactly /$iiGeaex; lookalike hosts, non-HTTPS,
         percent-encoded and substring-embedded destinations FAIL;
         a <form> action may never point at the payment
         destination; and every absolute external URL in an
         href/src/action attribute must sit on the approved
         external-navigation allowlist (replacing the v4 five-service
         enumeration with a positive allowlist).
  PAY-02 rewritten: disclosures are checked in VISIBLE text (HTML
         comments and scripts stripped), the payment action must be
         a real, enabled <a> anchor whose parsed href is the
         approved destination, and the core disclosures must appear
         in the visible text adjacent to that anchor; on the
         unified tree both flow pages are REQUIRED (absence FAILs).
  PV-03: the DEVELOPMENT PREVIEW marker must be in VISIBLE text,
         not merely somewhere in raw source (e.g. a comment).
  SIM-02 extended: location.assign, location.href/window.location/
         document.location assignments and window.open join meta
         refresh and location.replace as banned mechanisms.
  LNK-02: required community links must now be actual <a> href
         attribute values on the home page, not substrings anywhere
         in the source (CG-R4-02).
  RTE-01 (new): per-fork route inventory — the unified tree must
         contain home, donate, shop, app and status.json routes;
         the link-through (signpost) tree must contain its home
         route. Scoped checks on absent routes now report NA
         (not PASS), per CG-R4-02.
  NET-01 (new): no unapproved network transmission — fetch /
         XMLHttpRequest / sendBeacon / WebSocket calls in public/
         may not target an absolute external URL at all (the only
         network call in the tree is the same-origin status.json
         read), so player identifiers cannot leave the page.

v4 (Round 4: owner decisions).

v4 applies Austin Johns' owner decisions of Dec 20, 2026
(AUSTIN-DECISIONS.md). Changed checks, each with its reason:
  PV-01 -> PAY-01: the blanket "no cash.app" ban is replaced by an
         exact-destination rule — the ONLY permitted payment
         destination is https://cash.app/$iiGeaex (decision 1:
         $iiGeaex approved for Donations and Shop). Any other
         cash.app handle or any other payment service FAILS.
  PV-03 changed semantics: pages must carry "DEVELOPMENT PREVIEW"
         and must NOT claim "PAYMENTS DISABLED" (decisions 1 + 8:
         payments are live-manual on this preview; the old wording
         would now be false).
  SIM-01 -> PAY-02: the simulation-disclosure check is replaced by
         the manual-fulfillment disclosure check (decisions 1, 7, 8:
         the flow is real now, so the pages must disclose that
         opening Cash App is not a payment, fulfillment is manual,
         and no timeframe is promised).
  New: TAX-01 (decision 8: no tax line), BNC-01 (decision 10: BNC
         removed from Donations), DON-01 (decision 9: approved
         donations purpose sentence), YT-01 (decision 11: no YouTube),
         HUB-01 (decision 11: no Hub address, no server port),
         LNK-01 (decision 5: LinkShare discontinued/removed),
         LNK-02 (decisions 6 + 11: approved community links on the
         home page of the unified site).
No other check was removed or weakened; the full history is in
round4/ROUND4-REPORT.md.

Usage: python3 validate.py <repo-tree-dir>
Prints one line per check: PASS|FAIL|WARN|NA <check-id> <detail>.
NA means the check is not applicable to this tree (CG-R4-02); NA is
never counted as a pass.
Exit code 0 if no FAIL, 1 if any FAIL. All failures are controlled:
missing, empty, unreadable or invalid files produce FAIL diagnostics
with stable check IDs — never a traceback (CG-V03).

Checks:
  WF-01  exactly one Pages deployment workflow in .github/workflows/
  WF-02  structural workflow policy (CG-V05): every actions/* reference
         pinned to a full 40-hex commit SHA; upload-pages-artifact step
         publishes path public/ (or ./public/); checkout sets
         persist-credentials: false; a validate.py step runs before the
         upload step; the validate step is not continue-on-error
  PUB-01 lowercase public/index.html present
  PUB-02 no root Index.html / index.html outside public/
  RDM-01 README.md exists and is not an HTML duplicate
  DOC-01 first line of public/index.html is exactly "<!DOCTYPE html>"
         (missing/empty file = controlled FAIL, CG-V03)
  STS-01 hardcoded status-claim heuristic (WARN only, supplemental)
  EXT-01 external resource policy (CG-V02): remote <script src> always
         rejected; remote <link> rejected except the Google Fonts
         stylesheet hosts; local relative script/style references must
         resolve to files inside the tree (v4.6: <link rel="canonical">
         is metadata, not a loaded resource, and is skipped here —
         PAY-01's allowlist governs its href)
  SEC-01 no secret patterns (private keys, ghp_/github_pat_ tokens, AWS)
  PRD-01 catalogue denylist (CG-V01): unapproved product names anywhere
         in public/ — "Fly Perk", "Extra Homes", "Server Coins",
         "1 billion currency", "Donation of 15", "Legendary", "Mythic",
         and "Kit" when priced
  PRC-01 product-to-price binding (CG-V01): an approved product name
         appearing near a price binds that price to the catalogue
         (integer cents): VIP 999, MVP 1500, Champion 3000,
         Crate Key 199, 5x Crate Keys 995. Whole-dollar prices count
         (no decimal bypass). Prices on the donations page
         (public/donate/** or the legacy root donations page) are
         donation denominations, a separate set, and are only checked
         against the denomination set {5,10,15,20,25,30,40,50,75,100}
         when they appear as whole-dollar amounts there; decimal
         prices outside a product binding and outside donate pages
         must belong to the approved price set
  PAY-01 sole payment destination (v4, replaces PV-01; decision 1;
         v4.1 parsed-URL form, CG-R4-01; v4.3 parser-extracted
         attributes, CG-R41-03): every cash.app reference in
         public/ must parse to exactly https://cash.app/$iiGeaex;
         lookalike hosts, non-HTTPS, encoded or substring-embedded
         destinations FAIL; <form> actions to a payment destination
         FAIL; every absolute external href/src/action URL must be
         on the approved external-navigation allowlist. Attribute
         values come from a real HTML parser, so unquoted,
         single-quoted and case-variant attributes are seen and
         data-* attributes never shadow the real attribute
  PV-02  no "lifesteal online" anywhere in public/ (case-insensitive,
         CG-V04)
  PV-03  preview marker (CG-V04, semantics updated in v4; v4.1
         visible-text form, CG-R4-01): every public/*.html page
         carries "DEVELOPMENT PREVIEW" in its VISIBLE text, and no
         public file claims "PAYMENTS DISABLED" (decisions 1 + 8)
  INV-01 publication inventory policy (CG-V05): public/ contains no
         archives (.zip/.tar/.gz/.tgz/.7z/.rar), no internal files
         (README*, LEDGER*, *.py, *.md), and no symlink escaping the
         tree
  PAY-02 manual-fulfillment disclosure (v4, replaces SIM-01;
         decisions 1, 7, 8; v4.1 DOM/visible form, CG-R4-01/02):
         on the unified tree both flow pages are required; each must
         carry a real enabled <a> anchor to the approved Cash App
         destination and disclose in VISIBLE text, adjacent to that
         anchor: "not a payment", "manual" fulfillment,
         "No timeframe is promised", and Discord support. On a
         non-unified tree the check is NA, not PASS
  SIM-02 no auto-redirect mechanisms (Round 3, Option C sharing
         rule; v4.1 extended, CG-R4-02): no <meta
         http-equiv="refresh">, no location.replace / location.assign
         / location.href or window/document.location assignment, and
         no window.open anywhere in public/ — navigation is only
         ever a user-activated link or button
  DSC-01 Discord recognition route (v4.2, owner correction
         AUSTIN-CLAUDE-GITHUB-ROUND.md B2d; rewritten v4.7,
         decisions batch 2 Ask 3 / D7): the superseded Round 4
         purpose text ("Collected for one purpose only" /
         "contact you about fulfilling your order") appears in no
         public/ file; and the shop page collects NO Discord
         username — a discordName input FAILs (FIX-PACK (c)
         Option 1: the field is removed, so nothing is silently
         collected) — while the ticket-recognition line "Want a
         thank-you shout-out?" appears in the shop page's visible
         text. On a tree with no shop page the check is NA, not
         PASS (the text ban still applies and is reported
         through this check)
  ORD-01 order reference line (v4.7, decisions batch 2 Ask 4 /
         D9): on the unified tree, both flow pages carry "Your
         order reference" and "quote it in any support ticket"
         in VISIBLE text. On a non-unified tree the check is
         NA, not PASS. (Code generation/freezing and the note's
         fifth segment are smoke-asserted behaviour.)
  HIS-01 purchase-history sentence (v4.7, decisions batch 2
         Ask 5 / D14): on the unified tree, both flow pages
         carry "Your purchase history is kept in a private
         register" and "transaction ID or order reference" in
         VISIBLE text (FIX-PACK (b) primary wording). On a
         non-unified tree the check is NA, not PASS
  RTE-01 route inventory (v4.1, CG-R4-02; v4.9 amendment):
         the unified tree must contain the home, donate, shop,
         app and server routes plus status.json; the
         link-through tree must contain its home route.
         Missing required routes FAIL
  NET-01 no unapproved network transmission (v4.1, CG-R4-02;
         v4.3 call-site analysis, CG-R41-02; v4.5 complete
         literal grammar + allowlist, CG-R43-02): every fetch /
         XMLHttpRequest.open / sendBeacon / WebSocket / EventSource
         / dynamic-import call site in public/ must take EXACTLY
         ONE string-literal destination token (any trailing
         expression — conditional, concatenation, further tokens
         — FAILS), the literal's value is normalized with WHATWG
         URL semantics before classification (tab/LF/CR removed,
         leading/trailing C0+space stripped, so a whitespace-
         prefixed external destination classifies as external),
         and the normalized destination must be the ONE reviewed
         request this site is permitted: the relative literal
         "status.json". Variable, interpolated-template or
         otherwise non-literal destinations FAIL, as does any
         ws:// or wss:// literal. Static call-site analysis
         only — see the header for the detection-scope statement
         and the runtime interception leg (smoke-network.js)
  CSP-01 Content Security Policy (v4.3, CG-R41-02; mechanism
         rewritten v4.4, CG-R43-01): every public/*.html page
         carries exactly ONE CSP <meta>, a direct child of <head>,
         placed before the first resource-loading element, whose
         policy is EXACTLY default-src 'self', script-src 'self'
         (no 'unsafe-inline'), style-src 'self' +
         fonts.googleapis.com, font-src fonts.gstatic.com,
         img-src 'self', connect-src 'self', form-action 'self',
         base-uri 'self' and object-src 'none' — duplicate
         directives, extra directives, altered value sets,
         duplicate value tokens, empty segments and a meta
         outside <head> or after a resource load all FAIL.
         Directive reasons: default-src is
         the deny-by-default baseline; script-src 'self' is real
         because the flow scripts are external files (extracted in
         v4.3) and no inline script remains; style-src allows the
         one approved remote stylesheet host (EXT-01) beside the
         site's own design.css; font-src allows the font files
         that stylesheet loads; img-src 'self' because brand
         artwork is local (ART-01); connect-src 'self' because
         the only fetch is the same-origin status.json read
         (NET-01); form-action 'self' because no form may submit
         to a payment destination (PAY-01) and the flows are
         JS-handled; base-uri 'self' blocks <base> hijacking of
         relative URLs; object-src 'none' because no plugin
         content exists
  TAX-01 no tax line (v4; decision 8): no tax amount, tax percentage
         or tax line in any public page's totals or prices
  BNC-01 BNC removed (v4; decision 10): the visible content of
         public/donate/index.html (scripts/styles stripped) contains
         no "BNC"
  DON-01 approved purpose sentence (v4; decision 9): the donations
         page carries the exact sentence "Donations help cover the
         costs of running GEAEXSMP."
  YT-01  no YouTube (v4; decision 11): no "youtube" anywhere in
         public/ (case-insensitive)
  HUB-01 no private server addressing (v4; decision 11;
         re-scoped v4.6 for FIX-PACK (f)): no hub.geaexsmp.net and
         no raw IPv4:port anywhere in public/; play.geaexsmp.net
         with a port, and any other port number, only as approved
         inside the homepage join-steps section (Java
         play.geaexsmp.net:25566, Bedrock port 25567 — Calvin's
         scoped relaxation, Dec 20, 2026)
  LNK-01 LinkShare removed (v4; decision 5): the storage key
         "geaexsmp-linkshare" and the link-library code markers
         appear nowhere in public/, and "LinkShare" appears in no
         public HTML page except the /app/ discontinued notice
  LNK-02 approved community links (v4; decisions 6 + 11): when the
         tree is the unified site (public/shop/index.html present),
         public/index.html links the owner-approved community and
         official destinations (Facebook group + Page, the three
         voting pages, rules, Terms/Privacy, Discord, live shop,
         live map, live status)
  ART-01 artwork inventory (Artwork round, v3.1 — an addition, no
         earlier check changed): every image file in public/ must be
         one of the harvested brand assets with recorded provenance
         (assets/img/logo.jpg, assets/img/server-art.jpg,
         assets/img/favicon.png — see round3/ARTWORK-REPORT.md),
         and every local <img src> /
         favicon <link rel="icon"> reference in a public page must
         resolve to a file inside the tree
"""
import os, re, sys
from urllib.parse import urlparse, unquote

UNAPPROVED_PRODUCTS = ["Fly Perk", "Extra Homes", "Server Coins",
                       "1 billion currency", "Donation of 15",
                       "Legendary", "Mythic"]
CATALOGUE_CENTS = {"VIP": 999, "MVP": 1500, "Champion": 3000,
                   "Crate Key": 199, "5x Crate Keys": 995}
DONATION_DENOMINATIONS = {5, 10, 15, 20, 25, 30, 40, 50, 75, 100}
APPROVED_DECIMAL_PRICES = {"9.99", "15.00", "30.00", "1.99", "9.95"}
ALLOWED_REMOTE_STYLE_HOSTS = {"fonts.googleapis.com", "fonts.gstatic.com"}
ARCHIVE_EXTS = (".zip", ".tar", ".gz", ".tgz", ".7z", ".rar")
SECRET_PATTERNS = [
    re.compile(r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(r"\bghp_[A-Za-z0-9]{30,}"),
    re.compile(r"\bgithub_pat_[A-Za-z0-9_]{30,}"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
]
PRICE_RE = re.compile(r"\$(\d+)(?:\.(\d{2}))?\b")

def read(path):
    with open(path, "rb") as f:
        return f.read()

def text_of(path):
    return read(path).decode("utf-8", "replace")

APPROVED_CASH_HOST = "cash.app"
APPROVED_CASH_PATH = "/$iiGeaex"
APPROVED_EXTERNAL_HOSTS = {
    "cash.app", "discord.gg", "facebook.com",
    "fonts.googleapis.com", "fonts.gstatic.com",
    "geaexsmp.net", "gnc.geaexsmp.net", "go.geaexsmp.net",
    "map.geaexsmp.net", "rules.geaexsmp.net", "shop.geaexsmp.net",
    "status.geaexsmp.net", "minecraft-server-list.com",
    "minecraftservers.org", "www.minerank.com",
    "calvinjohnssr.github.io",
}

def strip_comments(html_text):
    return re.sub(r"<!--.*?-->", " ", html_text, flags=re.S)

def visible_text(html_text):
    return strip_tags(strip_comments(html_text))

def parsed_url(raw):
    u = raw.strip()
    if u.startswith("//"):
        u = "https:" + u
    try:
        return urlparse(u)
    except ValueError:
        return None

def is_approved_cash_url(raw):
    """Exact parsed destination: https scheme, host cash.app,
    path /$iiGeaex with optional trailing slash. Nothing else."""
    p = parsed_url(raw)
    if p is None:
        return False
    return (p.scheme == "https" and (p.hostname or "") == APPROVED_CASH_HOST
            and p.path in (APPROVED_CASH_PATH, APPROVED_CASH_PATH + "/")
            and not p.query and not p.fragment)

def strip_tags(html_text):
    t = re.sub(r"<script.*?</script>", " ", html_text, flags=re.S | re.I)
    t = re.sub(r"<style.*?</style>", " ", t, flags=re.S | re.I)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", t)

# ---------- v4.3 (CG-R41-03): real HTML parsing for attributes ----
from html.parser import HTMLParser

class _AttrCollector(HTMLParser):
    """Collect every attribute of every element with a real HTML
    parser: quoted, unquoted, single-quoted and case-variant
    attributes all parse, entity references in values are decoded,
    and data-* attributes stay distinct attributes — they can never
    shadow the real href/src/action (ChatGPT's CG-R41-03 component
    tests captured a data-href instead of the real href and missed
    an unquoted href entirely under the old regex)."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.attrs = []    # (tag, attr-name, value) in document order
        self.anchors = []  # (attr dict, (line, col)) of every <a>
        self.metas = []    # attr dict of every <meta>
    def handle_starttag(self, tag, attrs):
        d = {}
        for name, value in attrs:
            name = name.lower()
            d.setdefault(name, value)
            if value is not None:
                self.attrs.append((tag.lower(), name, value))
        if tag.lower() == "a":
            self.anchors.append((d, self.getpos()))
        if tag.lower() == "meta":
            self.metas.append(d)
    handle_startendtag = handle_starttag

def _offset_of(text, line_col):
    line, col = line_col
    off = 0
    for i, ln in enumerate(text.split("\n")):
        if i == line - 1:
            return off + col
        off += len(ln) + 1
    return max(0, len(text) - 1)

def parsed_attrs(html_text):
    c = _AttrCollector()
    try:
        c.feed(html_text)
        c.close()
    except Exception:
        pass  # malformed HTML: partial collection stands; DOC-01 /
        # structural checks report the breakage separately (CG-V03)
    return c

# ---------- v4.4 (CG-R43-01): CSP meta location scanner -----------
_VOID_ELEMENTS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
}
# Elements whose appearance starts a protected resource load; the
# CSP meta must precede the first of these in document order or a
# real browser may load the resource before the policy applies.
_RESOURCE_ELEMENTS = {
    "script", "link", "img", "style", "iframe", "embed", "object",
    "video", "audio", "source", "track", "input", "form",
}

class _CspScanner(HTMLParser):
    """Document-order element scanner for CSP-01 (v4.4). Records
    every CSP <meta> with its parent element, and the position of
    the first resource-loading element. v4.3 searched the whole
    document text for a meta and so accepted a policy located in
    <body> — which the HTML spec ignores; only a CSP meta that is
    a child of <head> is honoured (ChatGPT CG-R43-01)."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []            # open non-void elements
        self.order = 0             # start-tag counter
        self.csp_metas = []        # (order, parent_tag, attr dict)
        self.first_resource = None  # order of first resource load
    def _element(self, tag, attrs):
        self.order += 1
        parent = self.stack[-1] if self.stack else None
        d = {}
        for name, value in attrs:
            d.setdefault(name.lower(), value)
        if tag == "meta" and \
           (d.get("http-equiv") or "").strip().lower() == \
           "content-security-policy":
            self.csp_metas.append((self.order, parent, d))
        if tag in _RESOURCE_ELEMENTS and self.first_resource is None:
            self.first_resource = self.order
    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        self._element(tag, attrs)
        if tag not in _VOID_ELEMENTS:
            self.stack.append(tag)
    def handle_startendtag(self, tag, attrs):
        self._element(tag.lower(), attrs)
    def handle_endtag(self, tag):
        tag = tag.lower()
        if tag in self.stack:
            while self.stack and self.stack[-1] != tag:
                self.stack.pop()
            if self.stack:
                self.stack.pop()

def csp_scan(html_text):
    s = _CspScanner()
    try:
        s.feed(html_text)
        s.close()
    except Exception:
        pass  # partial scan stands; structural checks report the
        # breakage separately (CG-V03 pattern)
    return s

# ---------- v4.3 (CG-R41-02): NET-01 call-site analysis -----------
_NET_CALL_RE = re.compile(
    r"(?:\bfetch\s*\(|\bsendBeacon\s*\(|new\s+WebSocket\s*\(|"
    r"new\s+EventSource\s*\(|\bimport\s*\(|\.open\s*\()")

def _call_args(text, start):
    """Return the argument string of the call whose '(' ends at
    `start`, scanning to the matching close paren with string /
    template awareness. Bounded; returns None if unbalanced."""
    depth = 1
    i = start
    quote = None
    while i < len(text) and depth > 0 and i - start < 4000:
        ch = text[i]
        if quote:
            if ch == "\\":
                i += 1
            elif ch == quote:
                quote = None
        elif ch in "\"'`":
            quote = ch
        elif ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        i += 1
    if depth != 0:
        return None
    return text[start:i - 1]

def _split_top_commas(args):
    parts, depth, quote, cur = [], 0, None, ""
    for ch in args:
        if quote:
            cur += ch
            if ch == quote:
                quote = None
            continue
        if ch in "\"'`":
            quote = ch
            cur += ch
        elif ch in "([{":
            depth += 1
            cur += ch
        elif ch in ")]}":
            depth -= 1
            cur += ch
        elif ch == "," and depth == 0:
            parts.append(cur)
            cur = ""
        else:
            cur += ch
    parts.append(cur)
    return parts

def _literal_token(e):
    """Parse exactly one string/template literal at the start of
    e (escape-aware). Returns (value, rest) or None when e does
    not start with a well-formed literal."""
    q = e[0]
    if q not in "\"'`":
        return None
    i = 1
    while i < len(e):
        ch = e[i]
        if ch == "\\":
            i += 2
            continue
        if ch == q:
            return e[1:i], e[i + 1:]
        i += 1
    return None

def _url_normalize(value):
    """WHATWG URL parser normalization, applied before
    classification (CG-R43-02 case E): remove all ASCII tab /
    LF / CR from the value, then strip leading and trailing C0
    controls and spaces. A browser resolves ' //example.invalid/'
    to the protocol-relative external URL; classifying the raw
    value instead missed exactly that."""
    v = value.replace("\t", "").replace("\n", "").replace("\r", "")
    return v.strip("".join(chr(c) for c in range(0x21)))

# v4.5 (CG-R43-02): the one reviewed network request this site is
# permitted — the home page's same-origin status.json read. Any
# other destination literal requires re-review and FAILs here.
_NET_ALLOWED_DESTINATION = "status.json"

def _classify_destination(expr):
    """Classify a destination expression. Returns None only when
    the expression is EXACTLY ONE string literal whose WHATWG-
    normalized value is the one permitted destination
    (_NET_ALLOWED_DESTINATION); otherwise a problem string.
    v4.5 (CG-R43-02) completes the literal grammar the v4.3
    helper left open: any trailing token after the literal
    (conditional, concatenation, identifier, second literal)
    FAILS in both the quoted and template branches, and the
    value is browser-normalized before classification."""
    e = expr.strip()
    if not e:
        return "empty destination expression"
    tok = _literal_token(e)
    if tok is None:
        if e[0] in "\"'`":
            return "unterminated string destination"
        return ("non-literal destination (variable or expression) "
                "is not provably same-origin")
    value, rest = tok
    if e[0] == "`" and "${" in value:
        return ("template-literal destination with interpolation "
                "is not provably same-origin")
    if rest.strip():
        return ("trailing expression after the destination "
                "literal (conditional, concatenation or other "
                "tokens): not a provable single literal")
    normalized = _url_normalize(value)
    if re.match(r"(?i)^[a-z][a-z0-9+.-]*:", normalized) or \
       normalized.startswith("//"):
        return f"absolute destination {value!r}"
    if normalized != _NET_ALLOWED_DESTINATION:
        return (f"destination {value!r} is not the one reviewed "
                f"network request this site is permitted "
                f"({_NET_ALLOWED_DESTINATION!r}); any other "
                f"network call requires re-review")
    return None

def main(root):
    results = []
    def add(status, cid, detail):
        results.append((status, cid, detail))

    if not os.path.isdir(root):
        print(f"FAIL SYS-01 tree directory missing: {root}")
        print("RESULT: FAIL")
        return 1

    files = []
    for base, _, names in os.walk(root):
        for n in names:
            files.append(os.path.relpath(os.path.join(base, n), root))
    files.sort()
    pub = "public"
    def in_public(f):
        return f == pub or f.startswith(pub + os.sep)
    def in_donate(f):
        return (pub + os.sep + "donate" + os.sep) in (f + os.sep) or \
               f == os.path.join(pub, "index.html") and False

    # ---------- WF-01 / WF-02 ----------
    wf_dir = os.path.join(root, ".github", "workflows")
    deploy_wfs = []
    wf_texts = {}
    if os.path.isdir(wf_dir):
        for n in sorted(os.listdir(wf_dir)):
            if n.endswith((".yml", ".yaml")):
                try:
                    t = text_of(os.path.join(wf_dir, n))
                except OSError:
                    continue
                wf_texts[n] = t
                if "deploy-pages" in t or "upload-pages-artifact" in t:
                    deploy_wfs.append(n)
    add("PASS" if len(deploy_wfs) == 1 else "FAIL", "WF-01",
        f"deployment workflows found: {deploy_wfs or 'none'}")

    wf2_problems = []
    if len(deploy_wfs) != 1:
        wf2_problems.append("no single deployment workflow to inspect")
    else:
        t = wf_texts[deploy_wfs[0]]
        for m in re.finditer(r"uses:\s*([A-Za-z0-9_.\-/]+)@([^\s]+)", t):
            action, ref = m.group(1), m.group(2)
            if not re.fullmatch(r"[0-9a-f]{40}", ref):
                wf2_problems.append(f"{action}@{ref} is not a full SHA pin")
        up_idx = t.find("upload-pages-artifact")
        if up_idx < 0:
            wf2_problems.append("no upload-pages-artifact step")
        else:
            window = t[up_idx:up_idx + 400]
            if not re.search(r"path:\s*['\"]?\.?/?public/?['\"]?\s*$", window, re.M):
                wf2_problems.append("upload artifact path is not public/")
            val_idx = t.find("validate.py")
            if val_idx < 0 or val_idx > up_idx:
                wf2_problems.append("no validate.py step before upload")
            else:
                step_window = t[max(0, val_idx - 300):val_idx + 200]
                if "continue-on-error" in step_window and \
                   re.search(r"continue-on-error:\s*true", step_window):
                    wf2_problems.append("validate step is continue-on-error")
        if "persist-credentials: false" not in t:
            wf2_problems.append("checkout persist-credentials: false missing")
    add("PASS" if not wf2_problems else "FAIL", "WF-02",
        "; ".join(wf2_problems) if wf2_problems else
        "pins full-SHA, artifact path public/, persist-credentials false, fail-closed validate step before upload")

    # ---------- PUB-01 / PUB-02 ----------
    pub_index = os.path.join(root, "public", "index.html")
    add("PASS" if os.path.isfile(pub_index) else "FAIL", "PUB-01",
        "public/index.html present" if os.path.isfile(pub_index)
        else "public/index.html MISSING")
    root_caps = [f for f in files if f in ("Index.html", "index.html")]
    add("PASS" if not root_caps else "FAIL", "PUB-02",
        f"root-level index files: {root_caps}" if root_caps else "no root index file")

    # ---------- RDM-01 ----------
    readme = os.path.join(root, "README.md")
    if not os.path.isfile(readme):
        add("FAIL", "RDM-01", "README.md missing")
    else:
        try:
            rb = read(readme)
            head = rb.lstrip()[:20].lower()
            html_like = head.startswith(b"<!doctype") or head.startswith(b"<html") \
                or head.startswith(b"doctype")
            identical = any(read(os.path.join(root, f)) == rb
                            for f in files if f.endswith(".html"))
            add("FAIL" if (html_like or identical) else "PASS", "RDM-01",
                "README is an HTML duplicate" if (html_like or identical)
                else "README is a real document")
        except OSError as e:
            add("FAIL", "RDM-01", f"README unreadable: {e}")

    # ---------- DOC-01 (controlled, CG-V03) ----------
    if not os.path.isfile(pub_index):
        add("FAIL", "DOC-01", "no public/index.html to check")
    else:
        try:
            raw = read(pub_index)
            if not raw.strip():
                add("FAIL", "DOC-01", "public/index.html is empty")
            else:
                first = raw.decode("utf-8", "replace").splitlines()[0].strip()
                add("PASS" if first == "<!DOCTYPE html>" else "FAIL", "DOC-01",
                    f"first line: {first!r}")
        except OSError as e:
            add("FAIL", "DOC-01", f"public/index.html unreadable: {e}")

    html_files = [f for f in files if f.endswith(".html")]
    all_text = {}
    for f in html_files:
        try:
            all_text[f] = text_of(os.path.join(root, f))
        except OSError:
            all_text[f] = ""

    # ---------- STS-01 (WARN heuristic, supplemental) ----------
    hits = [f for f, t in all_text.items() if "Lifesteal Online" in t]
    if hits:
        add("WARN", "STS-01",
            f"hardcoded 'Lifesteal Online' in {hits} (supplemental warning; PV-02 is authoritative)")
    else:
        add("PASS", "STS-01", "no hardcoded status claim")

    # ---------- EXT-01 (CG-V02) ----------
    ext_problems = []
    root_abs = os.path.abspath(root)
    def resolves(base_dir, ref):
        if ref.startswith("/"):
            # Server-absolute path on a project Pages site: the first
            # segment is the project name; the rest maps under public/.
            rest = ref.lstrip("/").split("/", 1)
            cand = os.path.join(root_abs, "public", rest[1] if len(rest) > 1 else "")
            return os.path.isfile(cand)
        target = os.path.normpath(os.path.join(base_dir, ref))
        return target.startswith(root_abs) and os.path.isfile(target)
    for f, t in all_text.items():
        base_dir = os.path.dirname(os.path.join(root_abs, f))
        for m in re.finditer(r"<script[^>]+src\s*=\s*[\"']([^\"']+)[\"']", t, re.I):
            src = m.group(1)
            if src.startswith(("http://", "https://", "//")):
                ext_problems.append(f"{f}: remote script {src}")
            elif not resolves(base_dir, src):
                ext_problems.append(f"{f}: local script does not resolve: {src}")
        for m in re.finditer(r"<link\b[^>]*>", t, re.I):
            tag = m.group(0)
            hm = re.search(r"href\s*=\s*[\"']([^\"']+)[\"']", tag, re.I)
            if not hm:
                continue
            href = hm.group(1)
            rm = re.search(r"rel\s*=\s*[\"']([^\"']+)[\"']", tag, re.I)
            rel = (rm.group(1) if rm else "").lower()
            if "canonical" in rel.split():
                # v4.6 (FIX-PACK (i)): a canonical link is
                # metadata, not a loaded resource — EXT-01
                # governs loaded resources only. The canonical
                # href is still an href attribute, so PAY-01's
                # external-navigation allowlist governs its
                # destination (fixture CG-VT79).
                continue
            if href.startswith(("http://", "https://", "//")):
                host = re.sub(r"^(https:)?//", "", href).split("/")[0]
                if host not in ALLOWED_REMOTE_STYLE_HOSTS:
                    ext_problems.append(f"{f}: remote stylesheet host not allowed: {host}")
            elif not resolves(base_dir, href):
                ext_problems.append(f"{f}: local stylesheet does not resolve: {href}")
    add("PASS" if not ext_problems else "FAIL", "EXT-01",
        "; ".join(ext_problems) if ext_problems else
        "no remote scripts; remote styles only from allowed font hosts; local references resolve")

    # ---------- SEC-01 ----------
    sec_hits = []
    for f in files:
        try:
            t = text_of(os.path.join(root, f))
        except (UnicodeDecodeError, OSError):
            continue
        if any(p.search(t) for p in SECRET_PATTERNS):
            sec_hits.append(f)
    add("PASS" if not sec_hits else "FAIL", "SEC-01",
        f"secret patterns in {sec_hits}" if sec_hits else "no secret patterns")

    # ---------- public/ texts ----------
    pub_texts = {}
    for f in files:
        if in_public(f):
            try:
                pub_texts[f] = text_of(os.path.join(root, f))
            except OSError:
                pub_texts[f] = ""

    # ---------- PRD-01 (CG-V01 denylist) ----------
    prd_hits = []
    for f, t in pub_texts.items():
        for name in UNAPPROVED_PRODUCTS:
            if name in t:
                prd_hits.append(f"{f}: {name!r}")
        if re.search(r"\bKit\b[^$]{0,40}\$\d", t) or re.search(r"\$\d[^<]{0,40}\bKit\b", t):
            prd_hits.append(f"{f}: priced 'Kit' (not in catalogue)")
    add("PASS" if not prd_hits else "FAIL", "PRD-01",
        f"unapproved products: {prd_hits}" if prd_hits else "no unapproved products in public/")

    # ---------- PRC-01 (CG-V01 binding + denominations) ----------
    prc_hits = []
    for f, t in pub_texts.items():
        if not f.endswith(".html"):
            continue
        visible = strip_tags(t)
        is_donate = (os.sep + "donate" + os.sep) in (os.sep + f)
        # Binding rule: the first price following a product name (up to
        # the next product name or 200 chars) is that product's price
        # and must equal the catalogue binding in integer cents.
        occurrences = []
        claimed = []  # spans claimed by longer names (e.g. 5x Crate Keys)
        for name, cents in sorted(CATALOGUE_CENTS.items(),
                                  key=lambda kv: -len(kv[0])):
            for m in re.finditer(re.escape(name), visible):
                if any(m.start() >= a and m.end() <= b for a, b in claimed):
                    continue
                claimed.append((m.start(), m.end()))
                occurrences.append((m.start(), m.end(), name, cents))
        occurrences.sort()
        for i, (start, end, name, cents) in enumerate(occurrences):
            seg_end = occurrences[i + 1][0] if i + 1 < len(occurrences) \
                else end + 200
            segment = visible[end:min(seg_end, end + 200)]
            pm = PRICE_RE.search(segment)
            if pm:
                val = int(pm.group(1)) * 100 + int(pm.group(2) or 0)
                if val != cents:
                    prc_hits.append(f"{f}: {name} priced ${pm.group(0)[1:]} (bound {cents} cents)")
        if is_donate:
            for pm in PRICE_RE.finditer(visible):
                if pm.group(2) is not None:
                    prc_hits.append(f"{f}: decimal amount ${pm.group(0)[1:]} on donations page")
                elif int(pm.group(1)) not in DONATION_DENOMINATIONS:
                    prc_hits.append(f"{f}: ${pm.group(1)} is not an approved donation denomination")
        else:
            for pm in PRICE_RE.finditer(visible):
                if pm.group(2) is not None and pm.group(0)[1:] not in APPROVED_DECIMAL_PRICES \
                   and not any(n in visible[max(0, pm.start() - 120):pm.start() + 120]
                               for n in CATALOGUE_CENTS):
                    prc_hits.append(f"{f}: unapproved decimal price ${pm.group(0)[1:]}")
    add("PASS" if not prc_hits else "FAIL", "PRC-01",
        f"price violations: {sorted(set(prc_hits))}" if prc_hits else
        "product prices bound to catalogue; donation denominations separate")

    # ---------- PAY-01 / PV-02 / PV-03 ----------
    # PAY-01 v4.1 (CG-R4-01): parsed-URL exact destination +
    # external-navigation allowlist. Three layers: (a) every
    # href/src/action attribute URL is parsed — a payment-like URL
    # must be exactly the approved destination, a <form> action may
    # never be a payment destination, and any absolute external URL
    # must sit on the allowlist; (b) percent-encoded payment URLs
    # FAIL; (c) bare cash.app tokens anywhere in the file (text,
    # comments, scripts) must be the approved handle.
    pay1_hits = []
    # v4.3 (CG-R41-03): attributes come from a real HTML parser
    # (parsed_attrs), not a regex — unquoted, single-quoted and
    # case-variant attributes are seen, and data-* attributes never
    # shadow the real href/src/action. Attribute extraction applies
    # to HTML files; script files are governed by NET-01 and the
    # bare-token scan below still covers every public file.
    for f, t in pub_texts.items():
        if not f.endswith(".html"):
            continue
        for tag, attr, raw_url in parsed_attrs(t).attrs:
            if attr not in ("href", "src", "action"):
                continue
            u = raw_url.strip()
            if not re.match(r"(?i)^(https?:)?//", u):
                continue  # relative / fragment / data: not external
            parsed = parsed_url(u)
            host = (parsed.hostname or "").lower() if parsed else ""
            decoded = unquote(u)
            payment_like = ("cash" in host or "cashapp" in decoded.lower()
                            or "cash.app" in decoded.lower())
            if payment_like:
                if tag.lower() == "form" or attr.lower() == "action":
                    pay1_hits.append(
                        f"{f}: form action points at a payment destination {u!r}")
                elif not is_approved_cash_url(u):
                    pay1_hits.append(
                        f"{f}: payment URL is not the exact approved destination: {u!r}")
            elif host not in APPROVED_EXTERNAL_HOSTS:
                pay1_hits.append(
                    f"{f}: external URL host not on the navigation allowlist: {host or u!r}")
            if decoded != u and ("cash" in decoded.lower()
                                 and not is_approved_cash_url(decoded)):
                pay1_hits.append(f"{f}: percent-encoded payment URL {u!r}")
        for m in re.finditer(r"cash\.app[^\s\"'<>]*", t, re.I):
            token = m.group(0).rstrip(",.;:)")
            if not re.fullmatch(r"cash\.app/\$iiGeaex/?", token, re.I):
                pay1_hits.append(f"{f}: unapproved cash.app reference {m.group(0)!r}")
    add("PASS" if not pay1_hits else "FAIL", "PAY-01",
        f"payment destination violations: {pay1_hits}" if pay1_hits else
        "every payment URL parses to exactly https://cash.app/$iiGeaex; all external URLs allowlisted")
    pv2 = [f for f, t in pub_texts.items() if "lifesteal online" in t.lower()]
    add("PASS" if not pv2 else "FAIL", "PV-02",
        f"'lifesteal online' (any case) present in {pv2}" if pv2 else "no 'lifesteal online' in public/")
    pv3_missing = [f for f, t in pub_texts.items()
                   if f.endswith(".html")
                   and "DEVELOPMENT PREVIEW" not in visible_text(t)]
    pv3_stale = [f for f, t in pub_texts.items() if "PAYMENTS DISABLED" in t]
    pv3_problems = ([f"{f}: DEVELOPMENT PREVIEW missing" for f in pv3_missing] +
                    [f"{f}: stale PAYMENTS DISABLED claim" for f in pv3_stale])
    add("PASS" if not pv3_problems else "FAIL", "PV-03",
        f"preview marker problems: {pv3_problems}" if pv3_problems else
        "DEVELOPMENT PREVIEW in the visible text of every public page; no PAYMENTS DISABLED claim")

    # ---------- INV-01 (CG-V05 inventory) ----------
    inv_hits = []
    for f, t in pub_texts.items():
        low = f.lower()
        if low.endswith(ARCHIVE_EXTS):
            inv_hits.append(f"{f}: archive in publication directory")
        base = os.path.basename(low)
        if base.startswith(("readme", "ledger")) or low.endswith((".py", ".md")):
            inv_hits.append(f"{f}: internal file in publication directory")
    for base, dirs, names in os.walk(os.path.join(root, "public")):
        for n in dirs + names:
            p = os.path.join(base, n)
            if os.path.islink(p):
                target = os.path.realpath(p)
                if not target.startswith(os.path.abspath(root)):
                    inv_hits.append(f"{os.path.relpath(p, root)}: symlink escapes tree")
    add("PASS" if not inv_hits else "FAIL", "INV-01",
        f"inventory violations: {inv_hits}" if inv_hits else
        "public/ holds only publication assets")

    # ---------- PAY-02 (v4.1, DOM/visible form) / SIM-02 / NET-01 --
    unified = os.path.join(pub, "shop", "index.html") in pub_texts
    flow_rels = (os.path.join(pub, "shop", "index.html"),
                 os.path.join(pub, "donate", "index.html"))
    if not unified:
        add("NA", "PAY-02",
            "not the unified tree (link-through tree): no flow pages, check not applicable")
    else:
        pay2_missing = []
        for rel in flow_rels:
            if rel not in pub_texts:
                pay2_missing.append(f"{rel}: REQUIRED flow page missing on the unified tree")
                continue
            t = pub_texts[rel]
            vis = visible_text(t).lower()
            # v4.3 (CG-R41-03): anchors come from the HTML parser —
            # the href is the element's real href attribute, never
            # a data-* decoy, in any quoting/case form.
            good_anchor_offsets = []
            for adict, pos in parsed_attrs(t).anchors:
                href = adict.get("href")
                if not href or not is_approved_cash_url(href):
                    continue
                if "disabled" in adict or \
                   (adict.get("aria-disabled") or "").lower() == "true":
                    pay2_missing.append(f"{rel}: payment anchor is disabled")
                    continue
                good_anchor_offsets.append(_offset_of(t, pos))
            if not good_anchor_offsets:
                pay2_missing.append(f"{rel}: no enabled <a> anchor to the approved Cash App destination")
            for marker, label in (
                    ("not a payment", "'not a payment' disclosure"),
                    ("manual", "manual fulfillment disclosure"),
                    ("no timeframe is promised", "no-timeframe disclosure"),
                    ("discord", "Discord support reference")):
                if marker not in vis:
                    pay2_missing.append(f"{rel}: {label} missing from VISIBLE text")
            if good_anchor_offsets:
                aoff = good_anchor_offsets[0]
                window = t[max(0, aoff - 4000):aoff + 4000]
                win_vis = visible_text(window).lower()
                for marker in ("not a payment", "manual",
                               "no timeframe is promised"):
                    if marker not in win_vis:
                        pay2_missing.append(
                            f"{rel}: '{marker}' not adjacent to the payment anchor")
        add("PASS" if not pay2_missing else "FAIL", "PAY-02",
            f"manual-fulfillment disclosure problems: {pay2_missing}" if pay2_missing
            else "flow pages carry an enabled payment anchor with visible adjacent manual-fulfillment disclosures")
    sim2_hits = []
    for f, t in pub_texts.items():
        if re.search(r"<meta[^>]+http-equiv\s*=\s*[\"']?refresh", t, re.I):
            sim2_hits.append(f"{f}: meta refresh")
        for pat, label in (
                ("location.replace(", "location.replace("),
                ("location.assign(", "location.assign("),
                ("window.open(", "window.open("),
                ("window.location", "window.location"),
                ("document.location", "document.location")):
            if pat in t:
                sim2_hits.append(f"{f}: {label}")
        if re.search(r"location\.href\s*=", t):
            sim2_hits.append(f"{f}: location.href assignment")
    add("PASS" if not sim2_hits else "FAIL", "SIM-02",
        f"auto-redirect mechanisms: {sim2_hits}" if sim2_hits else
        "no meta refresh / scripted location navigation / window.open in public/")
    # NET-01 v4.3 (CG-R41-02): call-site analysis. Every network
    # call site's destination argument must be a provably
    # same-origin string literal; variable / template-literal /
    # concatenated destinations FAIL because static analysis cannot
    # prove where they point. ws:// and wss:// literals anywhere
    # FAIL. Scope: static analysis of the served sources — the
    # runtime leg is the network-interception smoke run.
    net_hits = []
    for f, t in pub_texts.items():
        if not f.endswith((".html", ".js")):
            continue
        for m in re.finditer(r"wss?://", t, re.I):
            net_hits.append(f"{f}: WebSocket scheme literal "
                            f"{t[max(0, m.start()-20):m.start()+40]!r}")
        for m in _NET_CALL_RE.finditer(t):
            args = _call_args(t, m.end())
            if args is None:
                net_hits.append(f"{f}: unbalanced network call at "
                                f"offset {m.start()}")
                continue
            parts = _split_top_commas(args)
            call = m.group(0)
            if call.startswith(".open"):
                if len(parts) < 2:
                    net_hits.append(f"{f}: XMLHttpRequest.open "
                                    "without a destination argument")
                    continue
                dest_expr = parts[1]
            else:
                dest_expr = parts[0] if parts else ""
            problem = _classify_destination(dest_expr)
            if problem:
                net_hits.append(f"{f}: {call.strip()} …: {problem}")
    add("PASS" if not net_hits else "FAIL", "NET-01",
        f"network transmission violations: {net_hits}" if net_hits else
        "every network call site in public/ takes exactly one literal destination token, WHATWG-normalized, and it is the one reviewed request (status.json) (static call-site analysis; runtime leg: smoke-network.js)")

    # ---------- CSP-01 (v4.3, CG-R41-02; rewritten v4.4, CG-R43-01) ----------
    # Every public HTML page must carry exactly ONE CSP meta, a
    # direct child of <head>, placed before the first resource
    # load, whose serialized policy parses strictly and equals
    # the approved policy exactly — directive names AND value
    # sets. Reasons per directive are in the header check list.
    # The meta form is what GitHub Pages allows; no header-only
    # directive is used or claimed. v4.4 mechanism (CG-R43-01):
    # the meta is located by the _CspScanner HTML parser (parent
    # + document order recorded), duplicates are rejected instead
    # of dict-overwritten (a browser applies the FIRST occurrence
    # of a duplicated directive and ignores the rest — W3C CSP
    # parsing), and the key set itself must match exactly, so an
    # added directive fails too.
    CSP_REQUIRED = (
        ("default-src", {"'self'"}),
        ("script-src", {"'self'"}),
        ("style-src", {"'self'", "https://fonts.googleapis.com"}),
        ("font-src", {"'self'", "https://fonts.gstatic.com"}),
        ("img-src", {"'self'"}),
        ("connect-src", {"'self'"}),
        ("form-action", {"'self'"}),
        ("base-uri", {"'self'"}),
        ("object-src", {"'none'"}),
    )
    CSP_REQUIRED_MAP = dict(CSP_REQUIRED)
    csp_problems = []
    for f, t in pub_texts.items():
        if not f.endswith(".html"):
            continue
        scan = csp_scan(t)
        if not scan.csp_metas:
            csp_problems.append(f"{f}: no Content-Security-Policy meta")
            continue
        if len(scan.csp_metas) > 1:
            csp_problems.append(
                f"{f}: {len(scan.csp_metas)} Content-Security-Policy "
                f"metas (exactly one required)")
            continue
        meta_order, meta_parent, meta_attrs = scan.csp_metas[0]
        if meta_parent != "head":
            csp_problems.append(
                f"{f}: CSP meta is not a direct child of <head> "
                f"(parent: {meta_parent!r}); a browser ignores a "
                f"CSP meta outside <head>")
            continue
        if scan.first_resource is not None and \
           scan.first_resource < meta_order:
            csp_problems.append(
                f"{f}: a resource-loading element precedes the CSP "
                f"meta in document order; the policy must be in "
                f"force before the first resource load")
            continue
        content = meta_attrs.get("content")
        if content is None or not content.strip():
            csp_problems.append(f"{f}: CSP meta has an empty policy")
            continue
        directives = {}
        malformed = []
        for part in content.split(";"):
            if not part.strip():
                malformed.append("empty segment (stray separator "
                                 "or trailing semicolon)")
                continue
            bits = part.split()
            name = bits[0].lower()
            if not re.fullmatch(r"[a-z][a-z0-9-]*", name):
                malformed.append(f"invalid directive name {bits[0]!r}")
                continue
            if name in directives:
                malformed.append(f"duplicate directive {name!r} "
                                 f"(a browser applies the first "
                                 f"occurrence and ignores the rest)")
                continue
            values = bits[1:]
            if not values:
                malformed.append(f"directive {name!r} has no value")
                continue
            if len(set(values)) != len(values):
                malformed.append(f"directive {name!r} repeats a "
                                 f"value token")
                continue
            if any(("," in v) or ("<" in v) or (">" in v)
                   for v in values):
                malformed.append(f"directive {name!r} carries a "
                                 f"malformed value token")
                continue
            directives[name] = set(values)
        for m in malformed:
            csp_problems.append(f"{f}: CSP policy malformed: {m}")
        if malformed:
            continue
        extra = sorted(set(directives) - set(CSP_REQUIRED_MAP))
        if extra:
            csp_problems.append(
                f"{f}: CSP carries unapproved directives {extra}")
        for name, required in CSP_REQUIRED:
            got = directives.get(name)
            if got is None:
                csp_problems.append(f"{f}: CSP directive {name} missing")
            elif got != required:
                # Exact-set equality, not subset: the policy is
                # generated identically on every page, so any
                # added source (e.g. an extra connect-src host)
                # is a policy change and must FAIL here rather
                # than slip through a "contains" check.
                csp_problems.append(
                    f"{f}: CSP {name} is {sorted(got)}, requires "
                    f"exactly {sorted(required)}")
    add("PASS" if not csp_problems else "FAIL", "CSP-01",
        f"CSP problems: {csp_problems}" if csp_problems else
        "every public page carries exactly one CSP meta, a direct child of <head> before any resource load, with the exact approved policy (v4.4: parser-located, duplicates and extra directives rejected)")

    # ---------- DSC-01 (v4.2, owner correction B2d; ----------
    # ---------- rewritten v4.7, decisions batch 2 / D7) ----------
    # History: under B2d (v4.2) the Shop Discord field's purpose
    # was RECOGNITION — optional, labelled "so we can thank you" —
    # and this check enforced exactly that. In decisions batch 2
    # (AUSTIN-DECISIONS-2.md, Ask 3 / D7) the owner chose FIX-PACK
    # (c) Option 1: the field is REMOVED from the site, and
    # recognition happens when the buyer opens a Discord ticket
    # after paying and gives their username there. The v4.7 form
    # of this check therefore FAILs a discordName input (the
    # silent-collection route stays closed because nothing is
    # collected), requires the ticket-recognition line in the
    # shop page's visible text, and keeps the superseded Round 4
    # purpose-text ban unchanged.
    SUPERSEDED_PURPOSE = ("Collected for one purpose only",
                          "contact you about fulfilling your order")
    dsc_text_hits = [f"{f}: superseded Discord purpose text "
                     f"{frag!r} present"
                     for f, t in pub_texts.items()
                     for frag in SUPERSEDED_PURPOSE if frag in t]
    shop_rel_dsc = os.path.join(pub, "shop", "index.html")
    if dsc_text_hits:
        add("FAIL", "DSC-01",
            "superseded Discord purpose text: " + "; ".join(dsc_text_hits))
    elif shop_rel_dsc not in pub_texts:
        add("NA", "DSC-01",
            "no shop page in this tree: field checks not applicable; "
            "superseded purpose text absent")
    else:
        shop_t = pub_texts[shop_rel_dsc]
        dsc_problems = []
        if re.search(r"\bid\s*=\s*[\"']discordName[\"']", shop_t, re.I):
            dsc_problems.append(
                "shop page collects a Discord username (owner "
                "decision D7, batch 2: the field is removed — "
                "recognition happens in a Discord ticket, so the "
                "site collects nothing)")
        shop_vis = visible_text(shop_t)
        if "Want a thank-you shout-out?" not in shop_vis:
            dsc_problems.append(
                "ticket-recognition line 'Want a thank-you "
                "shout-out?' missing from visible shop text "
                "(FIX-PACK (c) Option 1 copy)")
        add("FAIL" if dsc_problems else "PASS", "DSC-01",
            "; ".join(dsc_problems) if dsc_problems else
            "shop collects no Discord username; ticket-recognition "
            "line present; superseded purpose text absent")

    # ---------- ORD-01 + HIS-01 (v4.7, decisions batch 2) ----------
    # ORD-01 (D9): both flow pages tell the buyer their order
    # reference and to quote it in any support ticket — the static
    # leg. The code's generation at review, its freeze, and its
    # presence as the note's fifth segment are behaviour, asserted
    # by the jsdom smoke test (same split as DSC-01's history).
    # HIS-01 (D14): both flow pages carry the approved
    # purchase-history sentence (FIX-PACK (b) primary wording).
    # Tree logic mirrors PAY-02: unified tree -> both flow pages
    # REQUIRED; non-unified tree -> NA, not PASS.
    ord_rel = (os.path.join(pub, "shop", "index.html"),
               os.path.join(pub, "donate", "index.html"))
    if os.path.join(pub, "shop", "index.html") not in pub_texts:
        add("NA", "ORD-01",
            "not the unified tree (link-through tree): no flow "
            "pages, check not applicable")
        add("NA", "HIS-01",
            "not the unified tree (link-through tree): no flow "
            "pages, check not applicable")
    else:
        ord_missing = []
        his_missing = []
        for rel in ord_rel:
            if rel not in pub_texts:
                ord_missing.append(
                    f"{rel}: REQUIRED flow page missing on the "
                    f"unified tree")
                his_missing.append(
                    f"{rel}: REQUIRED flow page missing on the "
                    f"unified tree")
                continue
            vis = visible_text(pub_texts[rel])
            if "Your order reference" not in vis or \
               "quote it in any support ticket" not in vis:
                ord_missing.append(
                    f"{rel}: order-reference line missing from "
                    f"VISIBLE text")
            if "Your purchase history is kept in a private " \
               "register" not in vis or \
               "transaction ID or order reference" not in vis:
                his_missing.append(
                    f"{rel}: purchase-history sentence missing "
                    f"from VISIBLE text")
        add("PASS" if not ord_missing else "FAIL", "ORD-01",
            f"order-reference problems: {ord_missing}" if ord_missing
            else "both flow pages carry the order-reference line "
                 "in visible text")
        add("PASS" if not his_missing else "FAIL", "HIS-01",
            f"purchase-history problems: {his_missing}" if his_missing
            else "both flow pages carry the purchase-history "
                 "sentence in visible text")

    # ---------- JOIN-01 + CNT-01 (v4.8, decisions batch 3) ----------
    # JOIN-01 (Pick 3): the owner approved publishing the three
    # friend-bot gamertags. On the unified tree the homepage
    # JOIN-STEPS span must name GNCJoin, GNetworkConnect and
    # JoinGSN in visible text, and the superseded generic line
    # the fix-pack round shipped while publication was
    # unconfirmed ("bot names are pinned in") must be absent.
    # CNT-01 (standing addition, same relay): support@geaexsmp.net
    # is an official contact; both flow pages must carry it in
    # visible text (FIX-PACK (a) block + footer variant).
    # Tree logic mirrors PAY-02/ORD-01: unified -> REQUIRED;
    # non-unified -> NA, not PASS.
    if os.path.join(pub, "shop", "index.html") not in pub_texts:
        add("NA", "JOIN-01",
            "not the unified tree (link-through tree): no "
            "homepage join steps, check not applicable")
        add("NA", "CNT-01",
            "not the unified tree (link-through tree): no flow "
            "pages, check not applicable")
    else:
        home_rel = os.path.join(pub, "index.html")
        join_problems = []
        if home_rel not in pub_texts:
            join_problems.append(
                f"{home_rel}: REQUIRED homepage missing on the "
                f"unified tree")
        else:
            home_t = pub_texts[home_rel]
            spans = [m.group(1) for m in re.finditer(
                r"<!--\s*JOIN-STEPS:BEGIN\s*-->(.*?)"
                r"<!--\s*JOIN-STEPS:END\s*-->", home_t, re.S)]
            if not spans:
                join_problems.append(
                    f"{home_rel}: JOIN-STEPS section missing")
            else:
                span_vis = visible_text(" ".join(spans))
                for tag in ("GNCJoin", "GNetworkConnect", "JoinGSN"):
                    if tag not in span_vis:
                        join_problems.append(
                            f"{home_rel}: approved friend-bot "
                            f"gamertag {tag} missing from the "
                            f"join-steps section")
            if "bot names are pinned in" in visible_text(home_t):
                join_problems.append(
                    f"{home_rel}: superseded generic gamertag "
                    f"line ('bot names are pinned in') still "
                    f"present after Pick 3 publication approval")
        add("PASS" if not join_problems else "FAIL", "JOIN-01",
            f"join-steps problems: {join_problems}" if join_problems
            else "homepage join steps name all three approved "
                 "friend-bot gamertags; superseded generic line "
                 "absent")
        cnt_missing = []
        for rel in ord_rel:
            if rel not in pub_texts:
                cnt_missing.append(
                    f"{rel}: REQUIRED flow page missing on the "
                    f"unified tree")
                continue
            if "support@geaexsmp.net" not in visible_text(
                    pub_texts[rel]):
                cnt_missing.append(
                    f"{rel}: official support email "
                    f"support@geaexsmp.net missing from VISIBLE "
                    f"text")
        add("PASS" if not cnt_missing else "FAIL", "CNT-01",
            f"support-contact problems: {cnt_missing}" if cnt_missing
            else "both flow pages carry the official support "
                 "email in visible text")

    # ---------- ART-01 (Artwork round, v3.1) ----------
    APPROVED_ARTWORK = {"assets/img/logo.jpg",
                        "assets/img/server-art.jpg", "assets/img/favicon.png"}
    # Only the reviewed full-size homepage image may use this additional path.
    hero_path = os.path.join(root, "public", "geaexsmp.png")
    if os.path.isfile(hero_path):
        import hashlib as artwork_hash
        with open(hero_path, "rb") as image:
            if artwork_hash.sha256(image.read()).hexdigest() == "9e7575c0d6ca84693460dc9227ff65e79745b5534af983d665d55cbc5a608c30":
                APPROVED_ARTWORK.add("geaexsmp.png")
    IMAGE_EXTS = (".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".ico")
    art_hits = []
    pub_abs = os.path.join(root, "public")
    for base, _dirs, names in os.walk(pub_abs):
        for n in names:
            if n.lower().endswith(IMAGE_EXTS):
                rel = os.path.relpath(os.path.join(base, n), pub_abs).replace(os.sep, "/")
                if rel not in APPROVED_ARTWORK:
                    art_hits.append(f"{rel}: image not in approved artwork inventory")
    for f, t in pub_texts.items():
        if not f.endswith(".html"):
            continue
        refs = re.findall(r"<img[^>]+src\s*=\s*[\"']([^\"']+)[\"']", t, re.I)
        refs += re.findall(r"<link[^>]+rel\s*=\s*[\"']icon[\"'][^>]+href\s*=\s*[\"']([^\"']+)[\"']", t, re.I)
        for ref in refs:
            if ref.startswith(("http://", "https://", "data:", "//")):
                continue
            if ref.startswith("/Geaex.github.io/"):
                target = os.path.join(pub_abs, ref[len("/Geaex.github.io/"):])
            elif ref.startswith("/"):
                art_hits.append(f"{f}: root-absolute image ref {ref!r} not mappable to tree")
                continue
            else:
                target = os.path.normpath(os.path.join(root, os.path.dirname(f), ref))
            if not os.path.isfile(target):
                art_hits.append(f"{f}: image ref {ref!r} does not resolve inside the tree")
    add("PASS" if not art_hits else "FAIL", "ART-01",
        f"artwork violations: {art_hits}" if art_hits else
        "public/ images limited to the approved artwork; all image refs resolve")

    # ---------- TAX-01 (v4, decision 8) ----------
    tax_hits = []
    for f, t in pub_texts.items():
        if not f.endswith(".html"):
            continue
        visible = strip_tags(t)
        if re.search(r"(?i)\btax\b[^<>\n]{0,30}\$\s?\d", visible) or \
           re.search(r"(?i)\$\s?\d[\d.]*[^<>\n]{0,30}\btax\b", visible) or \
           re.search(r"(?i)\btax\b[^<>\n]{0,30}\d+(\.\d+)?\s?%", visible):
            tax_hits.append(f"{f}: tax amount/rate present")
    add("PASS" if not tax_hits else "FAIL", "TAX-01",
        f"tax line violations: {tax_hits}" if tax_hits else
        "no tax amount or rate in public/")

    # ---------- BNC-01 / DON-01 (v4, decisions 10 + 9) ----------
    donate_rel = os.path.join(pub, "donate", "index.html")
    if donate_rel in pub_texts:
        donate_visible = strip_tags(pub_texts[donate_rel])
        add("FAIL" if re.search(r"bnc", donate_visible, re.I) else "PASS",
            "BNC-01",
            "BNC still present in visible donations content"
            if re.search(r"bnc", donate_visible, re.I) else
            "no BNC in visible donations content")
        purpose = "Donations help cover the costs of running GEAEXSMP."
        add("PASS" if purpose in donate_visible else "FAIL", "DON-01",
            "approved donations purpose sentence present"
            if purpose in donate_visible else
            "approved donations purpose sentence MISSING")
    else:
        add("NA", "BNC-01", "no donations page in this tree: check not applicable")
        add("NA", "DON-01", "no donations page in this tree: check not applicable")

    # ---------- YT-01 / HUB-01 (v4, decision 11) ----------
    yt_hits = [f for f, t in pub_texts.items() if "youtube" in t.lower()]
    add("PASS" if not yt_hits else "FAIL", "YT-01",
        f"YouTube references in {yt_hits}" if yt_hits else "no YouTube in public/")
    # v4.6 (FIX-PACK (f) deployment): the port scan is re-scoped
    # for Calvin's scoped relaxation — the default Java/Bedrock
    # ports are allowed ONLY inside the homepage join-steps
    # section (JOIN-STEPS:BEGIN/END markers in public/index.html):
    # the Java form play.geaexsmp.net:25566 and the Bedrock port
    # number 25567. Everything else is unchanged in effect: the
    # Hub address and raw IPv4:port are banned everywhere
    # (including inside the section), the address with any port
    # outside the section — or with any port but 25566 inside it —
    # FAILs, and any other port number inside the section FAILs.
    hub_hits = []
    home_key = os.path.join(pub, "index.html")
    for f, t in pub_texts.items():
        if "hub.geaexsmp.net" in t.lower():
            hub_hits.append(f"{f}: Hub address present")
        if re.search(r"\b\d{1,3}(\.\d{1,3}){3}\s*:\s*\d{2,5}\b", t):
            hub_hits.append(f"{f}: raw IPv4:port present")
        # v4.8: EVERY JOIN-STEPS span is scanned, not just the
        # first — a second marked section must not become a
        # blind spot (the real homepage has exactly one).
        sec_spans = []
        if f == home_key:
            sec_spans = [m.span(1) for m in re.finditer(
                r"<!--\s*JOIN-STEPS:BEGIN\s*-->(.*?)"
                r"<!--\s*JOIN-STEPS:END\s*-->", t, re.S)]
        for m in re.finditer(r"play\.geaexsmp\.net\s*:\s*(\d+)", t, re.I):
            allowed = (any(s0 <= m.start() and m.end() <= s1
                           for s0, s1 in sec_spans)
                       and m.group(1) == "25566")
            if not allowed:
                hub_hits.append(f"{f}: server address with port")
        for s0, s1 in sec_spans:
            section = t[s0:s1]
            for tok in re.findall(r"\b\d{5}\b", section):
                if tok not in ("25566", "25567"):
                    hub_hits.append(
                        f"{f}: unapproved port number {tok} in "
                        "homepage join steps")
            for m in re.finditer(r"port\s*(?:to|:)?\s*(\d{2,5})",
                                 section, re.I):
                if m.group(1) not in ("25566", "25567"):
                    hub_hits.append(
                        f"{f}: unapproved port {m.group(1)} in "
                        "homepage join steps")
    add("PASS" if not hub_hits else "FAIL", "HUB-01",
        f"private addressing violations: {hub_hits}" if hub_hits else
        "no Hub address or raw IP:port anywhere; server ports only "
        "as approved in the homepage join steps (Java "
        "play.geaexsmp.net:25566, Bedrock 25567)")

    # ---------- LNK-01 (v4, decision 5) ----------
    lnk1_hits = []
    for f, t in pub_texts.items():
        if "geaexsmp-linkshare" in t:
            lnk1_hits.append(f"{f}: LinkShare storage key present")
        if "saved-link" in t:
            lnk1_hits.append(f"{f}: link-library code marker present")
        if f.endswith(".html") and "LinkShare" in t and \
           f != os.path.join(pub, "app", "index.html"):
            lnk1_hits.append(f"{f}: LinkShare reference outside the discontinued notice")
    app_rel = os.path.join(pub, "app", "index.html")
    if app_rel in pub_texts and "localStorage" in pub_texts[app_rel]:
        lnk1_hits.append(f"{app_rel}: discontinued page still uses localStorage")
    add("PASS" if not lnk1_hits else "FAIL", "LNK-01",
        f"LinkShare removal violations: {lnk1_hits}" if lnk1_hits else
        "LinkShare code/storage removed; named only in the /app/ discontinued notice")

    # ---------- LNK-02 (v4, decisions 6 + 11) ----------
    shop_rel = os.path.join(pub, "shop", "index.html")
    if shop_rel in pub_texts and os.path.join(pub, "index.html") in pub_texts:
        home = pub_texts[os.path.join(pub, "index.html")]
        required_links = [
            "https://facebook.com/groups/1826339348418647/",
            "https://facebook.com/profile.php?id=1428018050398989",
            "https://minecraftservers.org/vote/696685",
            "https://minecraft-server-list.com/server/525280/",
            "https://www.minerank.com/geaexsmp/vote",
            "https://rules.geaexsmp.net/",
            "https://geaexsmp.net/legal",
            "https://discord.gg/CfHrTwzwsQ",
            "https://shop.geaexsmp.net/",
            "https://map.geaexsmp.net/",
            "https://status.geaexsmp.net/",
        ]
        home_hrefs = re.findall(r"<a\b[^>]*?href\s*=\s*[\"']([^\"']+)[\"']",
                                home, re.I)
        missing = [u for u in required_links if u not in home_hrefs]
        add("PASS" if not missing else "FAIL", "LNK-02",
            f"approved links missing from home page: {missing}" if missing else
            "home page carries all owner-approved community/official links")
    else:
        add("NA", "LNK-02", "not the unified site tree: check not applicable")

    # ---------- RTE-01 (v4.1, CG-R4-02 route inventory; v4.9: server route) ----------
    if unified:
        required_routes = [
            os.path.join(pub, "index.html"),
            os.path.join(pub, "donate", "index.html"),
            os.path.join(pub, "shop", "index.html"),
            os.path.join(pub, "app", "index.html"),
            os.path.join(pub, "server", "index.html"),
            os.path.join(pub, "status.json"),
        ]
        tree_kind = "unified"
    else:
        required_routes = [os.path.join(pub, "index.html")]
        tree_kind = "link-through"
    missing_routes = [r for r in required_routes
                      if r not in files and r not in pub_texts]
    present_routes = sorted(f for f in files if in_public(f))
    add("PASS" if not missing_routes else "FAIL", "RTE-01",
        (f"{tree_kind} tree route inventory missing: {missing_routes}"
         if missing_routes else
         f"{tree_kind} tree route inventory complete: {present_routes}"))

    failed = False
    counts = {"PASS": 0, "FAIL": 0, "WARN": 0, "NA": 0}
    for status, cid, detail in results:
        print(f"{status} {cid} {detail}")
        counts[status] = counts.get(status, 0) + 1
        if status == "FAIL":
            failed = True
    print(f"RESULT: {'FAIL' if failed else 'PASS'} "
          f"({counts['PASS']} PASS, {counts['FAIL']} FAIL, "
          f"{counts['WARN']} WARN, {counts['NA']} NA — NA is not a pass)")
    return 1 if failed else 0

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__); sys.exit(2)
    try:
        sys.exit(main(sys.argv[1]))
    except Exception as e:  # CG-V03: controlled failure, never a traceback
        print(f"FAIL SYS-01 controlled validator error: {type(e).__name__}: {e}")
        print("RESULT: FAIL")
        sys.exit(1)
