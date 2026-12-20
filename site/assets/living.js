/* Living Water advanced layer (GSAP + ScrollTrigger, self-hosted). Home page only. */
(() => {
  const g = window.gsap, ST = window.ScrollTrigger;
  if (!g || !ST || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  g.registerPlugin(ST);

  // The site's one shared easing, cubic-bezier(.22,1,.36,1), as a GSAP ease function
  const bez = (x1, y1, x2, y2) => {
    const cx = 3 * x1, bx = 3 * (x2 - x1) - cx, ax = 1 - cx - bx;
    const cy = 3 * y1, by = 3 * (y2 - y1) - cy, ay = 1 - cy - by;
    const sx = t => ((ax * t + bx) * t + cx) * t, sy = t => ((ay * t + by) * t + cy) * t;
    const dx = t => (3 * ax * t + 2 * bx) * t + cx;
    return x => {
      let t = x;
      for (let i = 0; i < 6; i++) { const e = sx(t) - x, dd = dx(t); if (Math.abs(e) < 1e-5 || Math.abs(dd) < 1e-6) break; t -= e / dd; }
      return sy(Math.min(1, Math.max(0, t)));
    };
  };
  const EASE = bez(.22, 1, .36, 1);

  document.querySelectorAll('.lw-sec').forEach(sec => {
    const bg = sec.querySelector('.lw-bg'), fg = sec.querySelector('.lw-fg');
    const glow = sec.querySelector('.lw-glow'), stage = sec.querySelector('.lw-stage'), tilt = sec.querySelector('.lw-tilt');
    const scroll = { trigger: sec, start: 'top bottom', end: 'bottom top', scrub: 0.6 };
    // Parallax: the background moves less than the pipes
    g.fromTo(bg, { y: -18 }, { y: 18, ease: 'none', scrollTrigger: scroll });
    g.fromTo(fg, { y: -38 }, { y: 38, ease: 'none', scrollTrigger: { ...scroll } });
    // Water glow brightens as the section reaches the middle of the screen
    g.fromTo(glow, { opacity: 0.25 }, { opacity: 1, ease: 'none', scrollTrigger: { trigger: sec, start: 'top 85%', end: 'center center', scrub: 0.6 } });
    // Mouse tilt on desktop, at most 6 degrees, eased back to flat on leave
    if (matchMedia('(hover: hover) and (pointer: fine)').matches) {
      const rx = g.quickTo(tilt, 'rotationX', { duration: 0.9, ease: EASE });
      const ry = g.quickTo(tilt, 'rotationY', { duration: 0.9, ease: EASE });
      stage.addEventListener('pointermove', e => {
        const r = stage.getBoundingClientRect();
        const x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
        ry(Math.max(-6, Math.min(6, x * 12)));
        rx(Math.max(-6, Math.min(6, -y * 12)));
      });
      stage.addEventListener('pointerleave', () => { rx(0); ry(0); });
    }
  });
  // In the one-file preview, pages are shown and hidden by hash: re-measure triggers after each switch
  addEventListener('hashchange', () => setTimeout(() => ST.refresh(), 80));
})();
