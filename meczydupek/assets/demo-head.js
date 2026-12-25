// Demo panelu na landingu – przed pierwszym malowaniem strony (plik ładowany synchronicznie w <head>, po theme.js):
// motyw (na początku zawsze jasny; wybór w demo zostaje w „mdk-demo-theme”), motyw z adresu (?theme=light|dark – do
// zrzutów ekranu, bez zapisu wyboru), ikona wybrana w demo na ekranie „Wygląd”, tryb zrzutu (?shot=… – bez paska demo)
// i świeże daty: strony powstały na jeden stały dzień (data-today), a „dziś” ma być dniem odwiedzin.
(function () {
  "use strict";
  var root = document.documentElement;
  var written = document.currentScript.getAttribute("data-today");
  root.classList.add("demo");
  if (!root.getAttribute("data-theme")) { root.setAttribute("data-theme", "light"); }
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

  // --- daty ---------------------------------------------------------------------------------------------
  var DAY = 86400000;
  var DATE = /(?:(\d{2})\/(\d{2})–)?(\d{2})\/(\d{2})\/(\d{4})(?!\d)/g; // 18/12/2026 albo 14/12–18/12/2026
  var MONTH = /(^|[^\d\/])(\d{2})\/(\d{4})(?!\d)/g;

  function fromIso(iso) {
    var p = iso.split("-");
    return Date.UTC(Number(p[0]), Number(p[1]) - 1, Number(p[2]));
  }
  function two(n) { return (n < 10 ? "0" : "") + n; }
  function show(when, form) { // form: „d”, „m” i „Y” → dzień, miesiąc, rok
    var d = new Date(when);
    return form.replace("d", two(d.getUTCDate())).replace("m", two(d.getUTCMonth() + 1)).replace("Y", d.getUTCFullYear());
  }
  function visit() { // na ekranach jest 10:30, więc wcześnie rano „dziś” to jeszcze wczoraj – żadna data nie jest z przyszłości
    var asked = /[?&]day=(\d{4}-\d{2}-\d{2})(?:&|$)/.exec(window.location.search); // do testów
    if (asked) { return fromIso(asked[1]); }
    var now = new Date();
    var day = Date.UTC(now.getFullYear(), now.getMonth(), now.getDate());
    return now.getHours() * 60 + now.getMinutes() < 630 ? day - DAY : day;
  }
  var today = visit();
  var step = today - fromIso(written);

  function moveDates(text) {
    return text.replace(DATE, function (all, firstDay, firstMonth, day, month, year) {
      var out = show(Date.UTC(year, month - 1, day) + step, "d/m/Y");
      if (!firstDay) { return out; }
      return show(Date.UTC(firstMonth > month ? year - 1 : year, firstMonth - 1, firstDay) + step, "d/m") + "–" + out;
    });
  }
  function moveMonths(text) { // przykłady w polach, np. „01/2027–02/2027”
    return text.replace(MONTH, function (all, before, month, year) {
      return before + show(Date.UTC(year, month - 1, 15) + step, "m/Y");
    });
  }
  function month(iso) { return show(fromIso(iso) + step, "m/Y"); }

  function freshen(el) {
    var texts = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    var node = texts.nextNode();
    while (node) {
      if (node.data.indexOf("/") >= 0 && node.parentNode.nodeName !== "SCRIPT") {
        var fresh = moveDates(node.data);
        if (fresh !== node.data) { node.data = fresh; }
      }
      node = texts.nextNode();
    }
    el.querySelectorAll("[data-month]").forEach(function (span) { span.textContent = month(span.getAttribute("data-month")); });
    el.querySelectorAll("input[type=date][value]").forEach(function (input) {
      if (input.defaultValue) { input.defaultValue = show(fromIso(input.defaultValue) + step, "Y-m-d"); }
    });
    [["title", moveDates], ["aria-label", moveDates], ["data-confirm", moveDates],
     ["placeholder", moveMonths], ["data-error", moveMonths]].forEach(function (rule) {
      el.querySelectorAll("[" + rule[0] + "]").forEach(function (item) {
        var old = item.getAttribute(rule[0]);
        var fresh = rule[1](old);
        if (fresh !== old) { item.setAttribute(rule[0], fresh); }
      });
    });
    return el;
  }
  window.mdkDemo = { freshen: freshen, month: month, today: written };

  // Cała strona jest już wczytana, a panel.js i demo.js (defer) jeszcze nie ruszyły: zastaną gotową treść.
  root.classList.add("demo-wait");
  document.addEventListener("readystatechange", function once() {
    document.removeEventListener("readystatechange", once);
    try {
      var weekday = (new Date(today).getUTCDay() + 6) % 7; // 0 = poniedziałek
      document.querySelectorAll("template[data-day='" + weekday + "']").forEach(function (part) {
        var place = document.querySelector("[data-region='" + part.getAttribute("data-for") + "']");
        place.textContent = "";
        place.appendChild(document.importNode(part.content, true));
      });
      freshen(document.body);
    } finally {
      root.classList.remove("demo-wait");
    }
  });
})();
