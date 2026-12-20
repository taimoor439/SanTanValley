{
  // Label table cells so tables stack into readable rows on phones.
  for (const t of document.querySelectorAll('table.stack')) {
    const heads = [...t.rows[0].cells].map(c => c.textContent);
    for (const r of [...t.rows].slice(1)) [...r.cells].forEach((c, i) => c.dataset.l = heads[i] || '');
  }
  // Close the Services menu when clicking elsewhere.
  document.addEventListener('click', e => {
    for (const d of document.querySelectorAll('details.drop[open]')) if (!d.contains(e.target)) d.open = false;
  });
}
