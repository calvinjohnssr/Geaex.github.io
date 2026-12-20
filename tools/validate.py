#!/usr/bin/env python3
"""GEAEXSMP deterministic static validator — v3 (Round 3 extension).

v3 adds SIM-01 / SIM-02 for the working preview flows. No v2 check
was removed or weakened; the additions are recorded in
round3/ROUND3-REPORT.md.

Usage: python3 validate.py <repo-tree-dir>
Prints one line per check: PASS|FAIL|WARN <check-id> <detail>.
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
         resolve to files inside the tree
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
  PV-01  no "cash.app" anywhere in public/ (case-insensitive)
  PV-02  no "lifesteal online" anywhere in public/ (case-insensitive,
         CG-V04)
  PV-03  preview marker required (CG-V04): every public/*.html page
         carries the visible preview notice — both "DEVELOPMENT
         PREVIEW" and "PAYMENTS DISABLED" present
  INV-01 publication inventory policy (CG-V05): public/ contains no
         archives (.zip/.tar/.gz/.tgz/.7z/.rar), no internal files
         (README*, LEDGER*, *.py, *.md), and no symlink escaping the
         tree
  SIM-01 simulation disclosure (Round 3): the interactive flow pages
         public/shop/index.html and public/donate/index.html, when
         present, must carry the explicit simulation marker
         "SIMULATED" (their checkout/donation flows must disclose,
         in the page itself, that completion is simulated)
  SIM-02 no auto-redirect mechanisms (Round 3, Option C sharing
         rule): no <meta http-equiv="refresh"> and no
         location.replace( anywhere in public/ — navigation is only
         ever a user-activated link or button
  ART-01 artwork inventory (Artwork round, v3.1 — an addition, no
         earlier check changed): every image file in public/ must be
         one of the harvested brand assets with recorded provenance
         (assets/img/logo.jpg, assets/img/banner.jpg,
         assets/img/server-art.jpg, assets/img/favicon.png — see
         round3/ARTWORK-REPORT.md), and every local <img src> /
         favicon <link rel="icon"> reference in a public page must
         resolve to a file inside the tree
"""
import os, re, sys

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

def strip_tags(html_text):
    t = re.sub(r"<script.*?</script>", " ", html_text, flags=re.S | re.I)
    t = re.sub(r"<style.*?</style>", " ", t, flags=re.S | re.I)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", t)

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
        for m in re.finditer(r"<link[^>]+href\s*=\s*[\"']([^\"']+)[\"']", t, re.I):
            href = m.group(1)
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

    # ---------- PV-01 / PV-02 / PV-03 ----------
    pv1 = [f for f, t in pub_texts.items() if "cash.app" in t.lower()]
    add("PASS" if not pv1 else "FAIL", "PV-01",
        f"cash.app present in {pv1}" if pv1 else "no cash.app in public/")
    pv2 = [f for f, t in pub_texts.items() if "lifesteal online" in t.lower()]
    add("PASS" if not pv2 else "FAIL", "PV-02",
        f"'lifesteal online' (any case) present in {pv2}" if pv2 else "no 'lifesteal online' in public/")
    pv3 = [f for f, t in pub_texts.items()
           if f.endswith(".html") and not ("DEVELOPMENT PREVIEW" in t and "PAYMENTS DISABLED" in t)]
    add("PASS" if not pv3 else "FAIL", "PV-03",
        f"preview marker missing on {pv3}" if pv3 else "preview marker on every public page")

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

    # ---------- SIM-01 / SIM-02 (Round 3) ----------
    sim1_missing = []
    for rel in (os.path.join(pub, "shop", "index.html"),
                os.path.join(pub, "donate", "index.html")):
        if rel in pub_texts and "SIMULATED" not in pub_texts[rel]:
            sim1_missing.append(rel)
    add("PASS" if not sim1_missing else "FAIL", "SIM-01",
        f"simulation marker missing on {sim1_missing}" if sim1_missing
        else "flow pages (shop/donate) carry the SIMULATED disclosure")
    sim2_hits = []
    for f, t in pub_texts.items():
        if re.search(r"<meta[^>]+http-equiv\s*=\s*[\"']?refresh", t, re.I):
            sim2_hits.append(f"{f}: meta refresh")
        if "location.replace(" in t:
            sim2_hits.append(f"{f}: location.replace(")
    add("PASS" if not sim2_hits else "FAIL", "SIM-02",
        f"auto-redirect mechanisms: {sim2_hits}" if sim2_hits else
        "no meta refresh / location.replace in public/")

    # ---------- ART-01 (Artwork round, v3.1) ----------
    APPROVED_ARTWORK = {"assets/img/logo.jpg", "assets/img/banner.jpg",
                        "assets/img/server-art.jpg", "assets/img/favicon.png"}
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
        "public/ images limited to the approved harvested artwork; all image refs resolve")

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
    try:
        sys.exit(main(sys.argv[1]))
    except Exception as e:  # CG-V03: controlled failure, never a traceback
        print(f"FAIL SYS-01 controlled validator error: {type(e).__name__}: {e}")
        print("RESULT: FAIL")
        sys.exit(1)
