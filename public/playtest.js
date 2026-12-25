// The temporary HTTPS address rotates. The authenticated game always supplies the current link.
(() => {
  'use strict';
  const address = document.getElementById('trial-address').textContent.trim();
  const copy = document.getElementById('trial-copy');
  const result = document.getElementById('trial-result');
  copy.hidden = false;
  copy.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(address);
      result.textContent = 'Copied. Paste into Java Direct Connection.';
    } catch {
      result.textContent = 'Select and copy the test address above.';
    }
  });
})();
