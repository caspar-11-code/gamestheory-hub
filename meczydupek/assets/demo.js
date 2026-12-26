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
    var box = document.createElement("template"); // nie <div>: ten gubi wiersze tabeli
    box.innerHTML = String(text).trim();
    return document.importNode(box.content, true).firstElementChild;
  }
  function fromTemplate(id, values) {
    var tpl = document.getElementById(id);
    if (!tpl) { return null; }
    var text = tpl.innerHTML;
    Object.keys(values).forEach(function (key) { text = text.split(key).join(values[key]); });
    return window.mdkDemo.freshen(fromHtml(text));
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
    var head = document.querySelector("main .page-head") || document.querySelector("main h1 + p.muted") || document.querySelector("main h1");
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
  function untilDue(due) { // bez okna: od dziś do terminu (tak samo liczy bot)
    return [due < window.mdkDemo.today ? due : window.mdkDemo.today, due].map(window.mdkDemo.month);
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
    document.querySelectorAll("[data-task-closed]").forEach(function (note) { note.hidden = true; }); // „już Gotowe” / „nieaktualne”
    if (status === "done" || status === "obsolete") {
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
      var span = window2(get("window")) || (item.due ? untilDue(item.due) : null);
      if (!span) { return; }
      text = fill(reply, { item: item.label, name: get("person"), start: span[0], end: span[1] });
    } else if (action === "reject") {
      text = fill(reply, { item: item.label });
      if (item.author) { text += " " + fill(data.replies.reject_notify, { name: item.author }); }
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
      } else if (action === "reject") {
        var card = form.closest("section.card"); // strona potwierdzenia: po odrzuceniu zostaje wynik i powrót do listy
        if (card) { card.hidden = true; }
        var back = document.querySelector("main a.back");
        if (back) { back.focus(); }
      } else {
        setStatus({ done: "done", in_progress: "in_progress", blocked: "blocked", unblock: "in_progress", obsolete: "obsolete" }[action]);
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

  // --- baza wiedzy: zmiany są tylko na tym ekranie, z pliku bierzemy nazwę i rozmiar; po odświeżeniu wracają przykłady --
  var docs = data.docs;
  var ORDER = ["new", "changed", "waiting", "unreadable", "empty", "indexed", "skipped"]; // jak w panelu: najpierw to, co czeka
  function plainName(name) { return name.normalize("NFC").toLowerCase(); }
  function docNames(state) {
    return Object.keys(docs.files).filter(function (name) { return !state || docs.files[name].state === state; });
  }
  function docRow(name) {
    return Array.prototype.filter.call(document.querySelectorAll("tr[data-doc]"), function (row) {
      return row.getAttribute("data-doc") === name;
    })[0];
  }
  function bullets(names) { return names.map(function (name) { return "• " + name; }).join("\n"); }
  function sizeText(bytes) {
    if (bytes < 1024) { return bytes + " B"; }
    if (bytes < 1048576) { return Math.round(bytes / 1024) + " KB"; }
    var text = (bytes / 1048576).toFixed(1) + " MB";
    return data.lang === "pl" ? text.replace(".", ",") : text;
  }
  function setDocState(name, state, fragments) {
    docs.files[name] = { state: state, fragments: fragments || null, size: docs.files[name] && docs.files[name].size };
    var box = document.createElement("div");
    box.innerHTML = document.getElementById("demo-docs-state-" + state).innerHTML.split("@@COUNT@@").join(fragments || "");
    var cell = docRow(name).querySelector("[data-doc-state]");
    cell.textContent = "";
    while (box.firstChild) { cell.appendChild(box.firstChild); }
  }
  function drawDocs(rebuilt) { // kolejność wierszy, liczba plików, przycisk zatwierdzania, data przebudowy
    var body = document.querySelector("table.docs tbody");
    docNames().sort(function (a, b) {
      return ORDER.indexOf(docs.files[a].state) - ORDER.indexOf(docs.files[b].state) || a.localeCompare(b);
    }).forEach(function (name) { body.appendChild(docRow(name)); });
    document.querySelector("[data-doc-count]").textContent = String(docNames().length);
    var fresh = docNames("new");
    var buttons = document.querySelector("[data-doc-count]").closest(".card-head").querySelector(".inputs");
    var approve = buttons.querySelector("[name=approve]");
    if (approve) { buttons.removeChild(approve.closest("form")); }
    if (fresh.length) { buttons.insertBefore(fromTemplate("demo-docs-approve", {}), buttons.firstChild); }
    document.querySelectorAll("main [name=approve]").forEach(function (input) {
      var shown = bullets(fresh.slice(0, 10)) + (fresh.length > 10 ? "\n…" : "");
      input.closest("form").setAttribute("data-confirm", fill(docs.approve, { names: shown }));
    });
    if (rebuilt) {
      var facts = buttons.closest(".card-head").nextElementSibling;
      facts.textContent = fill(docs.facts, { when: docs.now, count: rebuilt });
      window.mdkDemo.freshen(facts);
    }
  }
  function putText(el, mark, text) { // miejsce z szablonu → tekst (nigdy jako HTML)
    var texts = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    while (texts.nextNode()) { texts.currentNode.data = texts.currentNode.data.split(mark).join(text); }
  }
  function uploadResult(saved, replaced, refused) {
    var fresh = saved.concat(replaced).some(function (name) { return docs.files[name].state === "new"; }); // jak next_step() w panelu
    var card = fromTemplate(fresh ? "demo-docs-result-new" : "demo-docs-result-again", {});
    var line = function (mark) {
      return Array.prototype.filter.call(card.querySelectorAll("p"), function (p) { return p.textContent.indexOf(mark) >= 0; })[0];
    };
    [["@@SAVED@@", saved], ["@@REPLACED@@", replaced]].forEach(function (part) {
      if (part[1].length) { putText(line(part[0]), part[0], part[1].join(", ")); } else { line(part[0]).remove(); }
    });
    var pattern = line("@@NAME@@");
    refused.forEach(function (item) {
      var copy = pattern.cloneNode(true);
      putText(copy, "@@NAME@@", item[0]);
      putText(copy, "@@WHY@@", item[1]);
      card.insertBefore(copy, pattern);
    });
    pattern.remove();
    if (!saved.length && !replaced.length) { card.querySelectorAll("p.muted, .formbar").forEach(function (el) { el.remove(); }); }
    return card;
  }
  function uploadDocs(form) {
    var files = Array.prototype.slice.call(form.querySelector("input[type=file]").files); // panel.js odrzucił już złe typy i rozmiary
    window.setTimeout(function () {
      var saved = [], replaced = [], refused = [];
      files.forEach(function (file) {
        var name = file.name.normalize("NFC");
        var folded = name.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/ł/g, "l");
        var match = docs.excluded.filter(function (word) { return folded.indexOf(word) >= 0; })[0];
        if (match) { refused.push([name, fill(docs.refused, { match: match })]); return; }
        var old = docNames().filter(function (other) { return plainName(other) === plainName(name); })[0];
        var state = old && docs.files[old].state !== "new" ? "changed" : "new";
        if (old) { docRow(old).remove(); }
        (old ? replaced : saved).push(old || name);
        docs.files[old || name] = { size: file.size };
        document.querySelector("table.docs tbody").appendChild(fromTemplate("demo-docs-row", {
          "@@NAME@@": esc(old || name), "@@SIZE@@": sizeText(file.size)
        }));
        setDocState(old || name, state);
      });
      form.reset();
      form.querySelector("[data-busy]").hidden = true;
      form.querySelector("button[type=submit]").disabled = false;
      placeBox(uploadResult(saved, replaced, refused));
      drawDocs();
    }, reduced ? 100 : 700);
  }
  function deleteDoc(name) {
    var count = docs.files[name].fragments || 0;
    docRow(name).remove();
    delete docs.files[name];
    drawDocs();
    showToast(fromTemplate("demo-toast-ok", { "@@TEXT@@": esc(docs.deleted) }));
    showRequest("forget", fill(docs.forgotten, { names: name, count: count }));
  }
  function rebuildDocs(approve) {
    var fresh = docNames("new");
    var skipped = docNames("skipped");
    var ready = docNames("changed").concat(approve ? fresh : []);
    var found = {}; // liczba fragmentów jest przykładowa: w demie nikt nie czyta pliku
    ready.forEach(function (name) { found[name] = Math.min(200, Math.ceil(docs.files[name].size / 4000)); });
    var total = docNames().reduce(function (sum, name) { return sum + (found[name] || docs.files[name].fragments || 0); }, docs.jira);
    var lines = [];
    if (approve) { lines.push(fresh.length ? fill(docs.approved, { count: fresh.length }) + "\n" + bullets(fresh) : docs.nothing); }
    lines.push(fill(docs.ready, { count: total }));
    if (!approve && fresh.length) { lines.push(fill(docs.waiting, { count: fresh.length, names: bullets(fresh) })); }
    if (skipped.length) {
      lines.push(fill(docs.skipped, { count: skipped.length }) + "\n" +
        bullets(skipped.map(function (name) { return name + " – " + docs.files[name].why; })));
    }
    showRequest("reindex", lines.join("\n"), function () {
      ready.forEach(function (name) { if (docs.files[name]) { setDocState(name, "indexed", found[name]); } });
      drawDocs(total);
    });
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
    if (docs && action === "/baza-wiedzy/wgraj") { uploadDocs(form); return; }
    if (docs && action === "/baza-wiedzy/usun") { deleteDoc(form.querySelector("[name=name]").value); return; }
    if (docs && action === "/prosba") { rebuildDocs(!!form.querySelector("[name=approve]")); return; }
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

  window.addEventListener("pageshow", function () { // powrót z demo na ekran logowania: hasło znowu jest wpisane
    document.querySelectorAll("input[type=password]").forEach(function (el) { el.value = el.defaultValue; });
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
