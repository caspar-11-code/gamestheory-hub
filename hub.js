/*!
Required Notice: Copyright 2026 Kacper (KWH), https://gamestheory.org/
License: PolyForm Noncommercial 1.0.0, https://github.com/caspar-11-code/gamestheory-hub/blob/main/LICENSE
*/
/* gamestheory.org hub: language and theme switches, language-aware links, privacy note. */
"use strict";

(function () {
  const STR = {
    en: {
      tagline: "From game theory <br>to everyday decisions.",
      sub: "Games that show how choices work, and apps that help you make them. No accounts, no ads, no tracking.",
      games_h: "Play right now",
      games_p: "Right in your browser, nothing to install.",
      tb_desc: "One choice, live results",
      candle_desc: "Call the next candle",
      wt_desc: "Draw a shape, add wind",
      morse_desc: "Morse code, one button",
      about:
        "Games Theory is a small collection of free web games, interactive experiments and useful apps: a live game-theory poll, a daily chart-reading puzzle, a real fluid-dynamics wind tunnel, a one-button Morse code trainer, the SHAFFÈ wardrobe app, the AssPainer team bot, Acceptry for checking the work of AI agents, MioCanto for choir singers and much more. The games run in your browser, on a phone or a computer, with no sign-up, no ads and no tracking.",
      nav_games: "Games",
      nav_apps: "Apps",
      aria_nav: "Sections",
      tag_selfhost: "Self-hosted",
      soon: "Coming soon",
      beta: "Open beta",
      shaffe_lead: "Outfit ready before your coffee gets cold.",
      shaffe_1: "Outfits from the clothes you already own",
      shaffe_2: "For the occasion, the weather and your colouring",
      shaffe_3: "Your photos stay on your phone",
      shaffe_cta: "See SHAFFÈ",
      shaffe_try: "Try it now",
      mdk_name: "AssPainer",
      mdk_lead: "Keeps your team on schedule and knows your project.",
      mdk_1: "Reminds people on Discord about their Jira deadlines",
      mdk_2: "A brief before the meeting, a summary on Friday",
      mdk_3: "Answers about the project from AI on your own server",
      mdk_cta: "Meet AssPainer",
      mdk_demo: "Live demo",
      tag_cli: "Command line",
      tag_ready: "Ready to deploy",
      acc_lead: "Shows whether the AI agent really finished the job.",
      acc_1: "Compares what the agent said with the session log",
      acc_2: "A report your client can sign",
      acc_3: "Runs on your computer, sends nothing out",
      acc_cta: "See Acceptry",
      acc_sample: "Sample report",
      aria_games: "Games",
      priv_h: "Personal",
      priv_p: "For your wardrobe and for choir practice.",
      work_h: "Work",
      work_p: "For teams and for people who work with AI agents.",
      mc_lead: "Your part, at your pace.",
      mc_1: "Turns a photo of choir music into recordings of your part",
      mc_2: "In tempo and slow, also as a video for your phone",
      mc_3: "Runs on your computer, sends nothing out",
      mc_cta: "See MioCanto",
      mc_try: "See the demo",
      mc_desc: "Turns a photo of choir music into practice recordings.",
      aria_lang: "Polski",
      aria_theme: "Light theme",
      theme_title: "Light or dark theme",
      aria_close: "Close",
      foot_about: "About",
      foot_guides: "Comparisons",
      ab_doc: "Games Theory: about",
      ab_h: "About",
      ab_lead: "Games Theory is a collection of games and apps. Each of them does one thing and does it well. The collection keeps growing.",
      ab_story: "For ourselves first",
      ab_s1: "Every app here exists because we needed it ourselves. The team had a plan, meetings and dozens of deadlines, so we built a bot that remembers all of them. The wardrobe was full and there was still nothing to wear in the morning, so we built SHAFFÈ.",
      ab_s2: "That is why we do not have to guess what gets in the way. We work with these tools ourselves, and we start by fixing what annoys us.",
      ab_s3: "Others get to see a product only once it works for us.",
      ab_who: "Who is behind it",
      ab_who_p: "We are a small team. We combine AI, cybersecurity and software development. We design, build and deploy together, so you always talk to people who know the product from the inside.",
      ab_who_p2: "We do not take our own code at its word. “Works on my machine” is only where our testing starts.",
      ab_rules: "What we stick to",
      ab_1h: "Works right away",
      ab_1p: "The games open in your browser, on a phone or a computer. Nothing to install, no sign-up.",
      ab_2h: "No ads, no tracking",
      ab_2p: "The site collects no personal data. Your settings and scores stay in your browser.",
      ab_3h: "Your data stays with you",
      ab_3p: "The apps run on your phone, your computer or your own server, not on ours.",
      ab_4h: "Source you can read",
      ab_4p: "The code of most of our projects is on GitHub: free for noncommercial use, companies get a license from us.",
      ab_find: "What you will find here",
      ab_write: "Write to us",
      ab_more: "More products are on the way. They will show up here when they are ready.",
      ab_firms: "For companies",
      ab_firms_p: "No two companies work the same way, so we do every deployment individually.",
      ab_f1h: "First we talk",
      ab_f1p: "Tell us what takes up your time and which tools you use. We start with the problem, not with a list of features.",
      ab_f2h: "Then we fit it to you",
      ab_f2p: "We set the tool up around the way you work and connect it to what you already have, such as Jira, Slack or Microsoft Teams.",
      ab_f3h: "Then it runs at your place",
      ab_f3p: "We start it on your own server, show your team how it works and fine-tune the details.",
      ab_firms_btn: "Talk to us about a deployment",
      ab_firms_end: "Before you decide, read the code and try the demo. Companies get a commercial license from us.",
      ab_write_p: "A question, an idea, or something that could be simpler? Write to us and we will answer by e-mail. You can also report a bug in a game on GitHub.",
      ab_write_btn: "Write an e-mail",
      mail_note: "If your mail app did not open, write to:",
      mail_any: "Games Theory: message",
      mail_any_b: "Hello,\n\n",
      mail_firms: "Games Theory: deployment for a company",
      mail_firms_b: "Hello,\n\nWhat takes up most of our time: \nTools we use: \nHow many people are in the team: \n\n",
      footer_gh: "Source code on GitHub",
      doc_title: "Games Theory: free browser games, experiments & apps",
      lost_title: "Games Theory: page not found",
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
      privacy_body: "<p><strong>Games Theory is a free collection of browser games and app pages.</strong> No accounts, no sign-in, no payments.</p><ul><li><strong>No personal data.</strong> The site does not collect, store or share any personal data. No advertising, no analytics (e.g. Google Analytics), no tracking cookies, no third parties.</li><li><strong>Contact.</strong> The contact forms on the product pages and the e-mail buttons on the About page only prepare an e-mail in your own e-mail app. The pages themselves store and send nothing. If you choose to send that e-mail, it reaches us like any other e-mail and we use it only to reply to you.</li><li><strong>Local storage.</strong> This page stores only your chosen language and theme (light or dark) in your browser, and the fact that you closed this notice. It stays on your device and is never sent anywhere. The product pages use the same theme setting. Each game likewise keeps only its own settings and progress locally. You can remove it anytime with the button below.</li><li><strong>Hosting.</strong> The site runs on Cloudflare Pages. Like any web host, Cloudflare processes technical connection data (e.g. your IP address) to deliver the page and protect against attacks. See the <a href='https://www.cloudflare.com/privacypolicy/' target='_blank' rel='noopener noreferrer'>Cloudflare privacy policy</a>.</li><li><strong>Your rights (GDPR / RODO).</strong> Because this site collects no personal data, there is nothing on our side to access, correct or delete. You keep your rights under the GDPR and may lodge a complaint with the Polish Data Protection Authority (<a href='https://uodo.gov.pl/' target='_blank' rel='noopener noreferrer'>PUODO</a>).</li><li><strong>Why there is no consent prompt.</strong> The local storage above is strictly necessary to provide the feature you asked for, so under the ePrivacy rules it needs no consent. This notice is for your information.</li></ul>",
    },
    pl: {
      tagline: "Od teorii gier <br>do codziennych decyzji.",
      sub: "Gry, które pokazują, jak działają wybory, i aplikacje, które pomagają ich dokonywać. Bez kont, reklam i śledzenia.",
      games_h: "Zagraj teraz",
      games_p: "Od razu w przeglądarce, bez instalacji.",
      tb_desc: "Jeden wybór, wyniki na żywo",
      candle_desc: "Wytypuj następną świecę",
      wt_desc: "Narysuj kształt, puść wiatr",
      morse_desc: "Morse jednym przyciskiem",
      about:
        "Games Theory to mały zbiór darmowych gier, interaktywnych eksperymentów i przydatnych aplikacji: ankieta z teorii gier na żywo, codzienna łamigłówka z wykresami, prawdziwy tunel aerodynamiczny, trener alfabetu Morse\'a na jeden przycisk, szafa SHAFFÈ, bot zespołowy Męczydupek, Acceptry do sprawdzania pracy agentów AI, MioCanto dla chórzystów i wiele więcej. Gry działają w przeglądarce, na telefonie i komputerze, bez rejestracji, reklam i śledzenia.",
      nav_games: "Gry",
      nav_apps: "Aplikacje",
      aria_nav: "Sekcje",
      tag_selfhost: "Własny serwer",
      soon: "Wkrótce",
      beta: "Otwarta beta",
      shaffe_lead: "Komplet gotowy, zanim wystygnie kawa.",
      shaffe_1: "Stroje z ubrań, które już masz",
      shaffe_2: "Do okazji, pogody i Twojego typu urody",
      shaffe_3: "Zdjęcia zostają na telefonie",
      shaffe_cta: "Poznaj SHAFFÈ",
      shaffe_try: "Wypróbuj teraz",
      mdk_name: "Męczydupek",
      mdk_lead: "Pilnuje terminów zespołu i zna Twój projekt.",
      mdk_1: "Przypomina na Discordzie o terminach z Jiry",
      mdk_2: "Brief przed spotkaniem, podsumowanie w piątek",
      mdk_3: "Odpowiada na pytania o projekt, AI na własnym serwerze",
      mdk_cta: "Poznaj Męczydupka",
      mdk_demo: "Demo na żywo",
      tag_cli: "Wiersz poleceń",
      tag_ready: "Gotowe do wdrożenia",
      acc_lead: "Pokazuje, czy agent AI naprawdę skończył.",
      acc_1: "Porównuje słowa agenta z zapisem sesji",
      acc_2: "Raport, który klient może podpisać",
      acc_3: "Działa na Twoim komputerze, niczego nie wysyła",
      acc_cta: "Poznaj Acceptry",
      acc_sample: "Wzór raportu",
      aria_games: "Gry",
      priv_h: "Prywatnie",
      priv_p: "Do szafy i na próbę chóru.",
      work_h: "W pracy",
      work_p: "Dla zespołów i do pracy z agentami AI.",
      mc_lead: "Twoja partia, Twoje tempo.",
      mc_1: "Ze zdjęcia nut chóralnych robi nagranie Twojej partii",
      mc_2: "W tempie i wolno, także jako film na telefon",
      mc_3: "Działa na Twoim komputerze, niczego nie wysyła",
      mc_cta: "Poznaj MioCanto",
      mc_try: "Zobacz demo",
      mc_desc: "Ze zdjęcia nut chóralnych robi nagranie Twojej partii.",
      aria_lang: "English",
      aria_theme: "Jasny motyw",
      theme_title: "Jasny lub ciemny motyw",
      aria_close: "Zamknij",
      foot_about: "O nas",
      foot_guides: "Porównania",
      ab_doc: "Games Theory: o nas",
      ab_h: "O nas",
      ab_lead: "Games Theory to gry i aplikacje. Każda robi jedną rzecz, za to porządnie. Kolekcja stale rośnie.",
      ab_story: "Najpierw dla siebie",
      ab_s1: "Każda z naszych aplikacji powstała, bo sami jej potrzebowaliśmy. Zespół miał plan, spotkania i dziesiątki terminów, więc powstał bot, który pamięta o wszystkich. Szafa była pełna, a rano i tak nie było co założyć, więc powstało SHAFFÈ.",
      ab_s2: "Dlatego nie zgadujemy, co przeszkadza. Sami na tym pracujemy i najpierw poprawiamy to, co drażni nas.",
      ab_s3: "Pokazujemy coś innym dopiero wtedy, gdy działa u nas.",
      ab_who: "Kto za tym stoi",
      ab_who_p: "Jesteśmy małym zespołem. Łączymy AI, cyberbezpieczeństwo i tworzenie oprogramowania. Projektujemy, budujemy i wdrażamy razem, więc zawsze rozmawiasz z ludźmi, którzy znają produkt od środka.",
      ab_who_p2: "Własnemu kodowi nie ufamy na słowo. „U mnie działa” to u nas dopiero początek testów.",
      ab_rules: "Czego się trzymamy",
      ab_1h: "Działa od razu",
      ab_1p: "Gry otwierają się w przeglądarce, na telefonie i na komputerze. Bez instalacji i rejestracji.",
      ab_2h: "Bez reklam i śledzenia",
      ab_2p: "Strony nie zbierają danych osobowych. Ustawienia i wyniki zostają w Twojej przeglądarce.",
      ab_3h: "Twoje dane u Ciebie",
      ab_3p: "Aplikacje działają na Twoim telefonie, komputerze albo serwerze, nie na naszym.",
      ab_4h: "Jawny kod",
      ab_4p: "Kod większości projektów jest na GitHubie: bezpłatny do użytku niekomercyjnego, firmy dostają od nas licencję.",
      ab_find: "Co tu znajdziesz",
      ab_write: "Napisz do nas",
      ab_more: "Kolejne produkty są w drodze. Pojawią się tutaj, gdy będą gotowe.",
      ab_firms: "Dla firm",
      ab_firms_p: "Każda firma pracuje trochę inaczej, dlatego każde wdrożenie robimy indywidualnie.",
      ab_f1h: "Najpierw rozmawiamy",
      ab_f1p: "Piszesz, co zabiera Wam czas i z jakich narzędzi korzystacie. Zaczynamy od problemu, nie od listy funkcji.",
      ab_f2h: "Potem dopasowujemy",
      ab_f2p: "Ustawiamy narzędzie pod Wasz sposób pracy i łączymy je z tym, co już macie, na przykład z Jirą, Slackiem albo Microsoft Teams.",
      ab_f3h: "Na końcu działa u Was",
      ab_f3p: "Uruchamiamy je na Waszym serwerze, pokazujemy zespołowi, jak działa, i dostrajamy szczegóły.",
      ab_firms_btn: "Porozmawiajmy o wdrożeniu",
      ab_firms_end: "Zanim się zdecydujesz, przejrzyj kod i wypróbuj demo. Firmy dostają od nas licencję komercyjną.",
      ab_write_p: "Pytanie, pomysł albo sprawa, którą dałoby się uprościć? Napisz, odpowiemy mailem. Błąd w grze możesz też zgłosić na GitHubie.",
      ab_write_btn: "Napisz e-mail",
      mail_note: "Jeśli program pocztowy się nie otworzył, napisz na adres:",
      mail_any: "Games Theory: wiadomość",
      mail_any_b: "Dzień dobry,\n\n",
      mail_firms: "Games Theory: wdrożenie w firmie",
      mail_firms_b: "Dzień dobry,\n\nCo zabiera nam najwięcej czasu: \nZ jakich narzędzi korzystamy: \nIle osób liczy zespół: \n\n",
      footer_gh: "Kod źródłowy na GitHubie",
      doc_title: "Games Theory: darmowe gry w przeglądarce, eksperymenty i aplikacje",
      lost_title: "Games Theory: nie ma takiej strony",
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
      privacy_body: "<p><strong>Games Theory to darmowy zbiór gier przeglądarkowych i stron aplikacji.</strong> Bez kont, logowania i płatności.</p><ul><li><strong>Brak danych osobowych.</strong> Serwis nie zbiera, nie przechowuje ani nie udostępnia żadnych danych osobowych. Bez reklam, bez analityki (np. Google Analytics), bez śledzących plików cookie, bez podmiotów trzecich.</li><li><strong>Kontakt.</strong> Formularze na stronach produktów i przyciski e-mail na stronie „O nas” tylko przygotowują wiadomość w Twoim programie pocztowym. Same strony niczego nie zapisują ani nie wysyłają. Jeśli zdecydujesz się wysłać tę wiadomość, trafi do nas jak każdy inny e-mail i użyjemy jej wyłącznie do odpowiedzi.</li><li><strong>Pamięć lokalna.</strong> Ta strona zapisuje w przeglądarce jedynie wybrany język, motyw (jasny albo ciemny) i to, że zamknięto tę informację. Zostaje to na Twoim urządzeniu i nie jest nigdzie wysyłane. Z tego samego ustawienia motywu korzystają strony produktów. Każda gra również trzyma tylko własne ustawienia i postęp lokalnie. Możesz je usunąć przyciskiem poniżej.</li><li><strong>Hosting.</strong> Serwis działa na Cloudflare Pages. Jak każdy host, Cloudflare przetwarza techniczne dane połączenia (np. adres IP) w celu dostarczenia strony i ochrony przed atakami. Zob. <a href='https://www.cloudflare.com/privacypolicy/' target='_blank' rel='noopener noreferrer'>politykę prywatności Cloudflare</a>.</li><li><strong>Twoje prawa (RODO).</strong> Ponieważ serwis nie zbiera danych osobowych, po naszej stronie nie ma czego udostępniać, poprawiać ani usuwać. Zachowujesz prawa wynikające z RODO i możesz wnieść skargę do <a href='https://uodo.gov.pl/' target='_blank' rel='noopener noreferrer'>PUODO</a>.</li><li><strong>Dlaczego nie ma pytania o zgodę.</strong> Powyższa pamięć lokalna jest niezbędna do świadczenia funkcji, o którą prosisz, więc zgodnie z przepisami ePrivacy nie wymaga zgody. Ta informacja ma charakter informacyjny.</li></ul>",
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

  // Polish typography: one-letter words (a, i, o, u, w, z) never stay alone at the end of a line.
  const glue = (x) => x.replace(/(^|[\s(„])([aiouwz]) (?=\S|$)/gi, "$1$2\u00a0");
  const text = (key) => {
    const s = STR[lang][key];
    return lang !== "pl" || s == null ? s : s.replace(/<[^>]*>|[^<]+/g, (m) => (m[0] === "<" ? m : glue(glue(m))));
  };

  // Justified paragraphs (class "even", About page): Chrome and Edge cannot hyphenate Polish, so the longer words carry soft hyphens.
  // After changing such a text add its long words here; a word that is not on the list simply stays in one piece.
  const BREAKS = {};
  ("apli-kacji pow-stała pow-stało pow-stał potrze-bowa-liśmy spot-kania dzie-siątki ter-minów wszyst-kich zało-żyć dla-tego zgadu-jemy " +
   "prze-szka-dza pracu-jemy naj-pierw popra-wiamy zespo-łem cyber-bez-pie-czeń-stwo two-rzenie opro-gra-mo-wania projek-tujemy budu-jemy " +
   "wdra-żamy zaw-sze rozma-wiasz któ-rzy pro-dukt dopie-ro począ-tek tes-tów pyta-nie dało-by upro-ścić odpo-wiemy mai-lem może-cie zgło-sić").split(" ").forEach((w) => { BREAKS[w.replace(/-/g, "")] = w.split("-"); });
  const soft = (x) => x.replace(/\p{L}{5,}/gu, (w) => {
    let i = 0;
    return (BREAKS[w.toLowerCase()] || [w]).map((part) => w.slice(i, (i += part.length))).join("\u00ad");
  }).replace(/\be-(?=mail)/gi, "$&\u2060"); // "e-mail" stays on one line

  function apply() {
    document.documentElement.lang = lang;
    const btn = document.getElementById("btn-lang");
    // The button shows the language you can switch TO (EN page → "PL", PL page → "EN").
    if (btn) { btn.textContent = lang === "pl" ? "EN" : "PL"; btn.title = STR[lang].aria_lang; }
    document.querySelectorAll("[data-i18n]").forEach((el) => {
      const s = text(el.dataset.i18n);
      if (s == null) return;
      if (s.indexOf("<") >= 0) el.innerHTML = s; else el.textContent = el.classList.contains("even") ? soft(s) : s;  // notice text carries markup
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
    document.querySelectorAll("a.card[href], a.row[href]").forEach((a) => {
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
    let asked = isLight(); // the page itself changes with the next frame, a second click may come sooner
    if (btn) btn.addEventListener("click", () => {
      const light = (asked = !asked);
      try { localStorage.setItem(THEME_KEY, light ? "light" : "dark"); } catch { /* this page only */ }
      const calm = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      if (document.startViewTransition && !calm) document.startViewTransition(() => setTheme(light)).ready.catch(() => {}); else setTheme(light);
    });
    // Changed meanwhile on a product page or in another tab.
    const sync = () => {
      let t = null;
      try { t = localStorage.getItem(THEME_KEY); } catch { /* ignore */ }
      if ((t === "light" || t === "dark") && (t === "light") !== isLight()) setTheme((asked = t === "light"));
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
        document.querySelectorAll(".mail-note").forEach((n) => n.replaceChildren());
      });

    // E-mail buttons (About page): the message is only prepared in the visitor's own mail app, nothing is sent or stored here.
    const address = ["k.holda", "silsense.pl"].join("@");
    document.querySelectorAll("[data-mailto]").forEach((b) => b.addEventListener("click", () => {
      const k = "mail_" + b.dataset.mailto;
      const a = document.createElement("a");
      a.href = "mailto:" + address + "?subject=" + encodeURIComponent(STR[lang][k]) + "&body=" + encodeURIComponent(STR[lang][k + "_b"]);
      a.textContent = address;
      b.closest("section").querySelector(".mail-note").replaceChildren(STR[lang].mail_note + " ", a);
      if (!b.hasAttribute("data-preview")) location.href = a.href; // data-preview: page checks only
    }));

    // Phones have no hover, so the picture in the middle of the screen plays its little scene instead.
    if (window.matchMedia && window.matchMedia("(hover: none)").matches && "IntersectionObserver" in window) {
      const io = new IntersectionObserver((seen) => seen.forEach((e) => {
        e.target.parentElement.classList.toggle("live", e.isIntersecting);
      }), { rootMargin: "-42% 0px -42% 0px" });
      document.querySelectorAll(".card__art, .poster__art").forEach((el) => io.observe(el));
    }

    // Coming back with the browser's Back button: the page still has the clicked link in focus and still thinks the mouse
    // is over that stage. A link clicked with the mouse loses focus on the way out (a keyboard user keeps the place),
    // and all stages rest until the mouse moves or a key is pressed (asking which one is under the mouse here is too early).
    addEventListener("pagehide", () => {
      const a = document.activeElement;
      if (a && a.closest(".poster, .card") && !a.matches(":focus-visible")) a.blur();
    });
    addEventListener("pageshow", (e) => {
      if (!e.persisted) return;
      const stages = document.querySelectorAll(".poster, .card");
      const rest = (on) => stages.forEach((el) => el.classList.toggle("rest", on));
      rest(true);
      for (const t of ["pointermove", "keydown"]) addEventListener(t, () => rest(false), { once: true });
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
