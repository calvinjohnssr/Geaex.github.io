#!/usr/bin/env python3
"""GEAEXSMP Round 1 deterministic static validator (Python stdlib only).

Usage: python3 validate.py <repo-tree-dir>
Prints one line per check: PASS|FAIL|WARN <check-id> <detail>.
Exit code 0 if no FAIL, 1 if any FAIL. Warnings do not fail the run.

Checks:
  WF-01  exactly one Pages deployment workflow in .github/workflows/
         (a workflow counts as a deployment workflow if it references
         deploy-pages or upload-pages-artifact)
  PUB-01 lowercase public/index.html present
  PUB-02 no root Index.html (capital) and no root index.html outside public/
  RDM-01 README.md exists and is not an HTML duplicate (does not start with
         a DOCTYPE / <html and is not byte-identical to any .html file)
  DOC-01 first line of public/index.html (or root Index.html) is exactly
         "<!DOCTYPE html>"
  STS-01 no hardcoded "Lifesteal Online" status claim without a nearby
         status label (WARN only in Round 1; page content is unchanged)
  EXT-01 no external scripts (<script ... src=) in any .html file
  SEC-01 no secret patterns (private keys, ghp_/github_pat_ tokens, AWS keys)
  PRD-01 no unapproved product names in public/ content:
         "Fly Perk", "Extra Homes", "Server Coins", "1 billion currency",
         "Donation of 15"
  PRC-01 verified-prices-only scan: any $-amount in public/ content or
         README.md must be one of the verified prices
         ($9.99, $15.00, $30.00, $1.99, $9.95)
  PV-01  preview safeguard (CG-R1-03): no "cash.app" string anywhere in
         public/ content (case-insensitive) — payment navigation must be
         absent from development previews
  PV-02  preview safeguard (CG-R1-04): no "Lifesteal Online" string
         anywhere in public/ content — no unverified status claim
"""
import os, re, sys

UNAPPROVED_PRODUCTS = ["Fly Perk", "Extra Homes", "Server Coins",
                       "1 billion currency", "Donation of 15"]
