// Underline the current chapter in the top bar.
const links = [...document.querySelectorAll(".top .item > a")];
const chapters = [...document.querySelectorAll(".chapter")];
if (chapters.length) {
  const mark = () => {
    const y = innerHeight * 0.35;
    const now = chapters.find((c) => { const r = c.getBoundingClientRect(); return r.top <= y && r.bottom > y; });
    document.body.classList.toggle("past", !!now || scrollY > innerHeight);
    links.forEach((a) => now && a.classList.contains(now.id) ? a.setAttribute("aria-current", "true") : a.removeAttribute("aria-current"));
  };
  addEventListener("scroll", mark, { passive: true });
  mark();
} else {
  links.forEach((a) => document.body.classList.contains(a.className) && a.setAttribute("aria-current", "true"));
}

// Chapter menus. A mouse opens them by hovering (style.css) and clicks through to the chapter.
// A finger opens them by tapping the name, and the arrow button works for touch and keyboard.
const items = [...document.querySelectorAll(".top .item")];
let touch = false;
const show = (item, on) => {
  item.classList.toggle("shown", on);
  item.querySelector("button").setAttribute("aria-expanded", on);
};
const closeMenus = (but) => items.forEach((x) => x !== but && show(x, false));
addEventListener("pointerdown", (e) => {
  touch = e.pointerType === "touch";
  if (!e.target.closest(".top .item")) closeMenus();
});
items.forEach((item) => {
  const name = item.querySelector("a");
  const button = item.querySelector("button");
  const toggle = () => { closeMenus(item); show(item, !item.classList.contains("shown")); };
  button.addEventListener("click", toggle);
  name.addEventListener("click", (e) => {
    if (touch) { e.preventDefault(); toggle(); return; }
    item.classList.add("shut"); // the click went to the chapter, so get out of its way until the mouse comes back
  });
  item.addEventListener("pointerleave", (e) => {
    item.classList.remove("shut");
    if (e.pointerType === "mouse") show(item, false);
  });
  item.addEventListener("focusout", (e) => { if (e.relatedTarget && !item.contains(e.relatedTarget)) show(item, false); });
  item.querySelector(".menu").addEventListener("click", (e) => { if (e.target.closest("a")) show(item, false); });
  item.addEventListener("keydown", (e) => {
    touch = false;
    if (e.key !== "Escape" || !item.classList.contains("shown")) return;
    e.preventDefault(); // closes the menu instead of going home
    show(item, false);
    button.focus();
  });
});

// Escape goes to the root: the top of the home page, from anywhere on the site.
addEventListener("keydown", (e) => {
  if (e.key !== "Escape" || e.defaultPrevented) return;
  if (document.querySelector(".back")) { location.href = document.querySelector(".brand").href; return; }
  history.replaceState(null, "", location.pathname);
  scrollTo({ top: 0, behavior: "instant" });
});
