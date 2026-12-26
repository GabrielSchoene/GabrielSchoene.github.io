// Light or dark. The site follows the system setting; the button overrides it,
// and switching back to the system's own setting goes back to following it.
(() => {
  const AUTO = "screen and (prefers-color-scheme: dark)";
  const sheet = document.getElementById("dark"); // the dark styles; its media query decides when they apply
  const system = matchMedia("(prefers-color-scheme: dark)");
  const saved = () => { try { return localStorage.getItem("portfolio-theme"); } catch { return null; } };
  let choice = saved();
  const isDark = () => (choice ? choice === "dark" : system.matches);
  const apply = () => {
    sheet.media = !choice ? AUTO : choice === "dark" ? "screen" : "not all";
    const label = `Switch to ${isDark() ? "light" : "dark"} mode`;
    document.querySelectorAll(".theme").forEach((b) => { b.title = label; b.setAttribute("aria-label", label); });
  };
  const sync = () => { choice = saved(); apply(); };

  document.documentElement.classList.add("js"); // the button only shows when it can work
  apply(); // before the page paints, so there is no flash of the wrong theme
  addEventListener("DOMContentLoaded", apply); // now the button exists and can be labeled
  addEventListener("pageshow", sync); // a page restored by the back button may be out of date
  addEventListener("storage", sync); // changed in another tab
  system.addEventListener("change", apply);
  addEventListener("click", (e) => {
    if (!e.target.closest(".theme")) return;
    const want = isDark() ? "light" : "dark";
    choice = want === (system.matches ? "dark" : "light") ? null : want;
    try { choice ? localStorage.setItem("portfolio-theme", choice) : localStorage.removeItem("portfolio-theme"); } catch {}
    apply();
  });
})();
