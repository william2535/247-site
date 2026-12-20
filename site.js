// Native page navigation; the mobile action bar stays within reach while scrolling.
(() => {
  const root = document.documentElement;
  const navigation = document.querySelector(".navigation");
  const menu = document.querySelector("#main-menu");
  const toggle = document.querySelector(".menu-toggle");
  const backdrop = document.querySelector(".menu-backdrop");
  const mobile = matchMedia("(max-width: 700px)");
  const close = () => {
    menu.classList.remove("is-open");
    toggle.setAttribute("aria-expanded", "false");
    toggle.querySelector("span").textContent = "+";
    backdrop.hidden = true;
  };
  const measureBar = () => {
    if (mobile.matches)
      root.style.setProperty(
        "--dock-height",
        `${navigation.getBoundingClientRect().height}px`,
      );
    else root.style.removeProperty("--dock-height");
  };
  toggle.addEventListener("click", () => {
    const open = toggle.getAttribute("aria-expanded") !== "true";
    if (!open) {
      close();
      return;
    }
    toggle.setAttribute("aria-expanded", "true");
    toggle.querySelector("span").textContent = "−";
    menu.classList.add("is-open");
    backdrop.hidden = false;
  });
  navigation.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && mobile.matches) {
      close();
      toggle.focus({ preventScroll: true });
    }
  });
  backdrop.addEventListener("click", () => {
    close();
    toggle.focus({ preventScroll: true });
  });
  // A disclosure, not a modal: tabbing into the page closes the sheet naturally.
  document.addEventListener("focusin", (event) => {
    if (mobile.matches && !navigation.contains(event.target)) close();
  });
  menu
    .querySelectorAll("a")
    .forEach((link) => link.addEventListener("click", close));
  const sync = () => {
    if (!mobile.matches && document.activeElement === toggle)
      menu.querySelector("a").focus({ preventScroll: true });
    toggle.hidden = !mobile.matches;
    close();
    measureBar();
  };
  root.classList.add("js");
  mobile.addEventListener("change", sync);
  window.addEventListener("pageshow", sync);
  window.addEventListener("resize", measureBar);
  sync();
  if ("ResizeObserver" in window)
    new ResizeObserver(measureBar).observe(navigation);
})();
