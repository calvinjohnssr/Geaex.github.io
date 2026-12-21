#!/usr/bin/env python3
"""GEAEXSMP validator v4.4 fixture additions — CG-VT43..CG-VT57.
From ChatGPT MSG-2026-0007 (CG-R43-01 HIGH): the CSP-01 mechanism
cases — ChatGPT's two demonstrated v4.3 false acceptances
(duplicate directive with a permissive first occurrence; exact
policy on a meta in <body>), the rest of its repair list, and
positive controls. Self-contained: builds the same compliant
baselines as run_fixtures.py and runs the v4.4 validator
(round4/validator/validate.py).
Prints one summary line per fixture and a TOTAL line.
"""
import os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(os.path.dirname(HERE))
VALIDATOR = os.path.join(PROJ, "round4", "validator", "validate.py")

WORKFLOW = """name: Deploy static content to Pages
on:
  push:
    branches: ["main"]
  workflow_dispatch:
permissions:
  contents: read
  pages: write
  id-token: write
jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@11d5960a326750d5838078e36cf38b85af677262
        with:
          persist-credentials: false
      - name: Validate publication candidate
        run: python3 tools/validate.py .
      - uses: actions/configure-pages@983d7736d9b0ae728b81ab479565c72886d7745b
      - uses: actions/upload-pages-artifact@56afc609e74202658d3ffba0e8f6dda462b719fa
        with:
          path: public/
      - uses: actions/deploy-pages@368f82528645a54fb793d4d04e342629a3f51346
"""

CSP_META = ('<meta http-equiv="Content-Security-Policy" content="'
            "default-src 'self'; script-src 'self'; "
            "style-src 'self' https://fonts.googleapis.com; "
            "font-src 'self' https://fonts.gstatic.com; "
            "img-src 'self'; connect-src 'self'; form-action 'self'; "
            "base-uri 'self'; object-src 'none'\">")

BASE_INDEX = """<!DOCTYPE html>
<html lang="en">
<head><meta charset="utf-8">""" + CSP_META + """<title>Fixture</title></head>
<body>
<div class="preview-banner">DEVELOPMENT PREVIEW — PAYMENTS LIVE (MANUAL FULFILLMENT)</div>
<div class="server-status">SERVER STATUS NOT VERIFIED</div>
<h1>GEAEXSMP fixture page</h1>
</body>
</html>
"""

# v4.7 baseline modernization (decisions batch 2, Dec 20, 2026):
# the compliant flow panel also carries the D9 order-reference
# line, the D14 purchase-history sentence and the D7
# ticket-recognition line, because ORD-01 / HIS-01 / DSC-01
# (v4.7) require them in visible text. Mutations and expected
# outcomes are unchanged; only the compliant baseline moved with
# policy (same treatment as the v4 banner wording and the v4.3
# CSP meta).
# v4.8 baseline modernization (decisions batch 3): the shared
# flow panel also carries the official support email
# (CNT-01) and the unified homepage also carries the
# join-steps section naming the three owner-approved
# friend-bot gamertags (JOIN-01). Recorded in the v4.8
# validator header; no mutation or expectation changed.
FLOW_PANEL = """<div class="flow-panel">
<p><strong>Opening Cash App is not a payment.</strong> Fulfillment
is manual. <strong>No timeframe is promised.</strong> Support is
through Discord tickets.</p>
<p>Your order reference: GX-XXXXXX — quote it in any
support ticket</p>
<p>Your purchase history is kept in a private register. To see
your own history, open a Discord ticket with your exact in-game
name and your payment's transaction ID or order reference.</p>
<p>Want a thank-you shout-out? Open a ticket in the GEAEXSMP
Discord after you pay and tell us your Discord username —
we'll thank you there.</p>
<a class="btn" href="https://cash.app/$iiGeaex" target="_blank"
   rel="noopener">Open Cash App</a>
<p>Purchase help: Discord tickets or support@geaexsmp.net.</p>
</div>
"""

