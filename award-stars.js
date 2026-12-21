(() => {
  if (!('IntersectionObserver' in window)) return;
  const targets = new Map();
  const stars = document.querySelector('.home-award-stars');
  const title = document.querySelector('#home-award-title');
  if (stars) targets.set(stars, {className: 'is-shining', visible: false});
  if (title) targets.set(title, {className: 'is-award-sweeping', visible: false});
  if (!targets.size) return;

  const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
  const update = () => {
    for (const [el, state] of targets) {
      el.classList.toggle(state.className, state.visible && !document.hidden && !reducedMotion.matches);
    }
  };
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) {
      targets.get(entry.target).visible = entry.intersectionRatio >= 0.6;
    }
    update();
  }, {threshold: [0, 0.6]});
  for (const el of targets.keys()) observer.observe(el);
  document.addEventListener('visibilitychange', update);
  if (reducedMotion.addEventListener) reducedMotion.addEventListener('change', update);
})();
