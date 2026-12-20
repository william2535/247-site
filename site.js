// All journeys use normal links to static pages. JavaScript only enhances the menu.
(() => {
  const menu = document.querySelector("#main-menu");
  const toggle = document.querySelector(".menu-toggle");
  const mobile = matchMedia("(max-width: 700px)");
  const close = () => {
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
  document.querySelector(".navigation").addEventListener("keydown", (event) => {
    if (event.key === "Escape" && mobile.matches) {
      close();
      toggle.focus();
    }
  });
  // Close before leaving so browser Back restores a compact page, with normal scroll.
  menu
    .querySelectorAll("a")
    .forEach((link) => link.addEventListener("click", () => close()));
  const sync = () => {
    toggle.hidden = !mobile.matches;
    close();
  };
  mobile.addEventListener("change", sync);
  window.addEventListener("pageshow", sync);
  sync();
  document.documentElement.classList.add("js");
})();
