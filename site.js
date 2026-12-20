// Native page navigation; the mobile action bar stays within reach while scrolling.
(() => {
  const root = document.documentElement;
  const navigation = document.querySelector(".navigation");
  const menu = document.querySelector("#main-menu");
  const toggle = document.querySelector(".menu-toggle");
  const backdrop = document.querySelector(".menu-backdrop");
  const mobile = matchMedia("(max-width: 700px)");
  const reducedMotion = matchMedia("(prefers-reduced-motion: reduce)");
  const glyph = toggle.querySelector(".menu-glyph");
  const links = [...menu.querySelectorAll("a")];
  let menuMotion = null;

  const clearMenuMotion = () => {
    if (!menuMotion) return;
    const motion = menuMotion;
    menuMotion = null;
    motion.animations.forEach(animation => animation.cancel());
    motion.layer.remove();
    toggle.classList.remove("menu-is-unfolding");
  };

  const unfoldMenu = (sources) => {
    if (!sources || sources.length !== links.length ||
        matchMedia("(prefers-reduced-motion: reduce)").matches || typeof menu.animate !== "function") return;
    const destinations = links.map(link => link.getBoundingClientRect());
    const layer = document.createElement("div");
    layer.className = "menu-flight";
    layer.setAttribute("aria-hidden", "true");
    const animations = [];
    const motion = { layer, animations };
    menuMotion = motion;
    toggle.classList.add("menu-is-unfolding");
    navigation.append(layer);
    const easing = "cubic-bezier(.18,.72,.22,1)";
    animations.push(menu.animate([{ opacity: .48 }, { opacity: 1 }], { duration: 245, easing }));
    links.forEach((link, index) => {
      const from = sources[index];
      const to = destinations[index];
      const track = document.createElement("i");
      track.style.cssText = `left:${from.left}px;top:${from.top}px;width:${from.width}px;height:${from.height}px`;
      layer.append(track);
      const end = `translate(${to.left - from.left}px,${to.bottom - from.top - 1}px) scaleX(${to.width / from.width})`;
      animations.push(track.animate([
        { transform: "translate(0, 0) scaleX(1)", opacity: 1 },
        { transform: end, opacity: .45, offset: .88 },
        { transform: end, opacity: 0 }
      ], { duration: 310, delay: index * 12, easing, fill: "both" }));
      animations.push(link.animate([
        { opacity: 0, transform: "translateY(6px)" },
        { opacity: 1, transform: "none" }
      ], { duration: 160, delay: 105 + index * 14, easing, fill: "backwards" }));
    });
    Promise.allSettled(animations.map(animation => animation.finished)).then(() => {
      if (menuMotion === motion) clearMenuMotion();
    });
  };
  const close = () => {
    clearMenuMotion();
    menu.classList.remove("is-open");
    toggle.setAttribute("aria-expanded", "false");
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
    const sources = glyph && !matchMedia("(prefers-reduced-motion: reduce)").matches
      ? [...glyph.children].map(line => line.getBoundingClientRect())
      : null;
    toggle.setAttribute("aria-expanded", "true");
    menu.classList.add("is-open");
    backdrop.hidden = false;
    unfoldMenu(sources);
  });
  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && mobile.matches && menu.classList.contains("is-open")) {
      event.preventDefault();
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
  window.addEventListener("resize", () => {
    clearMenuMotion();
    measureBar();
  });
  reducedMotion.addEventListener("change", clearMenuMotion);
  sync();
  if ("ResizeObserver" in window)
    new ResizeObserver(measureBar).observe(navigation);
})();
