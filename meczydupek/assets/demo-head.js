// Demo panelu na landingu – przed pierwszym malowaniem strony (plik ładowany synchronicznie w <head>, po theme.js):
// motyw jak na stronie produktu (wybór z „gt-theme”, bez wyboru ciemny), motyw z adresu (?theme=light|dark – do zrzutów
// ekranu, bez zapisu wyboru), ikona wybrana w demo na ekranie „Wygląd” i tryb zrzutu (?shot=… – bez paska demo).
(function () {
  "use strict";
  var root = document.documentElement;
  root.classList.add("demo");
  if (!root.getAttribute("data-theme")) { root.setAttribute("data-theme", "dark"); }
  try {
    var mark = window.localStorage.getItem("mdk-demo-icon");
    if (/^(clock|bell|calendar|woodpecker)$/.test(mark || "")) {
      root.setAttribute("data-icon", mark);
      var fav = document.querySelector("link[rel=icon]");
      if (fav) { fav.href = fav.href.replace(/ikona-[a-z]+\.svg/, "ikona-" + mark + ".svg"); }
    }
  } catch (e) { /* bez localStorage – ikona domyślna */ }
  try {
    var params = new URLSearchParams(window.location.search);
    var theme = params.get("theme");
    if (theme === "light" || theme === "dark") { root.setAttribute("data-theme", theme); }
    var shot = params.get("shot");
    if (shot) { root.classList.add("demo-shot", "demo-shot-" + shot.replace(/[^a-z0-9-]/g, "")); }
  } catch (e) { /* bez URLSearchParams – zwykłe demo */ }
})();
