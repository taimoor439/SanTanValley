
/* Dec 20: Living Water text lines, Areas We Serve map (pins, tooltips, cards, counters) */
{
  const d = document;
  const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const ease = t => 1 - Math.pow(1 - t, 4); // ease-out for counters

  function countUp(box) {
    box.querySelectorAll('[data-cnt]').forEach(el => {
      const to = +el.dataset.cnt;
      if (RM) { el.textContent = to; return; }
      const t0 = performance.now(), dur = 1600;
      const step = t => {
        const p = Math.min(1, (t - t0) / dur);
        el.textContent = Math.round(to * ease(p));
        if (p < 1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    });
  }

  const io = 'IntersectionObserver' in window ? new IntersectionObserver(es => {
    for (const en of es) if (en.isIntersecting) {
      en.target.classList.add('in');
      io.unobserve(en.target);
      if (en.target.classList.contains('am-stats')) countUp(en.target);
    }
  }, { rootMargin: '0px 0px -12% 0px', threshold: 0 }) : null;

  const watch = scope => {
    scope.querySelectorAll('.am-stats:not(.in) [data-cnt]').forEach(el => { if (!RM && io) el.textContent = '0'; });
    scope.querySelectorAll('.lw-text:not(.in),.am-mapwrap:not(.in),.am-stats:not(.in)').forEach(el => {
      if (io) io.observe(el); else { el.classList.add('in'); }
    });
  };
  watch(d);
  const prev = window.stvWatch;
  window.stvWatch = scope => { if (prev) prev(scope); watch(scope); };

  // Map: hover and keyboard focus show a card, highlight the matching area card
  d.querySelectorAll('.am-mapwrap').forEach(wrap => {
    const sec = wrap.closest('.am-sec'), svg = wrap.querySelector('.am-svg');
    const tipFor = id => wrap.querySelector('.am-tip[data-tip="' + id + '"]');
    const pinsFor = id => wrap.querySelectorAll('.am-pin[data-area="' + id + '"]');
    const cardsFor = id => sec.querySelectorAll('.am-card[data-area="' + id + '"]');
    let open = null;
    const hide = () => {
      if (!open) return;
      const t = tipFor(open);
      if (t) { t.classList.remove('show'); t.hidden = true; }
      pinsFor(open).forEach(p => p.classList.remove('on'));
      cardsFor(open).forEach(c => c.classList.remove('on'));
      open = null;
    };
    const show = (id, withTip) => {
      if (open === id) return;
      hide();
      open = id;
      pinsFor(id).forEach(p => p.classList.add('on'));
      cardsFor(id).forEach(c => c.classList.add('on'));
      const pin = pinsFor(id)[0], t = tipFor(id);
      if (!withTip || !pin || !t || matchMedia('(max-width: 860px)').matches) return;
      const r = svg.getBoundingClientRect(), w = wrap.getBoundingClientRect();
      const px = parseFloat(pin.style.getPropertyValue('--px')), py = parseFloat(pin.style.getPropertyValue('--py'));
      const x = r.left - w.left + px / 1000 * r.width, y = r.top - w.top + py / 1040 * r.height;
      t.style.left = Math.min(Math.max(x, 135), w.width - 135) + 'px';
      t.style.top = y + 'px';
      t.classList.toggle('below', y < 170);
      t.hidden = false;
      requestAnimationFrame(() => t.classList.add('show'));
    };
    wrap.querySelectorAll('.am-pin').forEach(p => {
      p.addEventListener('pointerenter', () => show(p.dataset.area, true));
      p.addEventListener('pointerleave', hide);
      p.addEventListener('focus', () => show(p.dataset.area, true));
      p.addEventListener('blur', hide);
    });
    sec.querySelectorAll('.am-card').forEach(c => {
      c.addEventListener('pointerenter', () => show(c.dataset.area, false));
      c.addEventListener('pointerleave', hide);
      c.addEventListener('focus', () => show(c.dataset.area, false));
      c.addEventListener('blur', hide);
    });
  });
}

/* Pause looping animations while their section is off screen; load GSAP only when the Living Water scene is near */
{
  const d = document;
  const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const els = d.querySelectorAll('[data-anim]');
  if (!('IntersectionObserver' in window)) { els.forEach(e => e.classList.remove('paused')); }
  else {
    const vis = new IntersectionObserver(es => { for (const en of es) en.target.classList.toggle('paused', !en.isIntersecting); }, { rootMargin: '150px 0px' });
    els.forEach(e => vis.observe(e));
    const load = el => {
      const srcs = (el.dataset.gsap || '').split(' ').filter(Boolean);
      delete el.dataset.gsap;
      let i = 0;
      const next = () => { if (i >= srcs.length) return; const s = d.createElement('script'); s.src = srcs[i++]; s.onload = next; d.head.appendChild(s); };
      next();
    };
    const near = new IntersectionObserver(es => { for (const en of es) if (en.isIntersecting) { near.unobserve(en.target); load(en.target); } }, { rootMargin: '700px 0px' });
    if (!RM) d.querySelectorAll('[data-gsap]').forEach(e => near.observe(e));
  }
}