VERIFIED_PRICES = {"9.99", "15.00", "30.00", "1.99", "9.95"}
SECRET_PATTERNS = [
    re.compile(r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(r"\bghp_[A-Za-z0-9]{30,}"),
    re.compile(r"\bgithub_pat_[A-Za-z0-9_]{30,}"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
]

def read(path):
    with open(path, "rb") as f:
        return f.read()

def main(root):
    results = []
    def add(status, cid, detail):
        results.append((status, cid, detail))

    files = []
    for base, _, names in os.walk(root):
        for n in names:
            files.append(os.path.relpath(os.path.join(base, n), root))
    files.sort()

    # WF-01
    wf_dir = os.path.join(root, ".github", "workflows")
    deploy_wfs = []
    if os.path.isdir(wf_dir):
        for n in sorted(os.listdir(wf_dir)):
            if n.endswith((".yml", ".yaml")):
                text = read(os.path.join(wf_dir, n)).decode("utf-8", "replace")
                if "deploy-pages" in text or "upload-pages-artifact" in text:
                    deploy_wfs.append(n)
    add("PASS" if len(deploy_wfs) == 1 else "FAIL", "WF-01",
        f"deployment workflows found: {deploy_wfs or 'none'}")

    # PUB-01 / PUB-02
    pub_index = os.path.join(root, "public", "index.html")
    add("PASS" if os.path.isfile(pub_index) else "FAIL", "PUB-01",
        "public/index.html present" if os.path.isfile(pub_index)
        else "public/index.html MISSING")
    root_caps = [f for f in files if f in ("Index.html", "index.html")]
    add("PASS" if not root_caps else "FAIL", "PUB-02",
        f"root-level index files: {root_caps}" if root_caps else "no root index file")

    # RDM-01
    readme = os.path.join(root, "README.md")
    if not os.path.isfile(readme):
        add("FAIL", "RDM-01", "README.md missing")
    else:
        rb = read(readme)
        head = rb.lstrip()[:20].lower()
        html_like = head.startswith(b"<!doctype") or head.startswith(b"<html") \
            or head.startswith(b"doctype")
        identical = any(read(os.path.join(root, f)) == rb
                        for f in files if f.endswith(".html"))
        add("FAIL" if (html_like or identical) else "PASS", "RDM-01",
            "README is an HTML duplicate" if (html_like or identical)
            else "README is a real document")

    # DOC-01
    idx = pub_index if os.path.isfile(pub_index) else os.path.join(root, "Index.html")
    if os.path.isfile(idx):
        first = read(idx).decode("utf-8", "replace").splitlines()[0].strip()
        add("PASS" if first == "<!DOCTYPE html>" else "FAIL", "DOC-01",
            f"first line: {first!r}")
    else:
        add("FAIL", "DOC-01", "no index file to check")

    html_files = [f for f in files if f.endswith(".html")]
    all_text = {}
    for f in html_files:
        all_text[f] = read(os.path.join(root, f)).decode("utf-8", "replace")

    # STS-01 (warning)
    hits = [f for f, t in all_text.items() if "Lifesteal Online" in t]
    if hits:
        labelled = any("status" in all_text[f].lower().split("Lifesteal Online")[0][-200:]
                       for f in hits)
        add("PASS" if labelled else "WARN", "STS-01",
            f"hardcoded 'Lifesteal Online' in {hits} without a status label (R1 warning)")
    else:
        add("PASS", "STS-01", "no hardcoded status claim")

    # EXT-01
    ext = [f for f, t in all_text.items()
           if re.search(r"<script[^>]+src\s*=", t, re.I)]
    add("PASS" if not ext else "FAIL", "EXT-01",
        f"external scripts in {ext}" if ext else "no external scripts")

    # SEC-01 (scan every text file)
    sec_hits = []
    for f in files:
        try:
            t = read(os.path.join(root, f)).decode("utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        if any(p.search(t) for p in SECRET_PATTERNS):
            sec_hits.append(f)
    add("PASS" if not sec_hits else "FAIL", "SEC-01",
        f"secret patterns in {sec_hits}" if sec_hits else "no secret patterns")

    # PRD-01 (public/ only)
    prd_hits = []
    for f in files:
        if not f.startswith("public" + os.sep):
            continue
        try:
            t = read(os.path.join(root, f)).decode("utf-8", "replace")
        except OSError:
            continue
        for name in UNAPPROVED_PRODUCTS:
            if name in t:
                prd_hits.append(f"{f}: {name!r}")
    add("PASS" if not prd_hits else "FAIL", "PRD-01",
        f"unapproved products: {prd_hits}" if prd_hits else "no unapproved products in public/")

    # PRC-01 (public/ + README)
    bad_prices = []
    targets = [f for f in files if f.startswith("public" + os.sep)] + \
              (["README.md"] if os.path.isfile(readme) else [])
    for f in targets:
        t = read(os.path.join(root, f)).decode("utf-8", "replace")
        for m in re.finditer(r"\$(\d+\.\d{2})\b", t):
            if m.group(1) not in VERIFIED_PRICES:
                bad_prices.append(f"{f}: ${m.group(1)}")
    add("PASS" if not bad_prices else "FAIL", "PRC-01",
        f"unverified prices: {bad_prices}" if bad_prices else "only verified prices present")

    # PV-01 / PV-02 (public/ only, corrections round)
    pub_texts = {}
    for f in files:
        if f.startswith("public" + os.sep):
            pub_texts[f] = read(os.path.join(root, f)).decode("utf-8", "replace")
    pv1 = [f for f, t in pub_texts.items() if "cash.app" in t.lower()]
    add("PASS" if not pv1 else "FAIL", "PV-01",
        f"cash.app present in {pv1}" if pv1 else "no cash.app in public/")
    pv2 = [f for f, t in pub_texts.items() if "Lifesteal Online" in t]
    add("PASS" if not pv2 else "FAIL", "PV-02",
        f"'Lifesteal Online' present in {pv2}" if pv2 else "no 'Lifesteal Online' in public/")

    failed = False
    for status, cid, detail in results:
        print(f"{status} {cid} {detail}")
        if status == "FAIL":
            failed = True
    print("RESULT:", "FAIL" if failed else "PASS")
    return 1 if failed else 0

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__); sys.exit(2)
    sys.exit(main(sys.argv[1]))
