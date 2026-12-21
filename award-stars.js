(() => {
  const stars = document.querySelector('.home-award-stars');
  if (!stars || !('IntersectionObserver' in window)) return;
  const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
  let inView = false;
  const update = () => stars.classList.toggle('is-shining', inView && !document.hidden && !reducedMotion.matches);
  const observer = new IntersectionObserver(entries => {
    inView = entries.some(entry => entry.intersectionRatio >= 0.6);
    update();
  }, {threshold: [0, 0.6]});
  observer.observe(stars);
  document.addEventListener('visibilitychange', update);
  if (reducedMotion.addEventListener) reducedMotion.addEventListener('change', update);
})();
