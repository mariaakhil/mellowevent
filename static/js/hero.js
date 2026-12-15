/* Hero: photo showcase, count-up numbers, gold confetti */
(() => {
  'use strict';

  const hero = document.getElementById('home');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- Showcase (the tab's progress bar is the timer) ---------- */
  const show = document.getElementById('show');
  const slides = [...show.querySelectorAll('.slide')];
  const tabs = [...show.querySelectorAll('.tab')];
  const pause = document.getElementById('pause');
  const ribbon = hero.querySelector('.ribbon__track');
  let current = 0;
  let userPaused = false;
  let hovering = false;
  let focused = false;

  const sync = () => show.classList.toggle('is-paused', userPaused || hovering || focused);

  const go = (i) => {
    current = (i + slides.length) % slides.length;
    slides.forEach((s, n) => s.classList.toggle('is-on', n === current));
    tabs.forEach((t, n) => {
      t.classList.toggle('is-on', n === current);
      if (n === current) t.setAttribute('aria-current', 'true');
      else t.removeAttribute('aria-current');
    });
  };

  tabs.forEach((t, i) => t.addEventListener('click', () => go(i)));
  show.addEventListener('animationend', (e) => { if (e.animationName === 'fill') go(current + 1); });
  show.addEventListener('pointerenter', (e) => { hovering = e.pointerType === 'mouse'; sync(); });
  show.addEventListener('pointerleave', () => { hovering = false; sync(); });
  show.addEventListener('focusin', (e) => { focused = e.target.matches(':focus-visible') && e.target !== pause; sync(); });
  show.addEventListener('focusout', () => { focused = false; sync(); });
  pause.addEventListener('click', () => {
    userPaused = !userPaused;
    pause.setAttribute('aria-pressed', userPaused);
    pause.setAttribute('aria-label', userPaused ? 'Play slideshow' : 'Pause slideshow');
    sync();
  });

  // swipe on touch screens
  let startX = null;
  show.addEventListener('touchstart', (e) => { startX = e.touches[0].clientX; }, { passive: true });
  show.addEventListener('touchend', (e) => {
    if (startX === null) return;
    const dx = e.changedTouches[0].clientX - startX;
    if (Math.abs(dx) > 50) go(current + (dx < 0 ? 1 : -1));
    startX = null;
  });

  // duplicate the ribbon once so the loop has no gap
  const copy = ribbon.firstElementChild.cloneNode(true);
  copy.setAttribute('aria-hidden', 'true');
  ribbon.append(copy);

  if (reduced) return; // numbers and photos stay still

  /* ---------- Count up ---------- */
  hero.querySelectorAll('[data-count]').forEach((el) => {
    const end = Number(el.dataset.count);
    const start = performance.now() + 700;
    const tick = (now) => {
      const p = Math.min(1, Math.max(0, (now - start) / 1800));
      el.textContent = `${Math.round(end * (1 - (1 - p) ** 4)).toLocaleString('en-IN')}+`;
      if (p < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  });

  /* ---------- Gold confetti ---------- */
  const canvas = document.getElementById('confetti');
  const ctx = canvas.getContext('2d');
  const colours = ['#eeb71d', '#fbd306', '#fff3a8'];
  const pointer = { x: -999, y: -999 };
  let pieces = [];
  let w = 0;
  let h = 0;
  let frame = 0;
  let visible = true;

  const piece = (anywhere) => ({
    x: Math.random() * w,
    y: anywhere ? Math.random() * h : -10,
    size: 2 + Math.random() * 4,
    speed: 0.25 + Math.random() * 0.7,
    spin: Math.random() * Math.PI,
    turn: 0.01 + Math.random() * 0.03,
    push: 0,
    colour: colours[Math.floor(Math.random() * colours.length)],
    alpha: 0.25 + Math.random() * 0.6
  });

  const resize = () => {
    const ratio = Math.min(devicePixelRatio || 1, 2);
    w = canvas.clientWidth;
    h = canvas.clientHeight;
    canvas.width = w * ratio;
    canvas.height = h * ratio;
    ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
    pieces = Array.from({ length: Math.min(90, Math.round(w / 14)) }, () => piece(true));
  };

  const draw = () => {
    ctx.clearRect(0, 0, w, h);
    pieces.forEach((p, i) => {
      const dx = p.x - pointer.x;
      if (Math.hypot(dx, p.y - pointer.y) < 110) p.push += Math.sign(dx) * 0.35;
      p.push *= 0.93;
      p.spin += p.turn;
      p.x += Math.sin(p.spin) * 0.4 + p.push;
      p.y += p.speed;
      if (p.y > h + 10) pieces[i] = piece(false);
      ctx.save();
      ctx.translate(p.x, p.y);
      ctx.rotate(p.spin);
      ctx.globalAlpha = p.alpha;
      ctx.fillStyle = p.colour;
      ctx.fillRect(-p.size / 2, -p.size / 2, p.size, p.size * Math.abs(Math.cos(p.spin * 2)) + 1);
      ctx.restore();
    });
    frame = requestAnimationFrame(draw);
  };

  const run = () => {
    cancelAnimationFrame(frame);
    if (visible && !document.hidden) frame = requestAnimationFrame(draw);
  };

  new ResizeObserver(resize).observe(canvas);
  new IntersectionObserver(([entry]) => { visible = entry.isIntersecting; run(); }).observe(hero);
  document.addEventListener('visibilitychange', run);
  hero.addEventListener('pointermove', (e) => {
    const r = canvas.getBoundingClientRect();
    pointer.x = e.clientX - r.left;
    pointer.y = e.clientY - r.top;
  });
  hero.addEventListener('pointerleave', () => { pointer.x = pointer.y = -999; });
})();
