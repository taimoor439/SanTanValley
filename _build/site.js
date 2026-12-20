{
  const d = document, root = d.documentElement;
  root.classList.add('js');

  // Scroll progress bar and header shadow
  const bar = d.querySelector('.progress'), top = d.querySelector('.top');
  const onScroll = () => {
    const h = d.documentElement.scrollHeight - innerHeight;
    if (bar) bar.style.transform = "scaleX(" + (h > 0 ? scrollY / h : 0) + ")";
    if (top) top.classList.toggle('scrolled', scrollY > 10);
  };
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  // Mobile drawer
  const drawer = d.querySelector('.drawer');
  const setDrawer = open => {
    if (!drawer) return;
    drawer.classList.toggle('open', open);
    drawer.setAttribute('aria-hidden', open ? 'false' : 'true');
    d.querySelectorAll('.burger').forEach(b => b.setAttribute('aria-expanded', open ? 'true' : 'false'));
    d.body.style.overflow = open ? 'hidden' : '';
  };
  d.addEventListener('click', e => {
    if (e.target.closest('.burger')) { setDrawer(true); return; }
    if (e.target.closest('.drawer .close') || e.target.closest('.drawer .scrim') || e.target.closest('.drawer .panel a')) setDrawer(false);
    for (const dd of d.querySelectorAll('details.drop[open]')) if (!dd.contains(e.target) || e.target.closest('.dd a')) dd.open = false;
  });
  addEventListener('keydown', e => { if (e.key === 'Escape') { setDrawer(false); d.querySelectorAll('details.drop[open]').forEach(x => x.open = false); } });

  // Reveal on scroll
  const io = 'IntersectionObserver' in window ? new IntersectionObserver(es => {
    for (const en of es) if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); count(en.target); }
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0 }) : null;
  const watch = scope => scope.querySelectorAll('.rv:not(.in),.stagger:not(.in)').forEach(el => io ? io.observe(el) : el.classList.add('in'));
  window.stvWatch = watch;
  watch(d);

  // Animated counters: <b data-count="15" data-to="18" data-suffix=" gpg">
  function count(scope) {
    scope.querySelectorAll('[data-count]').forEach(el => {
      if (el.dataset.done) return; el.dataset.done = 1;
      const a = +el.dataset.count, b = el.dataset.to ? +el.dataset.to : null, pre = el.dataset.prefix || '', suf = el.dataset.suffix || '';
      if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
      const t0 = performance.now(), dur = 1300;
      const step = t => {
        const p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 3);
        el.textContent = pre + Math.round(a * e) + (b !== null ? '\u2013' + Math.round(b * e) : '') + suf;
        if (p < 1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    });
  }

  // Table cell labels for stacked phone tables
  d.querySelectorAll('table.stack').forEach(t => {
    const heads = [...t.rows[0].cells].map(c => c.textContent);
    [...t.rows].slice(1).forEach(r => [...r.cells].forEach((c, i) => c.dataset.l = heads[i] || ''));
  });

  // Gentle tilt on service cards (pointer devices only)
  if (matchMedia('(hover: hover) and (pointer: fine)').matches && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    d.addEventListener('pointermove', e => {
      const c = e.target.closest('.scard');
      d.querySelectorAll('.scard[data-tilt]').forEach(x => { if (x !== c) { x.style.transform = ''; delete x.dataset.tilt; } });
      if (!c) return;
      const r = c.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
      c.dataset.tilt = 1;
      c.style.transform = `translateY(-6px) perspective(900px) rotateX(${(-y * 4).toFixed(2)}deg) rotateY(${(x * 5).toFixed(2)}deg)`;
    });
  }

  // Lead forms: send to contact.php on the live site; the preview shows a demo message
  d.querySelectorAll('form.lead-form').forEach(f => {
    f.addEventListener('submit', async e => {
      e.preventDefault();
      const msg = f.querySelector('.form-msg');
      const show = (cls, text) => { msg.className = 'form-msg ' + cls; msg.textContent = text; };
      if (!f.checkValidity()) { f.reportValidity(); return; }
      if (window.STV_PREVIEW) { show('ok', 'Preview only: on the live site this form sends your details to the team. For help now, call ' + f.dataset.phone + '.'); return; }
      const btn = f.querySelector('button[type=submit]'); btn.disabled = true;
      try {
        const res = await fetch(f.action, { method: 'POST', body: new FormData(f), headers: { 'Accept': 'application/json' } });
        const data = await res.json().catch(() => ({}));
        if (res.ok && data.ok) { show('ok', 'Thank you. Your request was sent and someone will call you back shortly. If water is still coming in, call ' + f.dataset.phone + ' now.'); f.reset(); }
        else show('err', (data && data.error) || 'Sorry, the form could not be sent. Please call ' + f.dataset.phone + '.');
      } catch (err) { show('err', 'Sorry, the form could not be sent. Please call ' + f.dataset.phone + '.'); }
      btn.disabled = false;
    });
  });
}
