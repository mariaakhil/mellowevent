/* About: scroll reveal, word-by-word statement, row highlight on touch screens */
(() => {
  'use strict';

  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  /* ---------- Reveal ---------- */
  const items = [...document.querySelectorAll('.rise')];
  items.forEach((el) => el.classList.add('is-hidden'));
  const reveal = new IntersectionObserver((entries) => {
    entries.filter((e) => e.isIntersecting).forEach(({ target }) => {
      target.classList.add('is-shown');
      target.classList.remove('is-hidden');
      reveal.unobserve(target);
    });
  }, { threshold: 0.12 });
  items.forEach((el) => reveal.observe(el));

  /* ---------- Statement lights up as you scroll ---------- */
  const statement = document.getElementById('statement');
  if (statement) {
    statement.innerHTML = statement.textContent.trim().split(/\s+/)
      .map((w) => `<span class="word">${w}</span>`).join(' ');
  }
  const words = [...document.querySelectorAll('#statement .word')];

  /* ---------- Without a mouse, fill the row in the middle of the screen ---------- */
  const noHover = matchMedia('(hover: none)');
  const rows = [...document.querySelectorAll('.reason')];

  let queued = false;
  const update = () => {
    queued = false;
    const top = statement ? statement.getBoundingClientRect().top : 0;
    const lit = ((innerHeight * 0.9 - top) / (innerHeight * 0.4)) * words.length;
    words.forEach((w, i) => w.classList.toggle('is-lit', i < lit));
    rows.forEach((row) => {
      const r = row.getBoundingClientRect();
      row.classList.toggle('is-focus', noHover.matches && r.top < innerHeight / 2 && r.bottom > innerHeight / 2);
    });
  };
  const queue = () => {
    if (!queued) { queued = true; requestAnimationFrame(update); }
  };
  addEventListener('scroll', queue, { passive: true });
  addEventListener('resize', queue);
  update();
})();
