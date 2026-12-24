// Demo panelu na landingu (statyczny HTML, dane fikcyjne). Formularze nic nie wysyłają (CSP strony: form-action
// 'none'): logowanie prowadzi do Przeglądu, zapis ustawień pokazuje ten sam komunikat co panel, akcje na zadaniach –
// wynik prośby do bota złożony z prawdziwych tekstów bota (dane strony w #demo-data, szablony w <template>).
// Okno potwierdzenia, walidację, motyw i menu obsługuje zwykły panel.js.
(function () {
  "use strict";
  var dataEl = document.getElementById("demo-data");
  var data = dataEl ? JSON.parse(dataEl.textContent) : {};
  var texts = data.texts || {};
  var nextId = data.next_request || 1;
  var reduced = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function esc(value) {
    return String(value).replace(/[&<>"]/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", "\"": "&quot;" }[c];
    });
  }
  function fill(pattern, values) {
    return String(pattern || "").replace(/\{(\w+)\}/g, function (all, name) {
      return Object.prototype.hasOwnProperty.call(values, name) ? values[name] : all;
    });
  }
  function fromHtml(text) {
    var box = document.createElement("div");
    box.innerHTML = String(text).trim();
    return box.firstElementChild;
  }
  function fromTemplate(id, values) {
    var tpl = document.getElementById(id);
    if (!tpl) { return null; }
    var text = tpl.innerHTML;
    Object.keys(values).forEach(function (key) { text = text.split(key).join(values[key]); });
    return fromHtml(text);
  }

  // --- komunikaty (jak powiadomienie po zapisie w panelu) --------------------------------------------
  var shown = null;
  function showToast(el) {
    if (!el) { return; }
    if (shown && shown.parentNode) { shown.parentNode.removeChild(shown); }
    (document.getElementById("main") || document.body).appendChild(el);
    shown = el;
    function hide() {
      el.classList.add("hide");
      window.setTimeout(function () { if (el.parentNode) { el.parentNode.removeChild(el); } }, 320);
    }
    var close = el.querySelector("[data-toast-close]");
    if (close) { close.addEventListener("click", hide); }
    var timer = window.setTimeout(hide, 7000);
    el.addEventListener("mouseenter", function () { window.clearTimeout(timer); });
    el.addEventListener("focusin", function () { window.clearTimeout(timer); });
  }
  function info(text) { showToast(fromTemplate("demo-toast-info", { "@@TEXT@@": esc(text) })); }
  function saved(action) {
    var markup = (data.saved || {})[action];
    if (markup) { showToast(fromHtml(markup)); } else { info(texts.nothing_saved); }
  }

  // --- wynik prośby do bota -------------------------------------------------------------------------
  function placeBox(box) {
    var old = document.querySelector("main section.card.request");
    if (old && old.parentNode) { old.parentNode.removeChild(old); }
    var head = document.querySelector("main .page-head") || document.querySelector("main h1");
    if (head && head.parentNode) { head.parentNode.insertBefore(box, head.nextSibling); }
    else { (document.getElementById("main") || document.body).prepend(box); }
    box.scrollIntoView({ block: "nearest", behavior: reduced ? "auto" : "smooth" });
  }
  function showRequest(kind, text, then) {
    var id = String(nextId);
    nextId += 1;
    var name = esc((data.kinds || {})[kind] || kind);
    var running = fromTemplate("demo-request-running", { "@@KIND@@": name, "@@ID@@": id });
    if (running) { placeBox(running); }
    window.setTimeout(function () {
      var done = fromTemplate("demo-request-done", { "@@KIND@@": name, "@@ID@@": id, "@@TEXT@@": esc(text) });
      if (done) {
        if (running && running.parentNode) { running.parentNode.replaceChild(done, running); } else { placeBox(done); }
      }
      if (then) { then(); }
    }, reduced ? 200 : 1100);
  }

  // --- akcje na zadaniach (te same teksty co komendy bota) --------------------------------------------
  function month(text) {
    var m = /^\s*(\d{1,2})\/(\d{4})\s*$/.exec(text || "");
    return m ? ("0" + m[1]).slice(-2) + "/" + m[2] : null;
  }
  function earlier(a, b) {
    var key = function (v) { return v.slice(3) + v.slice(0, 2); };
    return key(a) <= key(b) ? a : b;
  }
  function window2(text) {
    var parts = String(text || "").split(/[–—-]/);
    var start = month(parts[0]);
    var end = month(parts[parts.length - 1]);
    return start && end ? [start, end] : null;
  }
  function setStatus(status) {
    var badge = document.querySelector("main .ts");
    if (!badge || !data.status || !data.status[status]) { return; }
    badge.className = "ts ts-" + status;
    badge.textContent = data.status[status];
    if (status === "done") {
      badge.parentNode.querySelectorAll(".flag.overdue").forEach(function (flag) { flag.hidden = true; });
    }
  }
  function taskAction(form) {
    var get = function (name) {
      var el = form.querySelector("[name='" + name + "']");
      return el ? String(el.value || "").trim() : "";
    };
    var action = get("action");
    var key = get("key");
    var item = (data.items || {})[key] || { label: key, ref: key, due: "" };
    var reply = (data.replies || {})[action];
    if (!reply) { info(texts.nothing_saved); return; }
    var text;
    if (action === "accept") {
      var span = window2(get("window")) || (item.due ? [earlier(data.today, item.due), item.due] : null);
      if (!span) { return; }
      text = fill(reply, { item: item.label, name: get("person"), start: span[0], end: span[1] });
    } else {
      text = fill(reply, { item: item.label, ref: item.ref });
    }
    showRequest("task", text, function () {
      form.querySelectorAll("textarea, input[type=text]").forEach(function (el) { el.value = ""; });
      if (action === "accept") {
        var article = form.closest(".accept-item");
        if (article) { article.hidden = true; }
        var left = document.querySelectorAll(".accept-item:not([hidden])").length;
        var chip = document.querySelector("#h-accept .chip");
        if (chip) { chip.textContent = String(left); }
        var pill = document.querySelector("a[href='tasks-flag-accept.html'] .n"); // szybki filtr „Do akceptacji”
        if (pill) { pill.textContent = String(left); }
        var section = article && article.closest("section");
        if (section && !left) { section.hidden = true; }
      } else {
        setStatus({ done: "done", in_progress: "in_progress", blocked: "blocked", unblock: "in_progress" }[action]);
      }
    });
  }

  // --- filtry zadań: gotowe widoki (po jednym filtrze) i szukanie na stronie ---------------------------
  function applySearch(q) {
    var wanted = String(q || "").trim().toLowerCase();
    var rows = document.querySelectorAll("table.list tbody tr");
    var count = 0;
    rows.forEach(function (row) {
      var link = row.querySelector("a[href^='task-']");
      var hay = (row.querySelector(".task-title") || row).textContent.toLowerCase() + " " +
        (link ? link.getAttribute("href").toLowerCase() : "");
      var match = !wanted || hay.indexOf(wanted) >= 0;
      row.hidden = !match;
      count += match ? 1 : 0;
    });
    var counter = document.querySelector("#h-list") && document.querySelector("#h-list").parentNode.querySelector(".dim");
    if (counter) { counter.textContent = counter.textContent.replace(/^\d+/, String(count)); }
  }
  function goFilter(field, value, q) {
    var key = value ? field + "=" + value : "";
    var target = (data.filters || {})[key];
    if (!target) { info(texts.one_filter); return; }
    window.location.href = target + (q ? "#q=" + encodeURIComponent(q) : "");
  }
  var filters = document.querySelector("form[data-demo-filters]");
  if (filters) {
    var search = filters.querySelector("[name=q]");
    filters.querySelectorAll("select").forEach(function (select) {
      select.addEventListener("change", function () { goFilter(select.name, select.value, search ? search.value : ""); });
    });
    var fromHash = /(?:^|&)q=([^&]*)/.exec(window.location.hash.slice(1));
    if (fromHash && search) {
      search.value = decodeURIComponent(fromHash[1]);
      applySearch(search.value);
    }
  }

  // --- wygląd: wybrana ikona zostaje w tej przeglądarce i jest na wszystkich stronach demo ---------------
  // (na początku każdej strony ustawia ją demo-head.js; podgląd po kliknięciu robi zwykły panel.js)
  var look = document.querySelector("form[data-look]");
  if (look) {
    var current = look.querySelector("input[name=icon][value='" + document.documentElement.getAttribute("data-icon") + "']");
    var file = look.querySelector("[data-look-file]");
    var asked = /[?&]icon=([a-z]+)/.exec(window.location.search); // link ze strony produktu: ta ikona już zaznaczona
    var wanted = asked && look.querySelector("input[name=icon][value='" + asked[1] + "']");
    if (current && !current.checked) {
      current.checked = true; // bez zdarzenia „change” – to nie jest niezapisana zmiana
      if (file) { file.href = file.href.replace(/awatar-[a-z]+\.png/, "awatar-" + current.value + ".png"); }
    }
    if (wanted && !wanted.checked) { wanted.click(); }
  }
  function saveLook(form) {
    var chosen = form.querySelector("input[name=icon]:checked");
    try { window.localStorage.setItem("mdk-demo-icon", chosen.value); } catch (e) { /* tylko na tej stronie */ }
    var onDiscord = form.querySelector("input[name=discord]");
    if (onDiscord && onDiscord.checked) {
      showRequest("avatar", data.avatar, function () { onDiscord.checked = false; });
    }
  }

  // --- przechwycenie formularzy ---------------------------------------------------------------------
  function handle(form) {
    var action = form.getAttribute("data-demo-action") || "";
    if (action === "/logowanie") {
      form.querySelectorAll("input[type=password]").forEach(function (el) { el.value = ""; }); // bez propozycji zapisu hasła
      window.location.href = "overview.html";
      return;
    }
    if (action === "/wyloguj") { window.location.href = "signed-out.html"; return; }
    if (form.hasAttribute("data-demo-filters")) {
      var q = form.querySelector("[name=q]");
      applySearch(q ? q.value : "");
      return;
    }
    if (action === "/zadania/akcja") { taskAction(form); return; }
    if ((data.saves || []).indexOf(action) >= 0) {
      if (action === "/wyglad") { saveLook(form); }
      saved(action);
      var note = form.querySelector(".dirty-note");
      if (note) { note.hidden = true; }
      return;
    }
    info(texts.nothing_saved);
  }
  document.addEventListener("submit", function (event) {
    if (event.defaultPrevented) { return; } // otwarte okno potwierdzenia panelu – wrócimy po „OK”
    event.preventDefault();
    handle(event.target);
  });
  document.addEventListener("click", function (event) {
    var link = event.target.closest ? event.target.closest("a[data-demo-off]") : null;
    if (!link) { return; }
    event.preventDefault();
    info(link.getAttribute("data-demo-off") === "external" ? texts.external : texts.unavailable);
  });

  // --- zrzuty ekranu: ?shot=accept otwiera okno potwierdzenia akceptacji ----------------------------------
  var shot = /[?&]shot=([^&]*)/.exec(window.location.search);
  if (shot && shot[1] === "accept") {
    var form = document.querySelector(".accept-item form");
    var person = form && form.querySelector("select[name=person]");
    if (person) {
      person.value = person.options[1] ? person.options[1].value : "";
      window.setTimeout(function () { if (form.requestSubmit) { form.requestSubmit(); } }, 50);
    }
  }
})();
