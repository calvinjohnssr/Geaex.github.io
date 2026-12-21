#!/usr/bin/env python3
"""GEAEXSMP validator fixture additions — CG-VT69..CG-VT79.
FIX-PACK deployment round (Dec 20, 2026): the HUB-01 re-scope for
Calvin's scoped ports relaxation (FIX-PACK (f)) and the EXT-01
canonical scoping (FIX-PACK (i)). Numbering continues after the
CG-R43-02 suite's CG-VT58..CG-VT68 (run_fixtures_r45.py).
Self-contained: builds the same compliant baselines as
run_fixtures_r43.py and runs the current validator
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
id-token: <redacted>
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
def record(fid, expected_exit, expected_fail, tree):
    code, fails, tb = run_validator(tree)
    ok = (code == expected_exit) and not tb
    if expected_fail is not None:
        ok = ok and (expected_fail in fails)
    if expected_exit == 0:
        ok = ok and not fails
    results.append(ok)
    print(f"{fid}: expected exit {expected_exit}, observed {code}, "
          f"FAILs {fails or '-'}"
          f"{', TRACEBACK!' if tb else ''} -> {'MATCH' if ok else 'DEVIATION'}")

def vt(fid, expected, mutate=None, expected_fail=None):
    tree = tempfile.mkdtemp(prefix=fid + "-")
    unified_baseline(tree)
    if mutate:
        mutate(tree)
    record(fid, expected, expected_fail, tree)
    shutil.rmtree(tree, ignore_errors=True)

def edit_index(tree, old, new, rel="public/index.html"):
    p = os.path.join(tree, rel)
    s = open(p).read()
    assert old in s, (rel, old[:40])
    open(p, "w").write(s.replace(old, new))

def join_section(java="play.geaexsmp.net:25566",
                 bedrock="set the port to 25567", extra=""):
    return ("<!-- JOIN-STEPS:BEGIN -->\n<div class=\"section\">\n"
            "<div class=\"section-title\">How to join</div>\n"
            f"<p>Java Edition (PC): set the Server Address to "
            f"<code>{java}</code>.</p>\n"
            f"<p>Bedrock: enter play.geaexsmp.net as the address, and "
            f"{bedrock}.</p>\n{extra}</div>\n<!-- JOIN-STEPS:END -->\n")

def add_section(snippet):
    return lambda t: edit_index(t, "</body>", snippet + "</body>")

# ---- HUB-01 re-scope (v4.6; FIX-PACK (f) deployment) ----
# Positive control: unmodified unified baseline -> compliant.
vt("CG-VT69", 0)
# Approved ports inside the marked homepage join-steps section
# (Java address:25566, Bedrock port 25567) -> PASS.
vt("CG-VT70", 0, add_section(join_section()))
# Wrong Java port inside the section -> HUB-01 FAIL.
vt("CG-VT71", 1, add_section(join_section(
    java="play.geaexsmp.net:25565")), expected_fail="HUB-01")
# An extra, unapproved port number inside the section (a
# SkyGen-style third port) -> HUB-01 FAIL.
vt("CG-VT72", 1, add_section(join_section(
    extra="<p>Another mode uses port 25570.</p>\n")),
    expected_fail="HUB-01")
# Wrong Bedrock port in the section's port instruction -> FAIL.
vt("CG-VT73", 1, add_section(join_section(
    bedrock="set the port to 25568")), expected_fail="HUB-01")
# The approved address:port on a NON-homepage page -> FAIL.
vt("CG-VT74", 1, lambda t: edit_index(
    t, "</body>", "<p>Join at play.geaexsmp.net:25566</p></body>",
    rel="public/shop/index.html"), expected_fail="HUB-01")
# The approved address:port on the homepage but OUTSIDE the
# marked join-steps section -> FAIL.
vt("CG-VT75", 1, add_section(
    "<p>Join at play.geaexsmp.net:25566</p>\n"),
    expected_fail="HUB-01")
# The Hub address stays banned even inside the join section.
vt("CG-VT76", 1, add_section(join_section(
    extra="<p>Direct: hub.geaexsmp.net</p>\n")),
    expected_fail="HUB-01")
# A raw IPv4:port stays banned even inside the join section.
vt("CG-VT77", 1, add_section(join_section(
    extra="<p>Direct: 203.0.113.7:25566</p>\n")),
    expected_fail="HUB-01")

# ---- EXT-01 canonical scoping (v4.6; FIX-PACK (i)) ----
# Canonical to an allowlisted production host: EXT-01 skips the
# metadata link; PAY-01's allowlist governs it -> PASS.
vt("CG-VT78", 0, lambda t: edit_index(
    t, "<title>Fixture</title>",
    "<title>Fixture</title>\n"
    '<link rel="canonical" href="https://geaexsmp.net/">'))
# Canonical to a host NOT on the navigation allowlist -> PAY-01
# FAIL (the canonical href is still an href attribute).
vt("CG-VT79", 1, lambda t: edit_index(
    t, "<title>Fixture</title>",
    "<title>Fixture</title>\n"
    '<link rel="canonical" href="https://example.invalid/">'),
    expected_fail="PAY-01")

print(f"TOTAL: {sum(results)}/{len(results)} MATCH")
sys.exit(0 if all(results) else 1)
