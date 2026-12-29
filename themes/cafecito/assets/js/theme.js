(() => {
  const button = document.querySelector(".theme-toggle");
  if (!button) return;
  const root = document.documentElement;
  const system = window.matchMedia("(prefers-color-scheme: dark)");
  const active = () => root.dataset.theme || (system.matches ? "dark" : "light");
  const render = () => {
    const dark = active() === "dark";
    button.querySelector("[data-theme-icon]").textContent = dark ? "☀" : "☾";
    button.querySelector("[data-theme-label]").textContent = dark ? "Light" : "Dark";
    button.setAttribute("aria-label", dark ? "Switch to light mode" : "Switch to dark mode");
  };
  button.hidden = false;
  render();
  button.addEventListener("click", () => {
    const next = active() === "dark" ? "light" : "dark";
    root.dataset.theme = next;
    try { localStorage.setItem("cafecito-theme", next); } catch (_) {}
    render();
  });
  system.addEventListener?.("change", render);
})();
