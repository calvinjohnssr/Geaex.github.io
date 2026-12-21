
    /*
     * GEAEXSMP shop — working cart, owner-approved live manual
     * checkout (Austin decisions 1, 7, 8, Dec 20, 2026).
     *
     * The only payment destination is the owner's Cash App,
     * https://cash.app/$iiGeaex, opened in a new tab from the
     * review step. Opening Cash App is not a payment; fulfillment
     * is manual and no timeframe is promised. This script never
     * represents automated payment verification, because none
     * exists.
     *
     * Owner corrections (Austin, Dec 20, 2026;
     * AUSTIN-CLAUDE-GITHUB-ROUND.md B2a/B2b): each rank is capped
     * at one per order because repeat self-purchases of an owned
     * rank are blocked; and the whole order is one combined
     * payment with one note, as the owner approved.
     *
     * Decisions batch 2 (Austin, Dec 20, 2026;
     * AUSTIN-DECISIONS-2.md): D9 — every order carries a unique
     * order code (GX-XXXXXX) as the fifth, trailing segment of the
     * payment note; this AMENDS decision 7's format with the
     * owner's approval (FIX-PACK (d) Variant A). The code is
     * generated at review and frozen with it. D7 — the Discord
     * field is REMOVED (FIX-PACK (c) Option 1): this page collects
     * no Discord username; a buyer who wants a thank-you opens a
     * Discord ticket after paying and gives their username there.
     *
     * Payment-friction fixes (Calvin's order, Dec 20, 2026 —
     * "fix the problems so anyone can pay easily"): at review,
     * the pay button's link gains the frozen total as its amount
     * segment. Whether Cash App prefills that amount is the
     * provider's behavior and is NOT guaranteed or represented
     * (F-P03, MSG-2026-0014): the page copy tells the buyer to
     * confirm the amount and the $iiGeaex destination in Cash
     * App before sending, and the pay panel states the full
     * manual-entry fallback. A link cannot carry the note, so
     * the copy step stays. The same link is rendered as a QR
     * code for desktop buyers paying by phone. The static href
     * in the page remains the bare approved destination — the
     * amount is appended by this script, at review, from the
     * frozen cart total only, and any edit that invalidates the
     * review resets it (and clears every rendered QR).
     */

    const CATALOGUE = {
      "VIP": 999,
      "MVP": 1500,
      "Champion": 3000
    };

    const cart = new Map();

    const cartList = document.getElementById("cartList");
    const cartEmpty = document.getElementById("cartEmpty");
    const cartTotalRow = document.getElementById("cartTotalRow");
    const cartTotal = document.getElementById("cartTotal");
    const nameInput = document.getElementById("minecraftName");
    const errorMessage = document.getElementById("errorMessage");
    const reviewPanel = document.getElementById("reviewPanel");
    const reviewSummary = document.getElementById("reviewSummary");
    const notePreview = document.getElementById("notePreview");
    const orderCodeValue = document.getElementById("orderCodeValue");
    const payPanel = document.getElementById("payPanel");
    const paySummary = document.getElementById("paySummary");
    const payOrderCodeValue =
      document.getElementById("payOrderCodeValue");
    const copyResult = document.getElementById("copyResult");
    const payButton = document.getElementById("payButton");
    const payQr = document.getElementById("payQr");
    const payQrAmount = document.getElementById("payQrAmount");
    const payQrDone = document.getElementById("payQrDone");
    const copyResultPay = document.getElementById("copyResultPay");

    // D9 order code (Austin decisions batch 2, FIX-PACK (d)
    // Variant A): "GX-" + 6 characters from a 31-character
    // unambiguous alphabet (no 0/O/1/I/L) — 3 characters from the
    // current time in base-31 plus 3 from Math.random(). Display-
    // grade uniqueness is enough at this order volume; the D5
    // register's real duplicate control remains the Cash App
    // transaction ID, not this code. One code per order: it is
    // generated at review, frozen with the review, and any edit
    // that invalidates the review clears it so a re-review
    // generates a fresh one.
    const ORDER_CODE_ALPHABET = "ABCDEFGHJKMNPQRSTUVWXYZ23456789";
    let orderCode = null;

    function generateOrderCode() {
      let code = "";
      let t = Date.now();
      for (let i = 0; i < 3; i++) {
        code += ORDER_CODE_ALPHABET[t % 31];
        t = Math.floor(t / 31);
      }
      for (let i = 0; i < 3; i++) {
        code += ORDER_CODE_ALPHABET[
          Math.floor(Math.random() * ORDER_CODE_ALPHABET.length)];
      }
      return "GX-" + code;
    }

    function money(cents) {
      return "$" + (cents / 100).toFixed(2);
    }

    // The approved payment destination, as a single literal.
    // The amount segment is appended to it at runtime, never
    // written out in this file, so the only destination this
    // script can produce is the owner's cashtag with an amount.
    const CASH_APP_BASE = "https://cash.app/$iiGeaex";

    // Amount segment for the payment link: whole dollars stay
    // whole ("25"), anything else carries its cents ("24.99").
    function cashAmount(cents) {
      return cents % 100 === 0
        ? String(cents / 100)
        : (cents / 100).toFixed(2);
    }

    function cashLink(cents) {
      return CASH_APP_BASE + "/" + cashAmount(cents);
    }

    // Point the pay button at the frozen total and draw the
    // matching QR. Called at review, with the reviewed total —
    // the link and the code can never name a different amount
    // than the note the buyer reviewed.
    function armPayAction(totalCents) {
      const link = cashLink(totalCents);
      payButton.setAttribute("href", link);
      payButton.textContent =
        "Pay " + money(totalCents) + " with Cash App";
      renderPayQr(payQr, link);
      payQrAmount.textContent =
        "Scan to pay " + money(totalCents) +
        " — check the amount and the $iiGeaex destination " +
        "in Cash App before you send.";
    }

    // Empty every rendered QR (both panels) and the QR
    // caption, and drop the inspectable payload attribute. A
    // QR encodes an amount, so a stale one surviving an edit
    // would offer a superseded total for scanning (F-P01
    // stale-state requirement, MSG-2026-0014).
    function clearPayQrs() {
      for (const el of [payQr, payQrDone]) {
        if (!el) continue;
        el.textContent = "";
        el.removeAttribute("data-pay-url");
      }
      if (payQrAmount) {
        payQrAmount.textContent = "";
      }
    }

    // Back to the bare approved destination and the plain
    // label, with every rendered QR cleared. Runs whenever a
    // review is invalidated, so a stale amount never survives
    // an edit.
    function resetPayAction() {
      payButton.setAttribute("href", CASH_APP_BASE);
      payButton.textContent = "Pay with Cash App";
      clearPayQrs();
    }

    // QR of the payment link, drawn as inline SVG from the
    // vendored generator (assets/qrcode.js — QR Code Generator
    // for JavaScript, MIT License, Kazuhiko Arase). The exact
    // encoded link is exposed on the container as data-pay-url
    // so it stays inspectable. A failure here never breaks the
    // pay button: the QR is an enhancement, the link is not.
    function renderPayQr(container, url) {
      if (!container) return;
      container.textContent = "";
      container.setAttribute("data-pay-url", url);
      try {
        let qr = null;
        for (let type = 2; type <= 12 && !qr; type++) {
          try {
            const candidate = qrcode(type, "M");
            candidate.addData(url);
            candidate.make();
            qr = candidate;
          } catch (e) { /* symbol too small — try a larger one */ }
        }
        if (!qr) return;
        const count = qr.getModuleCount();
        // Four-module quiet zone on every side, guaranteed in
        // the SVG itself (F-P02, MSG-2026-0014): the quiet
        // zone is part of the QR symbol — page CSS padding is
        // not a substitute for it.
        const quiet = 4;
        const size = count + quiet * 2;
        let path = "";
        for (let r = 0; r < count; r++) {
          for (let c = 0; c < count; c++) {
            if (qr.isDark(r, c)) {
              path += "M" + (c + quiet) + " " + (r + quiet) +
                "h1v1h-1z";
            }
          }
        }
        container.innerHTML =
          '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' +
          size + " " + size + '" role="img" aria-label="QR code ' +
          'for the payment link"><rect width="' +
          size + '" height="' + size + '" fill="#ffffff"/>' +
          '<path d="' + path + '" fill="#000000"/></svg>';
      } catch (e) { /* the pay button still works without it */ }
    }

    // One-tap copy with the confirmation ON the button: the
    // label flips to "Copied ✓" so the buyer sees it where
    // their finger already is, then flips back. The small-print
    // line keeps the manual fallback wording.
    function wireCopyButton(button, resultEl, getNote) {
      if (!button) return;
      const label = button.textContent.trim();
      button.addEventListener("click", async () => {
        try {
          await navigator.clipboard.writeText(getNote());
          resultEl.textContent =
            "Payment note copied. Paste it into Cash App exactly as shown.";
          button.textContent = "Copied ✓";
          setTimeout(() => { button.textContent = label; }, 2000);
        } catch (e) {
          resultEl.textContent =
            "Copying did not work — select the note text above and copy it manually. The note must reach Cash App exactly as shown.";
        }
      });
    }

    function cartTotalCents() {
      let total = 0;
      for (const [name, qty] of cart) {
        total += CATALOGUE[name] * qty;
      }
      return total;
    }

    function showError(message) {
      errorMessage.textContent = message;
      errorMessage.style.display = "block";
    }

    function hideError() {
      errorMessage.style.display = "none";
    }

    // CG-R4-03 hardening (Dec 20, 2026): the payment note is a
    // delimiter-separated record ("GEAEXSMP | name | product |
    // amount | order code"), so an in-game name containing the "|"
    // delimiter or any control character would corrupt it. Such
    // input is rejected, never silently stripped — legitimate
    // Bedrock spaces are preserved exactly.
    function validateField(value, label) {
      if (/[|\u0000-\u001F\u007F]/.test(value)) {
        return label + " cannot contain the | character or control " +
          "characters. Spaces are fine — enter it exactly as it " +
          "appears in game.";
      }
      return null;
    }

    // CG-R4-03 hardening: a review is a freeze. Any edit to the
    // cart or the in-game name after review invalidates the
    // review, so the note that is paid from is always exactly the
    // note that was reviewed. D9 (decisions batch 2): the order
    // code is frozen with the review too — invalidating the
    // review clears the code, and the re-review generates a
    // fresh one (FIX-PACK (d): any edit regenerates review and
    // code).
    function invalidateReview() {
      orderCode = null;
      resetPayAction();
      if (!reviewPanel.hidden || !payPanel.hidden) {
        reviewPanel.hidden = true;
        payPanel.hidden = true;
        showError(
          "Your details changed — review your order again so the " +
          "payment note matches exactly."
        );
      }
    }

    function renderCart() {
      cartList.textContent = "";

      for (const [name, qty] of cart) {
        const row = document.createElement("li");
        row.className = "cart-row";

        const label = document.createElement("span");
        label.className = "cart-name";
        label.textContent = name + " — " + money(CATALOGUE[name]);

        const controls = document.createElement("span");
        controls.className = "qty-controls";

        const minus = document.createElement("button");
        minus.type = "button";
        minus.className = "qty-btn";
        minus.textContent = "−";
        minus.setAttribute("aria-label", "Remove one " + name);
        minus.addEventListener("click", () => changeQty(name, -1));

        const value = document.createElement("span");
        value.className = "qty-value";
        value.textContent = String(qty);

        const plus = document.createElement("button");
        plus.type = "button";
        plus.className = "qty-btn";
        plus.textContent = "+";
        plus.setAttribute("aria-label", "Add one " + name);
        if (qty >= MAX_PER_RANK) {
          plus.disabled = true;
          plus.setAttribute("aria-label",
            "Only one " + name + " per order");
        }
        plus.addEventListener("click", () => changeQty(name, 1));

        controls.append(minus, value, plus);

        const line = document.createElement("span");
        line.className = "cart-line-price";
        line.textContent = money(CATALOGUE[name] * qty);

        const remove = document.createElement("button");
        remove.type = "button";
        remove.className = "btn-remove";
        remove.textContent = "Remove";
        remove.addEventListener("click", () => {
          cart.delete(name);
          renderCart();
        });

        row.append(label, controls, line, remove);
        cartList.appendChild(row);
      }

      const empty = cart.size === 0;
      cartEmpty.hidden = !empty;
      cartTotalRow.hidden = empty;
      if (!empty) {
        cartTotal.textContent = money(cartTotalCents());
      }

      // Any cart render after a review means the cart changed:
      // the reviewed note is stale and the review is invalidated.
      invalidateReview();
    }

    nameInput.addEventListener("input", invalidateReview);

    // Owner decision (Austin, Dec 20, 2026; AUSTIN-CLAUDE-GITHUB-
    // ROUND.md B2a): buying the same rank twice for yourself is
    // blocked — a rank you already own can't be fulfilled again.
    // A static page cannot check in-game ownership, so the cart
    // caps every rank at one per order and the rule is stated in
    // the page copy; the binding enforcement is the owner's
    // duplicate check at manual fulfillment (reconciliation
    // procedure). Gifting will be allowed later — the owner calls
    // it work in progress, not live — so for now the in-game name
    // on the order is who receives the rank.
    const MAX_PER_RANK = 1;

    function changeQty(name, delta) {
      const qty = (cart.get(name) || 0) + delta;
      if (qty <= 0) {
        cart.delete(name);
      } else if (qty > MAX_PER_RANK) {
        cart.set(name, MAX_PER_RANK);
        showError(
          name + " is already in your cart — one of each rank " +
          "per order, and repeat self-purchases can't be " +
          "fulfilled. Buying for a friend? Check out with their " +
          "exact in-game name instead."
        );
      } else {
        cart.set(name, qty);
      }
      renderCart();
    }

    document.querySelectorAll("[data-add]").forEach((button) => {
      button.addEventListener("click", () => {
        hideError();
        changeQty(button.getAttribute("data-add"), 1);
      });
    });

    // The amended canonical note format (decision 7 as amended
    // by D9, decisions batch 2): every line of the order carries
    // the SAME order code as its fifth, trailing segment, so a
    // combined order stays one payment with one note whose every
    // line quotes the order's code.
    function buildNotes(name) {
      const lines = [];
      for (const [product, qty] of cart) {
        const label = qty > 1 ? product + " x" + qty : product;
        lines.push(
          "GEAEXSMP | " + name + " | " + label + " | " +
          money(CATALOGUE[product] * qty) + " | " + orderCode
        );
      }
      return lines;
    }

    document.getElementById("reviewButton").addEventListener(
      "click",
      () => {
        hideError();

        if (cart.size === 0) {
          showError("Your cart is empty — add a rank first.");
          return;
        }

        const name = nameInput.value.trim();
        if (!name) {
          showError(
            "Enter your exact Minecraft username (Bedrock gamertags may contain spaces)."
          );
          return;
        }

        const nameProblem = validateField(name, "Your in-game name");
        if (nameProblem) {
          showError(nameProblem);
          return;
        }

        // D9 (decisions batch 2): the order code is generated
        // at review and frozen with it. It is generated BEFORE
        // the note-length check so the check covers the full
        // amended note, code included; if the check fails, the
        // code is discarded with the failed review.
        orderCode = generateOrderCode();

        if (buildNotes(name).some((line) => line.length > 200)) {
          orderCode = null;
          showError(
            "That name is too long to fit the payment note — check the exact in-game name."
          );
          return;
        }

        const items = [];
        for (const [product, qty] of cart) {
          items.push(qty > 1 ? product + " x" + qty : product);
        }

        reviewSummary.textContent =
          "For " + name + ": " +
          items.join(", ") + " — total " + money(cartTotalCents()) + ". " +
          "One payment, one note: send the total once, with the " +
          "note below.";

        orderCodeValue.textContent = orderCode;

        notePreview.textContent = buildNotes(name).join("\n");

        // Payment-friction fix: the pay button and the QR now
        // carry this review's frozen total in the link. The
        // review copy states only what is guaranteed: the
        // buyer confirms the amount and the $iiGeaex
        // destination inside Cash App before sending (F-P03).
        armPayAction(cartTotalCents());

        payPanel.hidden = true;
        reviewPanel.hidden = false;
        reviewPanel.querySelector("h2").focus({ preventScroll: false });
        reviewPanel.scrollIntoView({ block: "nearest" });
      }
    );

    // The note is copied from BOTH panels: the review, and the
    // pay panel the buyer lands on after opening Cash App —
    // before this fix the pay panel showed the note with no way
    // to copy it but selecting it by hand.
    wireCopyButton(
      document.getElementById("copyNoteButton"),
      copyResult,
      () => notePreview.textContent
    );
    wireCopyButton(
      document.getElementById("copyNoteButtonPay"),
      copyResultPay,
      () => notePreview.textContent
    );

    document.getElementById("backButton").addEventListener(
      "click",
      () => {
        reviewPanel.hidden = true;
      }
    );

    payButton.addEventListener(
      "click",
      () => {
        const name = nameInput.value.trim();
        paySummary.textContent =
          buildNotes(name).join("\n") +
          "\nTotal to send: " + money(cartTotalCents()) +
          " — to $iiGeaex in Cash App, with the note above.";

        // D9: the frozen order code is printed again in the pay
        // panel (FIX-PACK (d)).
        payOrderCodeValue.textContent = orderCode;

        // The same amount-carrying link, as a QR, for a buyer
        // who opened Cash App on a different device than the
        // one they are paying from.
        renderPayQr(
          payQrDone,
          payButton.getAttribute("href")
        );

        payPanel.hidden = false;
        payPanel.querySelector("h2").focus({ preventScroll: false });
        payPanel.scrollIntoView({ block: "nearest" });
      }
    );

    document.getElementById("resetButton").addEventListener(
      "click",
      () => {
        cart.clear();
        renderCart();
        payPanel.hidden = true;
        reviewPanel.hidden = true;
        hideError();
      }
    );

    renderCart();

  