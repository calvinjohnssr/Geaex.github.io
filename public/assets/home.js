
    /*
     * Copy the server address. Falls back to a plain instruction when
     * the clipboard is unavailable; never navigates anywhere.
     */

    const copyButton =
      document.getElementById("copyAddress");

    const copyResult =
      document.getElementById("copyResult");

    const addressText =
      document.getElementById("serverAddress").textContent.trim();

    copyButton.addEventListener(
      "click",
      async () => {

        try {

          await navigator.clipboard.writeText(addressText);

          copyResult.textContent =
            "Copied: " + addressText;

        } catch (e) {

          copyResult.textContent =
            "Copy this address: " + addressText;

        }

      }
    );


    /*
     * Server status chip — driven by status.json on this site.
     * The chip only ever states what the snapshot actually says:
     * an unavailable or unchecked snapshot reads NOT VERIFIED, and
     * no state is ever claimed without a checked timestamp.
     */

    const statusText =
      document.getElementById("statusText");

    fetch("status.json")
      .then((r) => r.json())
      .then((s) => {

        if (!s || !s.checked_at_utc || s.status === "unavailable") {

          statusText.textContent =
            "SERVER STATUS NOT VERIFIED — LAST CHECKED: NOT YET CHECKED";

          return;
        }

        const when =
          new Date(s.checked_at_utc).toLocaleString();

        if (s.status === "online") {

          statusText.textContent =
            "SERVER ONLINE — LAST CHECKED " + when;

        } else if (s.status === "offline") {

          statusText.textContent =
            "SERVER OFFLINE — LAST CHECKED " + when;

        } else {

          statusText.textContent =
            "SERVER STATUS NOT VERIFIED";

        }

      })
      .catch(() => {

        statusText.textContent =
          "SERVER STATUS NOT VERIFIED";

      });

  