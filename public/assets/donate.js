
    /*
     * GEAEXSMP donations — owner-approved live manual flow
     * (Austin decisions 1, 7, 8, 9, 10, Dec 20, 2026).
     *
     * The only payment destination is the owner's Cash App,
     * https://cash.app/$iiGeaex, opened in a new tab from the
     * review step. Opening Cash App is not a payment; fulfillment
     * is manual and no timeframe is promised. No automated
     * payment verification exists or is represented.
     *
     * The payment note uses the APPROVED format, as amended by
     * D9 (Austin decisions batch 2, Dec 20, 2026;
     * AUSTIN-DECISIONS-2.md; FIX-PACK (d) Variant A):
     * GEAEXSMP | <exact in-game name> | Donation | <amount> |
     * <order code GX-XXXXXX>
     * The order code is generated when the note first becomes
     * complete, frozen with the review, and regenerated whenever
     * the name or amount changes (any edit already invalidates
     * the review).
     *
     * The BNC question and its Discord field were removed by
     * owner decision 10; this page collects no Discord username.
     *
     * Payment-friction fixes (Calvin's order, Dec 20, 2026 —
     * "fix the problems so anyone can pay easily"): a custom
     * amount field joins the preset chips; at review, the pay
     * button's link gains the frozen amount as its amount
     * segment, so Cash App opens with the exact amount already
     * filled in (the payer can still change it there; a link
     * cannot carry the note, so the copy step stays). The same
     * link is rendered as a QR code for desktop buyers paying
     * by phone. The static href in the page remains the bare
     * approved destination — the amount is appended by this
     * script, at review, from the frozen amount only, and any
     * edit that invalidates the review resets it.
     */

    const minecraftInput =
      document.getElementById("minecraftName");

    const notePreview =
      document.getElementById("notePreview");

    const errorMessage =
      document.getElementById("errorMessage");

    const reviewPanel =
      document.getElementById("reviewPanel");

    const reviewSummary =
      document.getElementById("reviewSummary");

    const reviewNote =
      document.getElementById("reviewNote");

    const orderCodeValue =
      document.getElementById("orderCodeValue");

    const payPanel =
      document.getElementById("payPanel");

    const payOrderCodeValue =
      document.getElementById("payOrderCodeValue");

    const paySummary =
      document.getElementById("paySummary");

    const copyResult =
      document.getElementById("copyResult");

    const amountButtons =
      document.querySelectorAll(".donation-button");

    const customAmountInput =
      document.getElementById("customAmount");

    const payButton =
      document.getElementById("payButton");

    const payQr =
      document.getElementById("payQr");

    const payQrAmount =
      document.getElementById("payQrAmount");

    const payQrDone =
      document.getElementById("payQrDone");

    const copyResultPay =
      document.getElementById("copyResultPay");

    // The chosen amount, in cents: a preset chip, or the
    // custom field when it holds a valid amount. Whichever the
    // buyer touched last is the one that counts.
    let selectedCents = null;


    // D9 order code (Austin decisions batch 2, FIX-PACK (d)
    // Variant A): "GX-" + 6 characters from a 31-character
    // unambiguous alphabet (no 0/O/1/I/L) — 3 characters from the
    // current time in base-31 plus 3 from Math.random(). One
    // code per donation: generated when the note first becomes
    // complete, frozen with the review; any edit to the name or
    // amount clears it, so the re-review carries a fresh code.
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

    function ensureOrderCode() {
      if (!orderCode) {
        orderCode = generateOrderCode();
      }
      return orderCode;
    }


    // The note's amount, in the established style: whole
    // dollars stay whole ("$25"), a custom amount with cents
    // keeps them ("$12.50").
    function formatAmount(cents) {
      return cents % 100 === 0
        ? "$" + String(cents / 100)
        : "$" + (cents / 100).toFixed(2);
    }


    // The approved payment destination, as a single literal.
    // The amount segment is appended to it at runtime, never
    // written out in this file, so the only destination this
    // script can produce is the owner's cashtag with an amount.
    const CASH_APP_BASE = "https://cash.app/$iiGeaex";


    // Amount segment for the payment link: whole dollars stay
    // whole ("25"), anything else carries its cents ("12.50").
    function cashAmount(cents) {
      return cents % 100 === 0
        ? String(cents / 100)
        : (cents / 100).toFixed(2);
    }


    function cashLink(cents) {
      return CASH_APP_BASE + "/" + cashAmount(cents);
    }


    // Point the pay button at the frozen amount and draw the
    // matching QR. Called at review, with the reviewed amount —
    // the link and the code can never name a different amount
    // than the note the buyer reviewed.
    function armPayAction() {
      const link = cashLink(selectedCents);
      payButton.setAttribute("href", link);
      payButton.textContent =
        "Pay " + formatAmount(selectedCents) + " with Cash App";
      renderPayQr(payQr, link);
      payQrAmount.textContent =
        "Scan to pay " + formatAmount(selectedCents) +
        " — the amount is filled in for you.";
    }


    // Back to the bare approved destination and the plain
    // label. Runs whenever a review is invalidated, so a stale
    // amount never survives an edit.
    function resetPayAction() {
      payButton.setAttribute("href", CASH_APP_BASE);
      payButton.textContent = "Pay with Cash App";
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
        const quiet = 2;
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
          'for the payment link, amount filled in"><rect width="' +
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


    function getDonationNote() {

      const minecraft =
        minecraftInput.value.trim();

      if (!minecraft || !selectedCents) {
        return null;
      }

      return (
        "GEAEXSMP | " + minecraft + " | Donation | " +
        formatAmount(selectedCents) + " | " + ensureOrderCode()
      );
    }


    function updateNote() {

      const minecraft =
        minecraftInput.value.trim();

      if (!minecraft) {

        notePreview.textContent =
          "Enter your Minecraft username above.";

        return;
      }

      if (!selectedCents) {

        notePreview.textContent =
          "Choose a donation amount to see your note.";

        return;
      }

      notePreview.textContent = getDonationNote();
    }


    // CG-R4-03 hardening (Dec 20, 2026): the payment note is a
    // delimiter-separated record, so an in-game name containing
    // the "|" delimiter or any control character would corrupt
    // it. Such input is rejected, never silently stripped —
    // legitimate Bedrock spaces are preserved exactly.
    function validateField(value, label) {

      if (/[|\u0000-\u001F\u007F]/.test(value)) {

        return label + " cannot contain the | character or control " +
          "characters. Spaces are fine — enter it exactly as it " +
          "appears in game.";

      }

      return null;

    }


    function showError(message) {

      errorMessage.textContent = message;

      errorMessage.style.display = "block";

    }


    function hideError() {

      errorMessage.style.display = "none";

    }


    minecraftInput.addEventListener(
      "input",
      () => {

        hideError();

        // CG-R4-03: editing the name after a review invalidates
        // the review — the note that is paid from must be exactly
        // the note that was reviewed. D9: the edit also clears
        // the frozen order code; the next note gets a fresh one.
        orderCode = null;
        reviewPanel.hidden = true;
        payPanel.hidden = true;
        resetPayAction();

        updateNote();

      }
    );


    function deselectChips() {
      amountButtons.forEach((other) => {
        other.classList.remove("selected");
        other.setAttribute("aria-pressed", "false");
      });
    }


    amountButtons.forEach((button) => {

      button.addEventListener(
        "click",
        () => {

          hideError();

          // D9: changing the amount clears the frozen order
          // code along with the review (see the name handler).
          orderCode = null;

          selectedCents =
            parseInt(button.getAttribute("data-amount"), 10) * 100;

          // Picking a chip overrides the custom field.
          customAmountInput.value = "";

          amountButtons.forEach((other) => {
            const active = other === button;
            other.classList.toggle("selected", active);
            other.setAttribute(
              "aria-pressed",
              active ? "true" : "false"
            );
          });

          reviewPanel.hidden = true;
          payPanel.hidden = true;
          resetPayAction();

          updateNote();

        }
      );

    });


    // Custom amount: any amount the buyer types, whole dollars
    // or with cents. A valid entry overrides the chips; an
    // empty or unreadable field simply means no amount chosen
    // yet, and Review says so.
    customAmountInput.addEventListener(
      "input",
      () => {

        hideError();

        // D9: any edit clears the frozen order code, exactly
        // like every other field on this page.
        orderCode = null;
        reviewPanel.hidden = true;
        payPanel.hidden = true;
        resetPayAction();

        const raw =
          customAmountInput.value.trim().replace(/^\$/, "");

        if (/^\d+(\.\d{1,2})?$/.test(raw)) {
          const cents = Math.round(parseFloat(raw) * 100);
          selectedCents = cents > 0 ? cents : null;
          if (selectedCents) {
            deselectChips();
          }
        } else {
          selectedCents = null;
        }

        updateNote();

      }
    );


    document.getElementById("reviewButton").addEventListener(
      "click",
      () => {

        hideError();

        const minecraft =
          minecraftInput.value.trim();

        if (!minecraft) {

          showError(
            "Enter your exact Minecraft username (Bedrock gamertags may contain spaces)."
          );

          return;
        }

        if (!selectedCents) {

          showError(
            "Choose a donation amount, or type a custom amount."
          );

          return;
        }

        const nameProblem = validateField(minecraft, "Your in-game name");

        if (nameProblem) {

          showError(nameProblem);

          return;
        }

        if (getDonationNote().length > 200) {

          showError(
            "That name is too long to fit the payment note — check the exact in-game name."
          );

          return;
        }

        reviewSummary.textContent =
          "Donation of " + formatAmount(selectedCents) +
          " for " + minecraft + ".";

        reviewNote.textContent = getDonationNote();

        // Payment-friction fix: the pay button and the QR now
        // carry this review's frozen amount — one tap (or one
        // scan) opens Cash App with the amount already filled
        // in, so the amount is never retyped by hand.
        armPayAction();

        // D9: the frozen order code is shown with the review.
        orderCodeValue.textContent = orderCode;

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
      () => getDonationNote()
    );

    wireCopyButton(
      document.getElementById("copyNoteButtonPay"),
      copyResultPay,
      () => getDonationNote()
    );


    document.getElementById("backButton").addEventListener(
      "click",
      () => {

        reviewPanel.hidden = true;

      }
    );


    document.getElementById("payButton").addEventListener(
      "click",
      () => {

        paySummary.textContent =
          getDonationNote() +
          " — send this amount to $iiGeaex in Cash App, with the note above.";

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

        selectedCents = null;
        orderCode = null;

        customAmountInput.value = "";

        amountButtons.forEach((other) => {
          other.classList.remove("selected");
          other.setAttribute("aria-pressed", "false");
        });

        payPanel.hidden = true;
        reviewPanel.hidden = true;

        resetPayAction();

        hideError();

        updateNote();

      }
    );


    updateNote();

  