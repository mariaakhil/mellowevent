/* Header: services panel, full-screen mobile menu, scroll effects */
(() => {
  'use strict';

  const header = document.getElementById('header');
  const menu = document.getElementById('menu');
  const burger = document.getElementById('burger');
  const sub = document.getElementById('has-sub');
  const subToggle = document.getElementById('sub-toggle');
  const links = [...menu.querySelectorAll('.link')];
  const desktop = matchMedia('(min-width: 1021px)');

  const setActive = (link) => links.forEach((l) => {
    l.classList.toggle('is-active', l === link);
    if (l === link) l.setAttribute('aria-current', 'page');
    else l.removeAttribute('aria-current');
  });

  /* ---------- Services panel ---------- */
  let closeTimer;
  const setSub = (open) => {
    clearTimeout(closeTimer);
    sub.classList.toggle('is-open', open);
    subToggle.setAttribute('aria-expanded', open);
    subToggle.setAttribute('aria-label', open ? 'Hide services' : 'Show services');
  };
  const byMouse = (e) => e.pointerType === 'mouse' && desktop.matches;
  sub.addEventListener('pointerenter', (e) => byMouse(e) && setSub(true));
  sub.addEventListener('pointerleave', (e) => {
    if (byMouse(e)) closeTimer = setTimeout(() => setSub(false), 180);
  });
  subToggle.addEventListener('click', () => setSub(!sub.classList.contains('is-open')));
  sub.addEventListener('focusout', (e) => {
    if (desktop.matches && !sub.contains(e.relatedTarget)) setSub(false);
  });

  /* ---------- Mobile menu ---------- */
  const setMenu = (open) => {
    menu.classList.toggle('is-open', open);
    document.body.classList.toggle('menu-open', open);
    burger.setAttribute('aria-expanded', open);
    burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    if (!open) setSub(false);
  };
  burger.addEventListener('click', () => setMenu(!menu.classList.contains('is-open')));

  menu.addEventListener('click', (e) => {
    const a = e.target.closest('a');
    if (!a) return;
    setActive(a.classList.contains('link') ? a : sub.querySelector('.link'));
    setMenu(false);
  });
  document.addEventListener('click', (e) => { if (!header.contains(e.target)) setMenu(false); });
  document.addEventListener('keydown', (e) => {
    if (e.key !== 'Escape') return;
    if (menu.classList.contains('is-open')) burger.focus();
    else if (sub.contains(document.activeElement)) subToggle.focus();
    setMenu(false);
  });
  desktop.addEventListener('change', () => setMenu(false));

  /* ---------- Highlight the menu link for the section on screen ---------- */
  const targets = links
    .map((link) => {
      const href = link.getAttribute('href');
      const id = link.dataset.section || (href.startsWith('#') ? href.slice(1) : '');
      return { link, section: id && document.getElementById(id) };
    })
    .filter((t) => t.section);
  let seen = targets[0];
  const spy = () => {
    let now = targets[0];
    targets.forEach((t) => { if (t.section.getBoundingClientRect().top <= innerHeight * 0.4) now = t; });
    if (now && now !== seen) { seen = now; setActive(now.link); }
  };

  /* ---------- Scroll: compact bar and gold progress line ---------- */
  let queued = false;
  const onScroll = () => {
    queued = false;
    const y = scrollY;
    spy();
    const max = document.documentElement.scrollHeight - innerHeight;
    header.style.setProperty('--p', max > 0 ? y / max : 0);
    // two thresholds stop the bar flickering at the boundary
    if (y > 80) header.classList.add('is-scrolled');
    else if (y < 20) header.classList.remove('is-scrolled');
  };
  /* ---------- Arriving from another page at a section (e.g. services.html#weddings) ----------
     Fonts loading late shift the text, so line the section up again once the page has settled,
     and only then switch smooth scrolling on. */
  let touched = false;
  ['wheel', 'touchstart', 'pointerdown', 'keydown'].forEach((type) => addEventListener(type, () => { touched = true; }, { once: true, passive: true }));
  const settle = () => document.fonts.ready.then(() => requestAnimationFrame(() => {
    const target = location.hash && document.getElementById(location.hash.slice(1));
    if (target && !touched) target.scrollIntoView();
    document.documentElement.classList.add('is-ready');
  }));
  if (document.readyState === 'complete') settle();
  else addEventListener('load', settle, { once: true });

  addEventListener('scroll', () => {
    if (!queued) { queued = true; requestAnimationFrame(onScroll); }
  }, { passive: true });
  onScroll();
})();
