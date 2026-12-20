(() => {
  const stars = document.querySelector('.home-award-stars');
  if (!stars || !('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const observer = new IntersectionObserver(entries => {
    if (!entries.some(entry => entry.isIntersecting)) return;
    stars.classList.add('has-shone');
    observer.disconnect();
  }, {threshold: .65});
  observer.observe(stars);
})();