JOIN_SECTION = """<!-- JOIN-STEPS:BEGIN -->
<div class="section">
<div class="section-title">How to join</div>
<p>Java Edition (PC): set the Server Address to
<code>play.geaexsmp.net:25566</code>.</p>
<p>Bedrock: enter play.geaexsmp.net as the address, and set
the port to 25567.</p>
<p>Console: add the friend bots GNCJoin, GNetworkConnect and
JoinGSN as Xbox friends, then join the bot's game.</p>
</div>
<!-- JOIN-STEPS:END -->
"""

def write(tree, rel, content, mode="w"):
    p = os.path.join(tree, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, mode) as f:
        f.write(content)

def baseline(tree):
    write(tree, "README.md", "# Development preview\n")
    write(tree, ".github/workflows/pages.yml", WORKFLOW)
    write(tree, "public/index.html", BASE_INDEX)
    write(tree, "tools/validate.py", "# fixture copy of the validator\n")

def unified_baseline(tree):
    baseline(tree)
    links = "\n".join(
        f'<a href="{u}">link</a>' for u in [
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
        ])
    write(tree, "public/index.html", BASE_INDEX.replace(
        "</body>", links + "\n" + JOIN_SECTION + "</body>"))
    write(tree, "public/shop/index.html", BASE_INDEX.replace(
        "</body>", FLOW_PANEL + "</body>"))
    write(tree, "public/donate/index.html", BASE_INDEX.replace(
        "</body>",
        "<p>Donations help cover the costs of running GEAEXSMP.</p>\n"
        + FLOW_PANEL + "</body>"))
    write(tree, "public/app/index.html", BASE_INDEX.replace(
        "</body>", "<p>LinkShare was discontinued by the owner.</p></body>"))
    write(tree, "public/status.json", "{}\n")
    # v4.9 baseline modernization (RTE-01 amendment): the
    # compliant unified baseline also carries the /server/
    # route, mandatory on the unified tree since v4.9.
    # Recorded in the v4.9 validator header; no mutation or
    # expected outcome in this runner changed.
    write(tree, "public/server/index.html", BASE_INDEX.replace(
        "<h1>GEAEXSMP fixture page</h1>",
        "<h1>GEAEXSMP fixture server page</h1>"))

def run_validator(tree):
    r = subprocess.run([sys.executable, VALIDATOR, tree],
                       capture_output=True, text=True)
    fails = [ln.split()[1] for ln in r.stdout.splitlines()
             if ln.startswith("FAIL ")]
    tb = "Traceback" in (r.stdout + r.stderr)
    return r.returncode, fails, tb

results = []
def record(fid, expected_exit, tree):
    code, fails, tb = run_validator(tree)
    ok = (code == expected_exit) and not tb
    results.append(ok)
    print(f"{fid}: expected exit {expected_exit}, observed {code}, "
          f"FAILs {fails or '-'}"
          f"{', TRACEBACK!' if tb else ''} -> {'MATCH' if ok else 'DEVIATION'}")

def vt(fid, expected, mutate=None, unified=False):
    tree = tempfile.mkdtemp(prefix=fid + "-")
    (unified_baseline if unified else baseline)(tree)
    if mutate:
        mutate(tree)
    record(fid, expected, tree)
    shutil.rmtree(tree, ignore_errors=True)

def add_to_index(snippet):
    return lambda t: write(t, "public/index.html",
        BASE_INDEX.replace("</body>", snippet + "</body>"))


# ---- CG-R43-01: CSP-01 mechanism (v4.4) ----
POLICY = ("default-src 'self'; script-src 'self'; "
          "style-src 'self' https://fonts.googleapis.com; "
          "font-src 'self' https://fonts.gstatic.com; "
          "img-src 'self'; connect-src 'self'; form-action 'self'; "
          "base-uri 'self'; object-src 'none'")

