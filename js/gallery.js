/* Gallery: drifting preview rows (home) and filters + full-screen viewer (gallery page) */
(() => {
  'use strict';

  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- Home preview ---------- */
  const reels = document.getElementById('reels');
  if (reels) {
    if (!reduced) {
      // a second copy of each row makes the loop seamless
      reels.querySelectorAll('.reel__track').forEach((track) => {
        [...track.children].forEach((item) => {
          const copy = item.cloneNode(true);
          copy.setAttribute('aria-hidden', 'true');
          copy.querySelector('a').tabIndex = -1;
          track.append(copy);
        });
      });
    }
    const pause = document.getElementById('reels-pause');
    pause.addEventListener('click', () => {
      const paused = reels.classList.toggle('is-paused');
      pause.setAttribute('aria-pressed', paused);
      pause.textContent = paused ? 'Play photos' : 'Pause photos';
      pause.blur(); // otherwise focus alone would keep the rows still
    });
  }

  /* ---------- Gallery page ---------- */
  const grid = document.getElementById('shots');
  if (!grid) return;

  const shots = [...grid.querySelectorAll('.shot')];
  const filters = [...document.querySelectorAll('.filter')];
  const visible = () => shots.filter((s) => !s.hidden);

  filters.forEach((btn) => btn.addEventListener('click', () => {
    const apply = () => {
      filters.forEach((f) => {
        f.classList.toggle('is-on', f === btn);
        f.setAttribute('aria-pressed', f === btn);
      });
      shots.forEach((s) => { s.hidden = btn.dataset.filter !== 'all' && s.dataset.cat !== btn.dataset.filter; });
    };
    if (document.startViewTransition && !reduced) document.startViewTransition(apply);
    else apply();
  }));

  const viewer = document.getElementById('viewer');
  const image = document.getElementById('viewer-img');
  let index = 0;

  const show = (i) => {
    const list = visible();
    index = (i + list.length) % list.length;
    const source = list[index].querySelector('img');
    image.src = source.dataset.full || source.src;
    image.alt = source.alt;
    document.getElementById('viewer-cap').textContent = list[index].querySelector('span').textContent;
    document.getElementById('viewer-count').textContent = `${index + 1} / ${list.length}`;
  };

  grid.addEventListener('click', (e) => {
    const shot = e.target.closest('.shot');
    if (!shot) return;
    show(visible().indexOf(shot));
    viewer.showModal();
  });

  viewer.addEventListener('click', (e) => {
    const act = e.target.closest('[data-act]')?.dataset.act;
    if (act === 'prev') show(index - 1);
    else if (act === 'next') show(index + 1);
    else if (act === 'close' || e.target === viewer) viewer.close();
  });
  viewer.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowLeft') show(index - 1);
    if (e.key === 'ArrowRight') show(index + 1);
  });

  let startX = null;
  viewer.addEventListener('touchstart', (e) => { startX = e.touches[0].clientX; }, { passive: true });
  viewer.addEventListener('touchend', (e) => {
    if (startX === null) return;
    const dx = e.changedTouches[0].clientX - startX;
    if (Math.abs(dx) > 50) show(index + (dx < 0 ? 1 : -1));
    startX = null;
  });
})();
