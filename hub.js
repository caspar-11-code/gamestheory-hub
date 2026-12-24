/* gamestheory.org hub: language and theme switches, language-aware links, privacy note. */
"use strict";

(function () {
  const STR = {
    en: {
      tagline: "From game theory<br>to everyday decisions.",
      sub: "Games that show how choices work, and apps that help you make them. No accounts, no ads, no tracking.",
      tb_desc:
        "One choice, two buttons, live results from the whole planet. A social experiment straight out of game theory.",
      candle_desc:
        "A daily market-reading puzzle. Call the next candle, read real indicators, keep your streak.",
      wt_desc:
        "Draw a 2D shape and watch real airflow bend around it: streamlines, wake and vortices. Fluid dynamics you can doodle.",
      morse_desc:
        "Learn Morse code with one button: a code tree that lights up as you tap, short lessons and ear training. Also as an Android app.",
      about:
        "Games Theory is a small collection of free web games, interactive experiments and useful apps: a live game-theory poll, a daily chart-reading puzzle, a real fluid-dynamics wind tunnel, a one-button Morse code trainer, the SHAFFÈ wardrobe app, the AssPainer team bot and much more. The games run in your browser, on a phone or a computer, with no sign-up, no ads and no tracking.",
      play: "Play",
      nav_games: "Games",
      nav_apps: "Apps",
      aria_nav: "Sections",
      aria_apps: "Apps",
      games_h: "Games",
      games_p: "Play right away in your browser, on a phone or a computer.",
      apps_h: "Apps",
      apps_p: "Our products: a wardrobe app for your phone and a deadline bot for teams. More on the way.",
      tag_live: "Live poll",
      tag_daily: "Daily puzzle",
      tag_physics: "Physics sandbox",
      tag_learn: "Learning",
      tag_selfhost: "Self-hosted",
      soon: "Coming soon",
      shaffe_desc: "A smart capsule wardrobe for Android. It builds outfits from the clothes you actually own, for the occasion, the weather and your colouring, and tells you why they work. Everything stays on your phone.",
      shaffe_cta: "See SHAFFÈ",
      mdk_name: "AssPainer",
      mdk_desc: "A self-hosted Discord bot that keeps your team on schedule with Jira: deadline reminders, a brief before the weekly meeting, a Friday summary and answers about the project from a local AI model.",
      mdk_cta: "Meet AssPainer",
      aria_games: "Games",
      aria_lang: "Polski",
      aria_theme: "Light theme",
      theme_title: "Light or dark theme",
      aria_close: "Close",
      footer_gh: "Source code on GitHub",
      lost_h: "There is nothing at this address.",
      lost_p: "The link may be old or have a typo. Everything we have is on the home page.",
      lost_home: "Go to the home page",
      aria_privacy: "Privacy notice",
      privacy_link: "Privacy",
      privacy_title: "Privacy & legal",
      privacy_clear: "Clear local data",
      privacy_cleared: "Local data cleared.",
      pb_text: "This site collects no personal data and uses no tracking. Local storage only remembers your language and theme, on your device.",
      pb_more: "Details",
      pb_ok: "Got it",
      privacy_body: "<p><strong>Games Theory is a free collection of browser games and app pages.</strong> No accounts, no sign-in, no payments.</p><ul><li><strong>No personal data.</strong> The site does not collect, store or share any personal data. No advertising, no analytics (e.g. Google Analytics), no tracking cookies, no third parties.</li><li><strong>Contact forms.</strong> The contact forms on the SHAFFÈ and AssPainer product pages only prepare an e-mail in your own e-mail app. The forms themselves store and send nothing. If you choose to send that e-mail, it reaches us like any other e-mail and we use it only to reply to you.</li><li><strong>Local storage.</strong> This page stores only your chosen language and theme (light or dark) in your browser, and the fact that you closed this notice. It stays on your device and is never sent anywhere. The product pages use the same theme setting. Each game likewise keeps only its own settings and progress locally. You can remove it anytime with the button below.</li><li><strong>Hosting.</strong> The site runs on Cloudflare Pages. Like any web host, Cloudflare processes technical connection data (e.g. your IP address) to deliver the page and protect against attacks. See the <a href='https://www.cloudflare.com/privacypolicy/' target='_blank' rel='noopener noreferrer'>Cloudflare privacy policy</a>.</li><li><strong>Your rights (GDPR / RODO).</strong> Because this site collects no personal data, there is nothing on our side to access, correct or delete. You keep your rights under the GDPR and may lodge a complaint with the Polish Data Protection Authority (<a href='https://uodo.gov.pl/' target='_blank' rel='noopener noreferrer'>PUODO</a>).</li><li><strong>Why there is no consent prompt.</strong> The local storage above is strictly necessary to provide the feature you asked for, so under the ePrivacy rules it needs no consent. This notice is for your information.</li></ul>",
    },
    pl: {
      tagline: "Od teorii gier<br>do codziennych decyzji.",
      sub: "Gry, które pokazują, jak działają wybory, i aplikacje, które pomagają ich dokonywać. Bez kont, reklam i śledzenia.",
      tb_desc:
        "Jeden wybór, dwa przyciski i wyniki na żywo z całej planety. Eksperyment społeczny rodem z teorii gier.",
      candle_desc:
        "Codzienna łamigłówka czytania wykresów. Wytypuj następną świecę, czytaj prawdziwe wskaźniki, buduj serię.",
      wt_desc:
        "Narysuj kształt 2D i patrz, jak realne powietrze zakrzywia się wokół niego: strugi, ślad i wiry. Dynamika płynów, którą można bazgrać.",
      morse_desc:
        "Naucz się alfabetu Morse'a jednym przyciskiem: drzewko kodu świeci, gdy stukasz, do tego krótkie lekcje i trening słuchu. Także na Androida.",
      about:
        "Games Theory to mały zbiór darmowych gier, interaktywnych eksperymentów i przydatnych aplikacji: ankieta z teorii gier na żywo, codzienna łamigłówka z wykresami, prawdziwy tunel aerodynamiczny, trener alfabetu Morse\'a na jeden przycisk, szafa SHAFFÈ, bot zespołowy Męczydupek i wiele więcej. Gry działają w przeglądarce, na telefonie i komputerze, bez rejestracji, reklam i śledzenia.",
      play: "Graj",
      nav_games: "Gry",
      nav_apps: "Aplikacje",
      aria_nav: "Sekcje",
      aria_apps: "Aplikacje",
      games_h: "Gry",
      games_p: "Grasz od razu w przeglądarce, na telefonie i komputerze.",
      apps_h: "Aplikacje",
      apps_p: "Nasze produkty: szafa w telefonie i bot pilnujący terminów zespołu. Kolejne w drodze.",
      tag_live: "Ankieta na żywo",
      tag_daily: "Codzienna łamigłówka",
      tag_physics: "Fizyka",
      tag_learn: "Nauka",
      tag_selfhost: "Własny serwer",
      soon: "Wkrótce",
      shaffe_desc: "Inteligentna szafa kapsułowa na Androida. Układa stroje z tego, co naprawdę masz: do okazji, pogody i Twojego typu urody. I mówi, dlaczego pasują. Wszystko zostaje na telefonie.",
      shaffe_cta: "Poznaj SHAFFÈ",
      mdk_name: "Męczydupek",
      mdk_desc: "Bot na Discordzie, który pilnuje terminów zespołu w Jirze: przypomnienia, brief przed cotygodniowym spotkaniem, piątkowe podsumowanie i odpowiedzi o projekcie z lokalnego modelu AI.",
      mdk_cta: "Poznaj Męczydupka",
      aria_games: "Gry",
      aria_lang: "English",
      aria_theme: "Jasny motyw",
      theme_title: "Jasny lub ciemny motyw",
      aria_close: "Zamknij",
      footer_gh: "Kod źródłowy na GitHubie",
      lost_h: "Pod tym adresem nic nie ma.",
      lost_p: "Link może być stary albo z literówką. Wszystko, co mamy, znajdziesz na stronie głównej.",
      lost_home: "Przejdź na stronę główną",
      aria_privacy: "Informacja o prywatności",
      privacy_link: "Prywatność",
      privacy_title: "Prywatność",
      privacy_clear: "Wyczyść dane lokalne",
      privacy_cleared: "Dane lokalne usunięte.",
      pb_text: "Ten serwis nie zbiera danych osobowych i nie używa śledzenia. Pamięć lokalna trzyma tylko wybrany język i motyw, na Twoim urządzeniu.",
      pb_more: "Szczegóły",
      pb_ok: "Rozumiem",
      privacy_body: "<p><strong>Games Theory to darmowy zbiór gier przeglądarkowych i stron aplikacji.</strong> Bez kont, logowania i płatności.</p><ul><li><strong>Brak danych osobowych.</strong> Serwis nie zbiera, nie przechowuje ani nie udostępnia żadnych danych osobowych. Bez reklam, bez analityki (np. Google Analytics), bez śledzących plików cookie, bez podmiotów trzecich.</li><li><strong>Formularze kontaktowe.</strong> Formularze na stronach produktów SHAFFÈ i Męczydupek tylko przygotowują e-mail w Twoim programie pocztowym. Same formularze niczego nie zapisują ani nie wysyłają. Jeśli zdecydujesz się wysłać tę wiadomość, trafi do nas jak każdy inny e-mail i użyjemy jej wyłącznie do odpowiedzi.</li><li><strong>Pamięć lokalna.</strong> Ta strona zapisuje w przeglądarce jedynie wybrany język, motyw (jasny albo ciemny) i to, że zamknięto tę informację. Zostaje to na Twoim urządzeniu i nie jest nigdzie wysyłane. Z tego samego ustawienia motywu korzystają strony produktów. Każda gra również trzyma tylko własne ustawienia i postęp lokalnie. Możesz je usunąć przyciskiem poniżej.</li><li><strong>Hosting.</strong> Serwis działa na Cloudflare Pages. Jak każdy host, Cloudflare przetwarza techniczne dane połączenia (np. adres IP) w celu dostarczenia strony i ochrony przed atakami. Zob. <a href='https://www.cloudflare.com/privacypolicy/' target='_blank' rel='noopener noreferrer'>politykę prywatności Cloudflare</a>.</li><li><strong>Twoje prawa (RODO).</strong> Ponieważ serwis nie zbiera danych osobowych, po naszej stronie nie ma czego udostępniać, poprawiać ani usuwać. Zachowujesz prawa wynikające z RODO i możesz wnieść skargę do <a href='https://uodo.gov.pl/' target='_blank' rel='noopener noreferrer'>PUODO</a>.</li><li><strong>Dlaczego nie ma pytania o zgodę.</strong> Powyższa pamięć lokalna jest niezbędna do świadczenia funkcji, o którą prosisz, więc zgodnie z przepisami ePrivacy nie wymaga zgody. Ta informacja ma charakter informacyjny.</li></ul>",
    },
  };

  const KEY = "gt.hub.lang";

  function getLang() {
    // Language handed back by a game (?lang=pl|en): use it, remember it, drop it from the address bar.
    try {
      const u = new URL(location.href);
      if (u.searchParams.has("lang")) {
        const l = u.searchParams.get("lang");
        u.searchParams.delete("lang");
        history.replaceState(history.state, "", u.pathname + u.search + u.hash);
        if (l === "pl" || l === "en") {
          try { localStorage.setItem(KEY, l); } catch { /* ignore */ }
          return l;
        }
      }
    } catch { /* ignore */ }
    try {
      const saved = localStorage.getItem(KEY);
      if (saved === "pl" || saved === "en") return saved;
    } catch {
      /* private mode: fall through */
    }
    return (navigator.language || "").toLowerCase().startsWith("pl") ? "pl" : "en";
  }

  let lang = getLang();

  function apply() {
    document.documentElement.lang = lang;
    const btn = document.getElementById("btn-lang");
    // The button shows the language you can switch TO (EN page → "PL", PL page → "EN").
    if (btn) { btn.textContent = lang === "pl" ? "EN" : "PL"; btn.title = STR[lang].aria_lang; }
    document.querySelectorAll("[data-i18n]").forEach((el) => {
      const s = STR[lang][el.dataset.i18n];
      if (s == null) return;
      if (s.indexOf("<") >= 0) el.innerHTML = s; else el.textContent = s;  // notice text carries markup
    });
    document.querySelectorAll("[data-i18n-aria]").forEach((el) => {
      const s = STR[lang][el.dataset.i18nAria];
      if (s != null) el.setAttribute("aria-label", s);
    });
    document.querySelectorAll("[data-i18n-title]").forEach((el) => {
      const s = STR[lang][el.dataset.i18nTitle];
      if (s != null) el.title = s;
    });
    // App cards link to the product page in the language chosen here.
    document.querySelectorAll("a[data-href-" + lang + "]").forEach((a) => {
      a.setAttribute("href", a.getAttribute("data-href-" + lang));
    });
    // Game tiles open the game in the language chosen here.
    document.querySelectorAll("a.card[href]").forEach((a) => {
      try {
        const u = new URL(a.getAttribute("href"), location.href);
        if (!u.hostname.endsWith(".gamestheory.org")) return;
        u.searchParams.set("lang", lang);
        a.setAttribute("href", u.toString());
      } catch { /* ignore */ }
    });
  }

  // Theme: dark unless light was chosen. theme.js sets it before the first paint; this is the switch.
  const THEME_KEY = "gt-theme";
  const root = document.documentElement;
  const isLight = () => root.dataset.theme === "light";
  function setTheme(light) {
    if (light) root.dataset.theme = "light"; else delete root.dataset.theme;
    const btn = document.getElementById("btn-theme");
    if (btn) btn.setAttribute("aria-pressed", String(light));
    const meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.content = light ? "#f3f6fb" : "#121929";
  }
  function initTheme() {
    setTheme(isLight());
    const btn = document.getElementById("btn-theme");
    if (btn) btn.addEventListener("click", () => {
      const light = !isLight();
      try { localStorage.setItem(THEME_KEY, light ? "light" : "dark"); } catch { /* this page only */ }
      const calm = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      if (document.startViewTransition && !calm) document.startViewTransition(() => setTheme(light)); else setTheme(light);
    });
    // Changed meanwhile on a product page or in another tab.
    const sync = () => {
      let t = null;
      try { t = localStorage.getItem(THEME_KEY); } catch { /* ignore */ }
      if ((t === "light" || t === "dark") && (t === "light") !== isLight()) setTheme(t === "light");
    };
    window.addEventListener("storage", (e) => { if (e.key === THEME_KEY) sync(); });
    window.addEventListener("pageshow", (e) => { if (e.persisted) sync(); });
  }

  function init() {
    apply();
    initTheme();
    const y = document.getElementById("year");
    if (y) y.textContent = String(new Date().getFullYear());
    const btn = document.getElementById("btn-lang");
    if (btn)
      btn.addEventListener("click", () => {
        lang = lang === "pl" ? "en" : "pl";
        try {
          localStorage.setItem(KEY, lang);
        } catch {
          /* ignore */
        }
        apply();
      });

    // privacy & legal notice (informational: functional storage needs no consent)
    const pm = document.getElementById("modal-privacy");
    const openPrivacy = () => { if (pm && typeof pm.showModal === "function") pm.showModal(); };
    const pfoot = document.getElementById("btn-privacy");
    if (pfoot) pfoot.addEventListener("click", openPrivacy);
    const pmore = document.getElementById("pb-more");
    if (pmore) pmore.addEventListener("click", openPrivacy);
    const pok = document.getElementById("pb-ok");
    if (pok) pok.addEventListener("click", () => {
      const b = document.getElementById("privacy-banner");
      if (b) b.hidden = true;
      try { localStorage.setItem("gt.hub.privacyAck", "1"); } catch { /* ignore */ }
    });
    const pclr = document.getElementById("privacy-clear");
    if (pclr) pclr.addEventListener("click", () => {
      try { localStorage.clear(); } catch { /* ignore */ }
      const c = document.getElementById("privacy-cleared");
      if (c) c.hidden = false;
    });
    try {
      if (!localStorage.getItem("gt.hub.privacyAck")) {
        const b = document.getElementById("privacy-banner");
        if (b) b.hidden = false;
      }
    } catch { /* ignore */ }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