def with_policy(new_policy):
    return lambda t: write(t, "public/index.html",
        BASE_INDEX.replace(POLICY, new_policy))

def move_csp(snippet_fn):
    return snippet_fn

# Positive control: unmodified unified baseline -> compliant.
vt("CG-VT43", 0, None, unified=True)
# ChatGPT case 2: duplicate connect-src, PERMISSIVE first occurrence
# followed by the required restrictive one. A browser applies the
# first and ignores the duplicate; v4.3's dict overwrote it and
# accepted. v4.4 must reject the duplicate itself.
vt("CG-VT44", 1, with_policy(POLICY.replace(
    "connect-src 'self'", "connect-src *; connect-src 'self'")))
# Duplicate directive, restrictive first, permissive second: still
# a duplicate -> reject regardless of order or values.
vt("CG-VT45", 1, with_policy(POLICY.replace(
    "connect-src 'self'", "connect-src 'self'; connect-src *")))
# ChatGPT case 3: otherwise exact policy on a meta in <body>. The
# HTML spec honours only a CSP meta that is a child of <head>;
# v4.3's document-wide search accepted this. v4.4 must reject.
def csp_to_body(t):
    write(t, "public/index.html",
          BASE_INDEX.replace(CSP_META, "").replace(
              "</body>", CSP_META + "</body>"))
vt("CG-VT46", 1, csp_to_body)
# Two CSP metas (both individually valid, both in <head>) -> the
# exactly-one rule rejects.
vt("CG-VT47", 1, lambda t: write(t, "public/index.html",
    BASE_INDEX.replace(CSP_META, CSP_META + CSP_META)))
# CSP meta placed AFTER a stylesheet load in <head> -> the policy
# is not in force before the first resource load -> reject.
vt("CG-VT48", 1, lambda t: write(t, "public/index.html",
    BASE_INDEX.replace(CSP_META,
        '<link rel="stylesheet" href="assets/design.css">' + CSP_META)))
# Altered value set (img-src widened with data:) -> reject.
vt("CG-VT49", 1, with_policy(POLICY.replace(
    "img-src 'self'", "img-src 'self' data:")))
# Extra unapproved directive appended -> reject (v4.3 checked only
# the required directives and accepted this).
vt("CG-VT50", 1, with_policy(POLICY + "; worker-src 'self'"))
# Stray separator: doubled semicolon mid-policy -> malformed.
vt("CG-VT51", 1, with_policy(POLICY.replace(
    "default-src 'self';", "default-src 'self';;")))
# Empty policy -> reject.
vt("CG-VT52", 1, lambda t: write(t, "public/index.html",
    BASE_INDEX.replace(POLICY, "")))
# Directive with no value -> malformed.
vt("CG-VT53", 1, with_policy(POLICY.replace(
    "connect-src 'self'", "connect-src")))
# Trailing semicolon -> empty final segment -> malformed.
vt("CG-VT54", 1, with_policy(POLICY + ";"))
# Duplicate value token inside one directive -> malformed.
vt("CG-VT55", 1, with_policy(POLICY.replace(
    "connect-src 'self'", "connect-src 'self' 'self'")))
# CSP meta wrapped in a <div> inside <head>: present in the head's
# text but NOT a direct child of <head> -> reject.
vt("CG-VT56", 1, lambda t: write(t, "public/index.html",
    BASE_INDEX.replace(CSP_META, "<div>" + CSP_META + "</div>")))
# Positive control: meta after <title> (a non-resource element)
# but before any resource load -> still compliant.
vt("CG-VT57", 0, lambda t: write(t, "public/index.html",
    BASE_INDEX.replace(CSP_META + "<title>Fixture</title>",
                       "<title>Fixture</title>" + CSP_META)))

print(f"TOTAL: {sum(results)}/{len(results)} MATCH")
sys.exit(0 if all(results) else 1)
