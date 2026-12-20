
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

        payPanel.hidden = true;
        reviewPanel.hidden = false;
        reviewPanel.querySelector("h2").focus({ preventScroll: false });
        reviewPanel.scrollIntoView({ block: "nearest" });
      }
    );

    document.getElementById("copyNoteButton").addEventListener(
      "click",
      async () => {
        const note = notePreview.textContent;
        try {
          await navigator.clipboard.writeText(note);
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
        const name = nameInput.value.trim();
        paySummary.textContent =
          buildNotes(name).join("\n") +
          "\nTotal to send: " + money(cartTotalCents()) +
          " — to $iiGeaex in Cash App, with the note above.";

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
        cart.clear();
        renderCart();
        payPanel.hidden = true;
        reviewPanel.hidden = true;
        hideError();
      }
    );

    renderCart();

  