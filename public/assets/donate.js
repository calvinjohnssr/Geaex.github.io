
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
     * The payment note uses the APPROVED format:
     * GEAEXSMP | <exact in-game name> | Donation | <amount>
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

    const payPanel =
      document.getElementById("payPanel");

    const paySummary =
      document.getElementById("paySummary");

    const copyResult =
      document.getElementById("copyResult");

    const amountButtons =
      document.querySelectorAll(".donation-button");

    let selectedAmount = null;


    function getDonationNote() {

      const minecraft =
        minecraftInput.value.trim();

      if (!minecraft || !selectedAmount) {
        return null;
      }

      return (
        "GEAEXSMP | " + minecraft + " | Donation | $" +
        selectedAmount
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
        // the note that was reviewed.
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

        payPanel.hidden = false;
        payPanel.querySelector("h2").focus({ preventScroll: false });
        payPanel.scrollIntoView({ block: "nearest" });

      }
    );


    document.getElementById("resetButton").addEventListener(
      "click",
      () => {

        selectedAmount = null;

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

  