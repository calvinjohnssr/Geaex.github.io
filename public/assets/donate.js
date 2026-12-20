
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

    let selectedAmount = null;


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


    function getDonationNote() {

      const minecraft =
        minecraftInput.value.trim();

      if (!minecraft || !selectedAmount) {
        return null;
      }

      return (
        "GEAEXSMP | " + minecraft + " | Donation | $" +
        selectedAmount + " | " + ensureOrderCode()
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

      if (!selectedAmount) {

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

        updateNote();

      }
    );


    amountButtons.forEach((button) => {

      button.addEventListener(
        "click",
        () => {

          hideError();

          // D9: changing the amount clears the frozen order
          // code along with the review (see the name handler).
          orderCode = null;

          selectedAmount =
            button.getAttribute("data-amount");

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

          updateNote();

        }
      );

    });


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

        if (!selectedAmount) {

          showError("Choose a donation amount.");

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
          "Donation of $" + selectedAmount + " for " + minecraft + ".";

        reviewNote.textContent = getDonationNote();

        // D9: the frozen order code is shown with the review.
        orderCodeValue.textContent = orderCode;

        payPanel.hidden = true;
        reviewPanel.hidden = false;
        reviewPanel.querySelector("h2").focus({ preventScroll: false });
        reviewPanel.scrollIntoView({ block: "nearest" });

      }
    );


    document.getElementById("copyNoteButton").addEventListener(
      "click",
      async () => {

        try {

          await navigator.clipboard.writeText(getDonationNote());

          copyResult.textContent =
            "Payment note copied. Paste it into Cash App exactly as shown.";

        } catch (e) {

          copyResult.textContent =
            "Copying did not work — select the note text above and copy it manually. The note must reach Cash App exactly as shown.";

        }

      }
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

        payPanel.hidden = false;
        payPanel.querySelector("h2").focus({ preventScroll: false });
        payPanel.scrollIntoView({ block: "nearest" });

      }
    );


    document.getElementById("resetButton").addEventListener(
      "click",
      () => {

        selectedAmount = null;
        orderCode = null;

        amountButtons.forEach((other) => {
          other.classList.remove("selected");
          other.setAttribute("aria-pressed", "false");
        });

        payPanel.hidden = true;
        reviewPanel.hidden = true;

        hideError();

        updateNote();

      }
    );


    updateNote();

  