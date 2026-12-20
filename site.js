(() => {
  const root = document.documentElement;
  const styles = {
    daylight: "#fafaf7",
    midnight: "#000000",
    signal: "#151613",
  };
  const picks = [...document.querySelectorAll("[data-pick]")];
  const applyStyle = (key) => {
    if (!Object.hasOwn(styles, key)) key = "daylight";
    root.dataset.style = key;
    document.querySelector('meta[name="theme-color"]').content = styles[key];
    picks.forEach((link) => {
      if (link.dataset.pick === key) link.setAttribute("aria-current", "true");
      else link.removeAttribute("aria-current");
      const url = new URL(location.href);
      url.searchParams.set("style", link.dataset.pick);
      link.href = url.href;
    });
  };
  applyStyle(new URL(location.href).searchParams.get("style"));
  picks.forEach((link) =>
    link.addEventListener("click", (event) => {
      // Keep normal link behaviour for new tabs and sharing.
      if (
        event.ctrlKey ||
        event.metaKey ||
        event.shiftKey ||
        event.altKey ||
        event.button
      )
        return;
      event.preventDefault();
      const url = new URL(location.href);
      url.searchParams.set("style", link.dataset.pick);
      history.replaceState(null, "", url);
      applyStyle(link.dataset.pick);
      document.querySelector("#style-status").textContent =
        `${link.textContent} style selected.`;
    }),
  );
  window.addEventListener("popstate", () =>
    applyStyle(new URL(location.href).searchParams.get("style")),
  );

  const menu = document.querySelector("#main-menu");
  const toggle = document.querySelector(".menu-toggle");
  const mobile = matchMedia("(max-width: 700px)");
  const closeMenu = () => {
    menu.classList.remove("is-open");
    toggle.setAttribute("aria-expanded", "false");
    toggle.querySelector("span").textContent = "+";
  };
  toggle.addEventListener("click", () => {
    const open = toggle.getAttribute("aria-expanded") !== "true";
    toggle.setAttribute("aria-expanded", String(open));
    toggle.querySelector("span").textContent = open ? "−" : "+";
    menu.classList.toggle("is-open", open);
  });
  menu.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && mobile.matches) {
      closeMenu();
      toggle.focus();
    }
  });
  toggle.addEventListener("keydown", (event) => {
    if (event.key === "Escape") closeMenu();
  });
  menu.querySelectorAll("a").forEach((link) =>
    link.addEventListener("click", () => {
      if (!mobile.matches) return;
      closeMenu();
      const target = document.querySelector(link.hash);
      // Move keyboard focus to the selected section without a second scroll.
      if (target) {
        target.setAttribute("tabindex", "-1");
        target.focus({ preventScroll: true });
      }
    }),
  );
  const syncMenu = () => {
    toggle.hidden = !mobile.matches;
    closeMenu();
  };
  mobile.addEventListener("change", syncMenu);
  syncMenu();
  root.classList.add("js");

  // Content is always visible. Motion is a one-time enhancement, never a gate.
  const reduced = matchMedia("(prefers-reduced-motion: reduce)");
  let observer;
  const syncMotion = () => {
    observer?.disconnect();
    if (reduced.matches || !("IntersectionObserver" in window)) return;
    observer = new IntersectionObserver(
      (entries) =>
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-revealed");
            observer.unobserve(entry.target);
          }
        }),
      { threshold: 0.08 },
    );
    document
      .querySelectorAll(".reveal:not(.is-revealed)")
      .forEach((el) => observer.observe(el));
  };
  reduced.addEventListener("change", syncMotion);
  syncMotion();
})();
