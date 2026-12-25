// The temporary HTTPS address rotates. The authenticated game always supplies the current link.
(() => {
  'use strict';
  const field = document.getElementById('trial-address');
  const address = field.textContent.trim();
  const copy = document.getElementById('trial-copy');
  const result = document.getElementById('trial-result');
  copy.hidden = false;
  copy.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(address);
      result.textContent = 'Copied. Paste into Java Direct Connection.';
    } catch {
      result.textContent = 'Select the address above and copy it manually.';
      const selection = window.getSelection();
      if (!selection) return;
      field.focus();
      const range = document.createRange();
      range.selectNodeContents(field);
      selection.removeAllRanges();
      selection.addRange(range);
      result.textContent = 'Address selected. Use Copy or press Ctrl+C (⌘C on Mac).';
    }
  });
})();
