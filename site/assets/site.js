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
