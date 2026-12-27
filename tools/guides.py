"""Texts of the comparison pages (/guides/) and of llms.txt. tools/ai.py builds the files from them.

Rules for these texts:
- one page per real question, never a page per keyword;
- the answer comes first, and it names the cases where another tool is the better choice;
- every fact about another product comes from its own page (see "sources") and carries the date in CHECKED;
  what we did not find there is called "not mentioned", never "missing";
- nothing here may promise more than the product page does.

Markup inside texts: [text](address) and `code`.
"""

CHECKED = "2026-12-27"

# Short facts for llms.txt and for the structured data of the product pages.
PRODUCTS = [
    {
        "name": "AssPainer (Męczydupek)",
        "en": "/meczydupek/en/", "pl": "/meczydupek/",
        "fact": "Self-hosted Discord bot for teams on Jira Cloud. Reminds people before a task starts and before it is due, counted in "
                "working days, escalates overdue work, posts a brief before each meeting and a summary every Friday, and updates Jira "
                "from slash commands. An optional local AI model (Ollama) answers questions about the project from Jira and your "
                "documents, with sources; nothing goes to an outside AI service. Runs in Docker on Linux or Windows (WSL2), works with "
                "Jira Cloud Free, speaks English or Polish. Source code is public. Free for noncommercial use, companies need a licence.",
        "code": "https://github.com/caspar-11-code/meczydupek",
        "status": "available",
    },
    {
        "name": "MioCanto",
        "en": "/miocanto/", "pl": "/miocanto/pl/",
        "fact": "Windows program for choir singers. Reads choir sheet music from a photo or a PDF, takes out one voice (soprano, alto, "
                "tenor or bass) and makes practice recordings at normal and slow tempo, a clean score and a video for the phone. "
                "Works offline on your own computer, no account. Speaks English and Polish. Free for noncommercial use, "
                "companies need a licence.",
        "code": "https://github.com/caspar-11-code/miocanto",
        "status": "beta, free download",
    },
    {
        "name": "Acceptry",
        "en": "/acceptry/en/", "pl": "/acceptry/",
        "fact": "Checks what an AI coding agent said about its work against the session log and shows which claims are proven, which are "
                "not and what nobody checked, for example tests that ran before the last change in the code. Fixed rules, no AI model. "
                "Reads Claude Code logs, tested on Windows 11, runs locally and sends nothing out.",
        "status": "installed together with the customer, no public download yet",
        "data": {
            "@type": "SoftwareApplication", "name": "Acceptry", "applicationCategory": "DeveloperApplication",
            "operatingSystem": "Windows 11",
            "description": {
                "en": "Compares what an AI coding agent said about its work with the session log and shows what is proven, what is not and "
                      "what nobody checked. Runs on your own computers and sends nothing out.",
                "pl": "Porównuje to, co agent AI napisał o swojej pracy, z zapisem sesji i pokazuje, co jest potwierdzone, co nie, a czego "
                      "nikt nie sprawdził. Działa na Waszych komputerach i niczego nie wysyła."},
        },
        "folder": {"en": "acceptry/en/index.html", "pl": "acceptry/index.html"},
    },
    {
        "name": "SHAFFÈ",
        "en": "/shaffe/en/", "pl": "/shaffe/",
        "fact": "Capsule wardrobe app for Android. You describe the occasion in one sentence and it puts together three outfits from the "
                "clothes you already own, matched to the weather, the dress code and your colouring, each with a short reason. "
                "Menswear first. No account, no ads, photos stay on the phone.",
        "status": "in testing, not in the store yet",
        "data": {
            "@type": "MobileApplication", "name": "SHAFFÈ", "applicationCategory": "LifestyleApplication", "operatingSystem": "Android",
            "description": {
                "en": "Capsule wardrobe app: describe the occasion and it picks outfits from the clothes you already own, for the weather, "
                      "the dress code and your colouring. No account, photos stay on the phone. In testing before the first public version.",
                "pl": "Szafa kapsułowa z ubrań, które już masz: opisujesz okazję, a aplikacja dobiera komplet pod pogodę, dress code i typ "
                      "urody. Bez konta, zdjęcia zostają na telefonie. W testach przed pierwszą publiczną wersją."},
        },
        "folder": {"en": "shaffe/en/index.html", "pl": "shaffe/index.html"},
    },
]

GAMES = [
    ("Two Buttons Dilemma", "https://twobuttons.gamestheory.org/", "one choice, two buttons, live results: a social experiment from game theory"),
    ("CANDLE", "https://candles.gamestheory.org/", "a daily chart-reading puzzle"),
    ("Wind Tunnel", "https://tunnel.gamestheory.org/", "draw a shape and watch the air flow around it"),
    ("Morse Trainer", "https://morse.gamestheory.org/", "learn Morse code with one button"),
]

GUIDES = [
    # ------------------------------------------------------------------ AssPainer 1
    {
        "product": "/meczydupek/",
        "en": {
            "slug": "jira-deadline-reminders-discord",
            "title": "Jira deadline reminders on Discord: five ways compared",
            "description": "Jira automation with a webhook, Chatline, Discord for Jira & JSM, MyJiraBot or the self-hosted AssPainer: what each one does, "
                           "where it runs, what it costs and when to choose it.",
            "ours": "AssPainer", "url": "/meczydupek/en/",
            "answer": [
                "If you need one or two simple reminders, a scheduled Jira automation that posts to a Discord webhook is enough and needs no new tool.",
                "If a morning list of overdue and soon due work on a channel will do, take Chatline from the Atlassian Marketplace. To work with "
                "tickets inside Discord, take Discord for Jira & JSM.",
                "If deadlines keep slipping and you want each person reminded in advance, overdue work passed on and a brief before every meeting, "
                "on your own server, that is what we built AssPainer for.",
            ],
            "columns": ["", "Runs on", "Good at", "Keep in mind", "Price"],
            "rows": [
                ["Jira automation + Discord webhook", "Jira Cloud", "A rule on a schedule finds issues with a JQL query and sends a message to a channel.",
                 "You build and maintain every rule and message. The Free plan has 100 rule runs a month for the whole site, Standard has 1,700.",
                 "Part of Jira"],
                ["[Chatline](https://marketplace.atlassian.com/apps/3038000897/chatline-discord-notifications-for-jira) (YTI Digital)", "Atlassian’s cloud (Forge)",
                 "A daily digest on a channel: what changed, what is overdue, what is due soon. A filter for each channel. No bot to invite, only a webhook.",
                 "Writes to channels, not to people. It only reads Jira, so nobody updates tasks from Discord.", "Free for up to 10 users"],
                ["[Discord for Jira & JSM](https://marketplace.atlassian.com/apps/1229335/discord-for-jira) (Firnity)", "The vendor’s cloud",
                 "Alerts you can act on in Discord, support tickets in private threads, scheduled summaries, direct messages about issues you watch.",
                 "Reminders to a person before a due date are not mentioned in its listing.", "$5 a month for up to 10 users, with a free trial"],
                ["[MyJiraBot](https://marketplace.atlassian.com/apps/1232519/discord-integration-for-jira-by-redwerk) (Redwerk)", "The vendor’s cloud",
                 "Notifications per channel, looking up issues, reports once a day, week or month. Works with Jira Cloud, Server and Data Center.",
                 "Reminders before a due date are not mentioned in its listing.", "Free"],
                ["[AssPainer](/meczydupek/en/) (ours)", "Your own server, in Docker",
                 "Reminders before the start and the due date in working days, escalation of overdue work, a brief before each meeting, a Friday summary, "
                 "Jira commands and optional local AI.",
                 "Jira Cloud only. Someone has to run a container. One language per installation, English or Polish.",
                 "Free for noncommercial use, companies buy a licence"],
            ],
            "sections": [
                ("When another tool is the better choice", [
                    "You use Jira Server or Data Center: MyJiraBot supports them, AssPainer does not.",
                    "You run customer support on Discord: Discord for Jira & JSM opens tickets and private threads, AssPainer does not.",
                    "Nobody on the team wants to look after a server: take one of the cloud apps or the automation.",
                    "You are a small team and one list a day is enough: Chatline is free for up to 10 users and takes a few minutes to set up.",
                ]),
                ("What AssPainer does about deadlines", [
                    "By default it writes a week before the due date, two working days before and on the day. Every interval can be changed.",
                    "It knows weekends and public holidays, and writes only within working hours.",
                    "Work overdue for a set number of days goes to the person who leads that area.",
                    "An hour before the team meeting it posts what is in progress, done, overdue, blocked and waiting for a decision.",
                    "People answer from Discord: `/done`, `/blocked`, `/reschedule`, `/my-tasks`. Moving a deadline stays with people.",
                    "It starts in shadow mode, where only the coordinator sees the messages, so you can check it before the team does.",
                ]),
                ("What you need to run it", [
                    "Docker on Linux, or Windows with WSL2, and a Jira Cloud site. The Free plan is enough: the bot uses a service account, which takes no user seat.",
                    "A Discord bot token. The bot only makes outgoing connections, so there are no ports to open.",
                    "A graphics card only if you want the AI part to answer quickly. Reminders work without any model.",
                ]),
            ],
            "faq": [
                ("Can Jira send due date reminders to Discord on its own?",
                 "Yes, with a scheduled automation rule that sends a web request to a Discord webhook. You write the query and the message yourself, "
                 "and each run that does something counts towards the monthly limit of your plan."),
                ("Is there a self-hosted Jira bot for Discord?",
                 "AssPainer is one: the code is public and it runs in Docker on your own server. There are also smaller open source bots on GitHub, most of them not changed for years. "
                 "Check the date of their last change before you rely on one."),
                ("Does it work with the free Jira Cloud plan?", "Yes. We run it on Jira Cloud Free ourselves, for a team of 12 people."),
                ("Can it write to Slack or Microsoft Teams?",
                 "Discord is ready today. Slack, Microsoft Teams and other company chats are connected as an individual deployment."),
            ],
            "sources": [
                ("Atlassian: automation triggers", "https://support.atlassian.com/cloud-automation/docs/jira-automation-triggers/"),
                ("Atlassian: Jira plans", "https://www.atlassian.com/software/jira/guides/more/jira-editions"),
                ("Discord: webhooks", "https://docs.discord.com/developers/resources/webhook"),
                ("MyJiraBot: questions and answers", "https://myjirabot.com/faq"),
                ("AssPainer: source code", "https://github.com/caspar-11-code/meczydupek"),
            ],
        },
        "pl": {
            "slug": "przypomnienia-o-terminach-jira-discord",
            "title": "Przypomnienia o terminach z Jiry na Discordzie: porównanie pięciu sposobów",
            "description": "Automatyzacja Jiry z webhookiem, Chatline, Discord for Jira & JSM, MyJiraBot albo Męczydupek na własnym serwerze: co robi każde "
                           "rozwiązanie, gdzie działa, ile kosztuje i kiedy je wybrać.",
            "ours": "Męczydupek", "url": "/meczydupek/",
            "answer": [
                "Jeśli wystarczą jedno lub dwa proste przypomnienia, ustaw w Jirze automatyzację, która według harmonogramu wysyła wiadomość na webhook Discorda. "
                "Nie potrzebujesz nowego narzędzia.",
                "Jeśli wystarczy poranna lista zadań po terminie i z bliskim terminem na kanale, weź Chatline z Atlassian Marketplace. Do obsługi zgłoszeń "
                "na Discordzie wybierz Discord for Jira & JSM.",
                "Jeśli terminy uciekają, a każda osoba ma dostawać przypomnienia z wyprzedzeniem, zespół brief przed spotkaniem, i to wszystko z własnego "
                "serwera, właśnie do tego zrobiliśmy Męczydupka.",
            ],
            "columns": ["", "Gdzie działa", "W czym jest dobre", "O czym pamiętać", "Cena"],
            "rows": [
                ["Automatyzacja Jiry + webhook Discorda", "Jira Cloud", "Reguła z harmonogramem wyszukuje zadania zapytaniem JQL i wysyła wiadomość na kanał.",
                 "Każdą regułę i treść wiadomości tworzysz i utrzymujesz samodzielnie. Plan Free ma 100 uruchomień reguł miesięcznie na całą witrynę, Standard 1700.",
                 "W cenie Jiry"],
                ["[Chatline](https://marketplace.atlassian.com/apps/3038000897/chatline-discord-notifications-for-jira) (YTI Digital)", "Chmura Atlassiana (Forge)",
                 "Codzienne zestawienie na kanale: co się zmieniło, co jest po terminie, a co ma bliski termin. Osobny filtr dla każdego kanału. Bez zapraszania bota, wystarczy webhook.",
                 "Pisze na kanały, a nie do osób. Jirę tylko odczytuje, więc zadań nie zmienia się z Discorda.", "Do 10 użytkowników za darmo"],
                ["[Discord for Jira & JSM](https://marketplace.atlassian.com/apps/1229335/discord-for-jira) (Firnity)", "Chmura producenta",
                 "Powiadomienia, na które można zareagować na Discordzie, zgłoszenia w prywatnych wątkach, zaplanowane podsumowania, wiadomości prywatne "
                 "o obserwowanych zadaniach.",
                 "Opis aplikacji nie wspomina o przypominaniu konkretnym osobom przed terminem.", "5 USD miesięcznie do 10 użytkowników, z okresem próbnym"],
                ["[MyJiraBot](https://marketplace.atlassian.com/apps/1232519/discord-integration-for-jira-by-redwerk) (Redwerk)", "Chmura producenta",
                 "Powiadomienia ustawiane osobno dla kanałów, wyszukiwanie zadań, raporty raz dziennie, raz w tygodniu lub raz w miesiącu. Działa z Jira Cloud, Server "
                 "i Data Center.",
                 "Opis aplikacji nie wspomina o przypomnieniach przed terminem.", "Darmowa"],
                ["[Męczydupek](/meczydupek/) (nasz)", "Twój serwer, w Dockerze",
                 "Przypomnienia przed startem i przed terminem liczone w dniach roboczych, przekazywanie zaległości dalej, brief przed spotkaniem, piątkowe "
                 "podsumowanie, komendy do Jiry i opcjonalne lokalne AI.",
                 "Tylko Jira Cloud. Ktoś musi uruchomić kontener. Jeden język na instalację: polski albo angielski.",
                 "Niekomercyjnie za darmo, firmy kupują licencję"],
            ],
            "sections": [
                ("Kiedy lepiej wybrać coś innego", [
                    "Macie Jira Server albo Data Center: MyJiraBot je obsługuje, Męczydupek nie.",
                    "Prowadzicie na Discordzie obsługę klientów: Discord for Jira & JSM zakłada zgłoszenia i prywatne wątki, Męczydupek nie.",
                    "Nikt w zespole nie chce opiekować się serwerem: weźcie jedną z aplikacji w chmurze albo automatyzację.",
                    "Jesteście małym zespołem i wystarczy jedna lista dziennie: Chatline jest darmowy do 10 użytkowników i ustawia się go w kilka minut.",
                ]),
                ("Jak Męczydupek pilnuje terminów", [
                    "Domyślnie pisze tydzień przed terminem, dwa dni robocze przed nim i w dniu terminu. Każdy odstęp można zmienić.",
                    "Zna weekendy i święta, a pisze tylko w godzinach pracy.",
                    "Zadanie zaległe od ustalonej liczby dni trafia do osoby, która prowadzi dany obszar.",
                    "Godzinę przed spotkaniem zespołu pokazuje, co jest w toku, gotowe, po terminie, zablokowane i co czeka na decyzję.",
                    "Zespół odpowiada komendami na Discordzie, bez otwierania Jiry. O przesunięciu terminu decydują ludzie.",
                    "Zaczyna w trybie cienia: wiadomości widzi tylko koordynator, więc można go sprawdzić, zanim zobaczy go zespół.",
                ]),
                ("Co jest potrzebne, żeby go uruchomić", [
                    "Docker na Linuksie albo Windows z WSL2 oraz Jira Cloud. Wystarczy plan Free: bot używa konta usługi, które nie zajmuje miejsca użytkownika.",
                    "Token bota na Discordzie. Bot sam nawiązuje wszystkie połączenia, więc nie trzeba otwierać portów.",
                    "Karta graficzna tylko wtedy, gdy AI ma odpowiadać szybko. Przypomnienia działają bez żadnego modelu.",
                ]),
            ],
            "faq": [
                ("Czy Jira sama wyśle na Discorda przypomnienie o terminie?",
                 "Tak, przez automatyzację z harmonogramem, która wysyła żądanie na webhook Discorda. Zapytanie i treść wiadomości piszesz samodzielnie, "
                 "a każde uruchomienie, które coś zrobiło, liczy się do miesięcznego limitu planu."),
                ("Czy jest bot Jiry na Discorda, którego można postawić u siebie?",
                 "Męczydupek jest takim botem: kod jest publiczny i działa w Dockerze na Twoim serwerze. Na GitHubie są też mniejsze boty open source, większość niezmieniana od lat. "
                 "Przed użyciem sprawdź, kiedy ostatnio je zmieniano."),
                ("Czy działa z darmowym planem Jira Cloud?", "Tak. Sami używamy go na Jira Cloud Free, w zespole 12 osób."),
                ("Czy może pisać na Slacku albo w Microsoft Teams?",
                 "Discord jest gotowy od razu. Slacka, Microsoft Teams i inne komunikatory firmowe podłączamy w ramach indywidualnego wdrożenia."),
            ],
            "sources": [
                ("Atlassian: wyzwalacze automatyzacji", "https://support.atlassian.com/cloud-automation/docs/jira-automation-triggers/"),
                ("Atlassian: plany Jiry", "https://www.atlassian.com/software/jira/guides/more/jira-editions"),
                ("Discord: webhooki", "https://docs.discord.com/developers/resources/webhook"),
                ("MyJiraBot: pytania i odpowiedzi", "https://myjirabot.com/faq"),
                ("Męczydupek: kod źródłowy", "https://github.com/caspar-11-code/meczydupek"),
            ],
        },
    },
    # ------------------------------------------------------------------ AssPainer 2
    {
        "product": "/meczydupek/",
        "en": {
            "slug": "ask-jira-local-ai",
            "title": "Ask questions about your Jira project with AI: cloud or your own server",
            "description": "Atlassian Rovo, Onyx and AssPainer compared: where the data goes, what each one can read, what you need to run it "
                           "and which team it suits.",
            "ours": "AssPainer", "url": "/meczydupek/en/",
            "answer": [
                "If your company already pays for Jira Standard or higher and Atlassian’s cloud is fine for your data, start with Rovo: there is nothing to install.",
                "If you want one search over many company tools on your own servers, look at Onyx, which connects to more than 50 applications.",
                "If you want a small bot that answers on Discord from Jira and one folder of documents, with a model that never leaves your server, look at AssPainer.",
            ],
            "columns": ["", "Where the data goes", "What it reads", "Where you ask", "What you need"],
            "rows": [
                ["[Atlassian Rovo](https://www.atlassian.com/software/rovo)", "Atlassian’s cloud", "Jira, Confluence and connected apps",
                 "In Atlassian apps, on the desktop, on the phone, in the browser",
                 "A Standard, Premium or Enterprise Cloud plan. Billing by usage above the included allowance since 3 December 2026."],
                ["[Onyx](https://github.com/onyx-dot-app/onyx)", "Your own servers or Onyx Cloud", "More than 50 applications, Jira and Confluence among them",
                 "Web and desktop app, Slack and Discord bot", "A server for its services and a model: a self-hosted one such as Ollama, or an outside provider"],
                ["[AssPainer](/meczydupek/en/) (ours)", "Your own server", "Jira tasks and decisions, and one folder of documents approved by an admin",
                 "On Discord, with `/ask`", "Docker and Ollama. A graphics card makes the answers faster."],
            ],
            "sections": [
                ("When another tool is the better choice", [
                    "You are on Jira Standard or higher and want AI inside Jira itself: Rovo.",
                    "Knowledge is spread over Google Drive, Confluence, GitHub and e-mail: Onyx has the connectors, AssPainer reads only Jira and files.",
                    "You do not need reminders and meeting briefs, only search: AssPainer would be more than you want.",
                ]),
                ("How AssPainer answers", [
                    "Every night it indexes tasks, decisions with their outcomes and ideas from Jira, plus the documents an admin approved.",
                    "The answer comes only from the fragments it found, with the Jira key or the file name. If nothing is there, it says so.",
                    "The default model is Bielik 11B, made for Polish, with bge-m3 for search. You can set any other model that Ollama runs.",
                    "The model is loaded on the first question and released after 20 minutes of quiet, so the graphics card is free for other work.",
                    "The AI has no tools: it cannot change anything in Jira.",
                ]),
            ],
            "faq": [
                ("Can I use AI on Jira data without sending it to OpenAI?",
                 "Yes. Onyx and AssPainer both work with models you host yourself. With AssPainer the only outside services are Jira and Discord."),
                ("Does Rovo work on the free Jira plan?",
                 "According to Atlassian, Rovo is for customers on Standard, Premium and Enterprise Cloud plans. AssPainer works with Jira Cloud Free."),
                ("Is a graphics card required?", "No. Ollama can run on a processor, only slower. The rest of AssPainer uses no model at all."),
            ],
            "sources": [
                ("Atlassian: Rovo", "https://www.atlassian.com/software/rovo"),
                ("Onyx: connectors", "https://docs.onyx.app/admins/connectors/official/jira"),
                ("Onyx: source code", "https://github.com/onyx-dot-app/onyx"),
                ("AssPainer: source code", "https://github.com/caspar-11-code/meczydupek"),
            ],
        },
        "pl": {
            "slug": "pytania-do-jiry-lokalne-ai",
            "title": "Jak pytać AI o projekt w Jirze: w chmurze czy na własnym serwerze",
            "description": "Porównanie Atlassian Rovo, Onyx i Męczydupka: dokąd trafiają dane, co każde narzędzie czyta, czego potrzebuje i dla jakiego "
                           "zespołu się nadaje.",
            "ours": "Męczydupek", "url": "/meczydupek/",
            "answer": [
                "Jeśli firma płaci już za Jirę Standard lub wyższą, a dane mogą być w chmurze Atlassiana, zacznij od Rovo: niczego nie trzeba instalować.",
                "Jeśli chcesz jednej wyszukiwarki po wielu firmowych narzędziach na własnych serwerach, sprawdź Onyx, który łączy się z ponad 50 aplikacjami.",
                "Jeśli wystarczy mały bot, który odpowiada na Discordzie na podstawie Jiry i jednego folderu dokumentów, a model ma działać tylko na Twoim "
                "serwerze, sprawdź Męczydupka.",
            ],
            "columns": ["", "Dokąd trafiają dane", "Co czyta", "Gdzie się pyta", "Co jest potrzebne"],
            "rows": [
                ["[Atlassian Rovo](https://www.atlassian.com/software/rovo)", "Chmura Atlassiana", "Jira, Confluence i podłączone aplikacje",
                 "W aplikacjach Atlassiana, na komputerze, w telefonie, w przeglądarce",
                 "Plan Cloud Standard, Premium lub Enterprise. Od 3 grudnia 2026 użycie ponad pakiet w planie jest płatne."],
                ["[Onyx](https://github.com/onyx-dot-app/onyx)", "Własne serwery albo Onyx Cloud", "Ponad 50 aplikacji, w tym Jira i Confluence",
                 "Aplikacja w przeglądarce i na komputer, bot na Slacku i Discordzie", "Serwer na jego usługi i model: własny, na przykład przez Ollamę, albo zewnętrzny"],
                ["[Męczydupek](/meczydupek/) (nasz)", "Własny serwer", "Zadania i decyzje z Jiry oraz jeden folder dokumentów zatwierdzonych przez administratora",
                 "Na Discordzie, komendą", "Docker i Ollama. Z kartą graficzną odpowiada szybciej."],
            ],
            "sections": [
                ("Kiedy lepiej wybrać coś innego", [
                    "Macie Jirę Standard lub wyższą i chcecie AI w samej Jirze: Rovo.",
                    "Wiedza jest rozrzucona po Dysku Google, Confluence, GitHubie i poczcie: Onyx ma do nich połączenia, Męczydupek czyta tylko Jirę i pliki.",
                    "Potrzebujecie samej wyszukiwarki, bez przypomnień i briefów: Męczydupek będzie na wyrost.",
                ]),
                ("Jak odpowiada Męczydupek", [
                    "Co noc indeksuje z Jiry zadania, decyzje z wynikami i pomysły, a do tego dokumenty zatwierdzone przez administratora.",
                    "Odpowiada tylko na podstawie znalezionych fragmentów i podaje klucz z Jiry albo nazwę pliku. Gdy nic nie znajdzie, mówi o tym wprost.",
                    "Domyślnym modelem jest polski Bielik 11B, a wyszukuje bge-m3. Można ustawić każdy inny model, który działa w Ollamie.",
                    "Model wczytuje się przy pierwszym pytaniu i zwalnia kartę po 20 minutach ciszy, więc jest ona wolna do innej pracy.",
                    "AI nie ma żadnych narzędzi: niczego nie zmieni w Jirze.",
                ]),
            ],
            "faq": [
                ("Czy można używać AI na danych z Jiry bez wysyłania ich do OpenAI?",
                 "Tak. Onyx i Męczydupek działają z modelami na własnym serwerze. Przy Męczydupku jedyne usługi z zewnątrz to Jira i Discord."),
                ("Czy Rovo działa w darmowym planie Jiry?",
                 "Według Atlassiana Rovo jest dla klientów planów Cloud Standard, Premium i Enterprise. Męczydupek działa z Jira Cloud Free."),
                ("Czy karta graficzna jest konieczna?", "Nie. Ollama działa też na procesorze, tylko wolniej. Reszta Męczydupka w ogóle nie używa modelu."),
            ],
            "sources": [
                ("Atlassian: Rovo", "https://www.atlassian.com/software/rovo"),
                ("Onyx: połączenia", "https://docs.onyx.app/admins/connectors/official/jira"),
                ("Onyx: kod źródłowy", "https://github.com/onyx-dot-app/onyx"),
                ("Męczydupek: kod źródłowy", "https://github.com/caspar-11-code/meczydupek"),
            ],
        },
    },
    # ------------------------------------------------------------------ MioCanto
    {
        "product": "/miocanto/",
        "en": {
            "slug": "learn-choir-part-from-sheet-music-photo",
            "title": "Learn your choir part from a photo of the sheet music: programs compared",
            "description": "PlayScore, Cantora, Audiveris with MuseScore and MioCanto: which one reads choir music from a photo or PDF, plays only your "
                           "voice, works on your device and what it costs.",
            "ours": "MioCanto", "url": "/miocanto/",
            "answer": [
                "On an iPhone or iPad, try Cantora or PlayScore 2: you take a photo and hear your voice on the same device.",
                "On a Windows computer you can choose between PlayScore for Windows and MioCanto. PlayScore plays the score on the screen. MioCanto makes files "
                "you keep: recordings of your part at normal and slow tempo, a clean score and a video for the phone.",
                "If you want full control and do not mind correcting notes by hand, use the free Audiveris together with MuseScore.",
            ],
            "columns": ["", "Works on", "What you get", "Keep in mind", "Price"],
            "rows": [
                ["[PlayScore 2](https://www.playscore.co/) and [PlayScore for Windows](https://www.playscore.co/playscore-for-windows/)", "Phone, tablet, Windows",
                 "Plays scores from a photo or PDF, reads SATB systems, plays only your part or everything else, exports MusicXML.",
                 "Playback takes place in the app.", "Free player, subscription for the rest"],
                ["[Cantora](https://apps.apple.com/us/app/id6830632406)", "iPhone and iPad (iOS 18 or later)",
                 "Choir mode with your voice in front, correcting notes, export to MusicXML, MIDI and PDF.",
                 "Printed music only. The first piece in choir mode is free.", "$4.99 a month, $29.99 a year or $79.99 once"],
                ["[Audiveris](https://github.com/Audiveris/audiveris) + MuseScore", "Windows, macOS, Linux",
                 "Audiveris turns a scan into MusicXML. In MuseScore you correct it, and solo or mute single voices.",
                 "Two programs and the most work by hand. Download Audiveris only from its GitHub page: its authors warn about fake sites.", "Free, open source"],
                ["[MioCanto](/miocanto/) (ours)", "Windows 10 and 11",
                 "Takes one voice out of a photo or PDF and makes recordings at normal and slow tempo, a clean score and a phone video. Marks measures that look wrong.",
                 "A beta version. It does not read the lyrics from the photo, but you can paste a verse yourself.", "Free for noncommercial use"],
            ],
            "sections": [
                ("When another program is the better choice", [
                    "You have only a phone or a Mac: MioCanto will not run there.",
                    "You want to follow the notes on the screen while the whole choir plays: PlayScore and Cantora do that, MioCanto gives you files.",
                    "You need to rewrite or arrange the score: use MuseScore.",
                ]),
                ("How accurate MioCanto is", [
                    "In four real choir pieces it read all 102 alto measures correctly. In a fifth, an old and very dense print, about three quarters.",
                    "We tuned the program on these pieces, so expect a little less on yours. No program reads music from a photo without mistakes, "
                    "so compare the result with the page before you learn it.",
                ]),
                ("What it works like in practice", [
                    "Take a photo of the pages or open a PDF, and choose your voice: soprano, alto, tenor or bass.",
                    "Check the measures the program marked, then save the recordings. The phone video shows the notes and plays them.",
                    "Photos are read on your computer. There is no account, and after installing the reading add-on it works offline.",
                ]),
            ],
            "faq": [
                ("Is there a free program that plays my choir part from a photo?",
                 "MioCanto is free for noncommercial use on Windows, also in an amateur choir. Audiveris with MuseScore is free on every system, with more work by hand."),
                ("Can I practise at a slower tempo?", "Yes. MioCanto saves a slow recording next to the normal one. PlayScore and Cantora change the tempo while playing."),
                ("Does it read handwritten music?",
                 "Handwriting is hard for every program here, and Cantora says it reads only printed music. MioCanto can prepare pictures and instructions for the AI chat you already use, "
                 "which sometimes copes better. That step is optional."),
            ],
            "sources": [
                ("PlayScore", "https://www.playscore.co/"),
                ("Cantora in the App Store", "https://apps.apple.com/us/app/id6830632406"),
                ("Audiveris", "https://github.com/Audiveris/audiveris"),
                ("MuseScore: mixer", "https://musescore.org/en/handbook/4/mixer"),
                ("MioCanto: source code and download", "https://github.com/caspar-11-code/miocanto"),
            ],
        },
        "pl": {
            "slug": "nauka-partii-choralnej-ze-zdjecia-nut",
            "title": "Nauka partii chóralnej ze zdjęcia nut: porównanie programów",
            "description": "PlayScore, Cantora, Audiveris z MuseScore i MioCanto: co czyta nuty chóralne ze zdjęcia lub PDF, zagra tylko Twój głos, działa "
                           "na Twoim urządzeniu i ile kosztuje.",
            "ours": "MioCanto", "url": "/miocanto/pl/",
            "answer": [
                "Na iPhonie lub iPadzie wypróbuj Cantorę albo PlayScore 2: robisz zdjęcie i słyszysz swój głos na tym samym urządzeniu.",
                "Na komputerze z Windows do wyboru są PlayScore for Windows i MioCanto. PlayScore gra nuty na ekranie. MioCanto robi pliki, które zostają u Ciebie: "
                "nagrania Twojej partii w zwykłym i wolnym tempie, czyste nuty i film na telefon.",
                "Jeśli chcesz mieć pełną kontrolę i nie przeszkadza Ci ręczne poprawianie nut, użyj darmowego Audiveris razem z MuseScore.",
            ],
            "columns": ["", "Na czym działa", "Co dostajesz", "O czym pamiętać", "Cena"],
            "rows": [
                ["[PlayScore 2](https://www.playscore.co/) i [PlayScore for Windows](https://www.playscore.co/playscore-for-windows/)", "Telefon, tablet, Windows",
                 "Gra nuty ze zdjęcia lub PDF, czyta układy na cztery głosy, gra tylko Twoją partię albo wszystko oprócz niej, eksportuje MusicXML.",
                 "Słuchasz w aplikacji.", "Darmowy odtwarzacz, reszta w abonamencie"],
                ["[Cantora](https://apps.apple.com/us/app/id6830632406)", "iPhone i iPad (iOS 18 lub nowszy)",
                 "Tryb chóralny z Twoim głosem na pierwszym planie, poprawianie nut, eksport do MusicXML, MIDI i PDF.",
                 "Tylko nuty drukowane. Pierwszy utwór w trybie chóralnym jest za darmo.", "4,99 USD miesięcznie, 29,99 USD rocznie albo 79,99 USD raz"],
                ["[Audiveris](https://github.com/Audiveris/audiveris) + MuseScore", "Windows, macOS, Linux",
                 "Audiveris zamienia skan na MusicXML. W MuseScore poprawiasz nuty i wyciszasz pozostałe głosy.",
                 "Dwa programy i najwięcej ręcznej pracy. Audiveris pobieraj tylko z jego strony na GitHubie: autorzy ostrzegają przed fałszywymi stronami.",
                 "Za darmo, open source"],
                ["[MioCanto](/miocanto/pl/) (nasz)", "Windows 10 i 11",
                 "Wyjmuje jeden głos ze zdjęcia lub PDF i robi nagrania w zwykłym i wolnym tempie, czyste nuty i film na telefon. Zaznacza takty, które wyglądają podejrzanie.",
                 "Wersja beta. Nie odczytuje słów ze zdjęcia, ale zwrotkę można wkleić.", "Niekomercyjnie za darmo"],
            ],
            "sections": [
                ("Kiedy lepiej wybrać inny program", [
                    "Masz tylko telefon albo Maca: MioCanto tam nie działa.",
                    "Chcesz śledzić nuty na ekranie, gdy gra cały chór: robią to PlayScore i Cantora, a MioCanto daje gotowe pliki.",
                    "Chcesz przerobić lub zaaranżować nuty: użyj MuseScore.",
                ]),
                ("Jak dokładnie czyta MioCanto", [
                    "W czterech prawdziwych utworach chóralnych poprawnie odczytał wszystkie 102 takty altu. W piątym, starym i bardzo gęstym druku, około trzech czwartych.",
                    "Na tych utworach dostrajaliśmy program, więc na Twoich spodziewaj się trochę mniej. Żaden program nie czyta nut ze zdjęcia bezbłędnie, "
                    "dlatego przed nauką porównaj wynik z kartką.",
                ]),
                ("Jak to wygląda w praktyce", [
                    "Robisz zdjęcia stron albo otwierasz PDF i wybierasz głos: sopran, alt, tenor lub bas.",
                    "Sprawdzasz takty zaznaczone przez program i zapisujesz nagrania. Film na telefon pokazuje nuty i je gra.",
                    "Zdjęcia są czytane na Twoim komputerze. Nie ma konta, a po pobraniu dodatku do czytania program działa bez internetu.",
                ]),
            ],
            "faq": [
                ("Czy jest darmowy program, który zagra moją partię ze zdjęcia nut?",
                 "MioCanto jest darmowe do użytku niekomercyjnego na Windows, także w chórze amatorskim. Audiveris z MuseScore jest darmowy na każdym systemie, ale wymaga "
                 "więcej ręcznej pracy."),
                ("Czy można ćwiczyć w wolniejszym tempie?",
                 "Tak. MioCanto zapisuje wolne nagranie obok zwykłego. W PlayScore i Cantorze tempo zmienia się podczas odtwarzania."),
                ("Czy odczyta nuty pisane ręcznie?",
                 "Pismo ręczne jest trudne dla każdego z tych programów, a Cantora podaje, że czyta tylko druk. MioCanto umie przygotować obrazy i polecenie do czatu AI, z którego już korzystasz. "
                 "Czat czasem radzi sobie lepiej. Ten krok jest dodatkowy."),
            ],
            "sources": [
                ("PlayScore", "https://www.playscore.co/"),
                ("Cantora w App Store", "https://apps.apple.com/us/app/id6830632406"),
                ("Audiveris", "https://github.com/Audiveris/audiveris"),
                ("MuseScore: mikser", "https://musescore.org/en/handbook/4/mixer"),
                ("MioCanto: kod i pobieranie", "https://github.com/caspar-11-code/miocanto"),
            ],
        },
    },
    # ------------------------------------------------------------------ Acceptry
    {
        "product": "/acceptry/",
        "en": {
            "slug": "check-ai-coding-agent-finished",
            "title": "How to check that an AI coding agent really finished the task",
            "description": "Tests in CI, a stop hook, a second reviewer or an audit of the session log: four ways to check an AI agent’s “done”, "
                           "and what each of them misses.",
            "ours": "Acceptry", "url": "/acceptry/en/",
            "answer": [
                "Do not accept the agent’s own “done” as proof. Run the tests yourself, or in CI, on the final version of the code.",
                "In Claude Code you can add a stop hook that does not let the agent finish until your check passes.",
                "When you have many sessions behind you, or have to show a client what was checked, compare the agent’s messages with the session log. "
                "That is what Acceptry does.",
            ],
            "columns": ["", "When it works", "What it catches", "What it misses"],
            "rows": [
                ["Tests in CI", "After every push", "Code that breaks an existing test, whatever the agent wrote", "Requirements nobody wrote a test for"],
                ["[Stop hook in Claude Code](https://code.claude.com/docs/en/hooks-guide)", "Each time the agent wants to finish",
                 "Finishing before the check you chose has passed", "Anything outside that check. By default Claude Code ends the turn anyway after eight blocked attempts in a row."],
                ["Review by a person or a second agent", "Before merging", "Wrong logic, missing requirements, tests that prove nothing",
                 "Depends on the reviewer’s time. A second model can be wrong too."],
                ["[Acceptry](/acceptry/en/) (ours)", "After the work, also for old sessions",
                 "Claims without proof in the log, for example “tests pass” when the code changed after the last test run",
                 "Does not judge the quality of the tests. Reads only Claude Code logs for now."],
            ],
            "sections": [
                ("The most common trap: tests older than the code", [
                    "The agent runs the tests, they pass, and then it changes one more file. The sentence “all tests pass” is in the summary, but nothing in the log confirms it for the final code.",
                    "In our own trial on 34 sessions Acceptry found 156 claims. For 137 of them there was a recorded check, and for 9 the code had changed after the check. "
                    "We went through those 9 by hand: 7 were marked correctly, 2 were false alarms. The rules were refined on the same sessions, so treat it as a first trial, not an independent test.",
                    "A [2026 study](https://arxiv.org/abs/2611.25760) of 435 work reports written by coding agents found that 37% contained at least one claim the records did not support.",
                ]),
                ("A short checklist you can use today, without any tool", [
                    "Ask for the exact command and its output, not for a summary.",
                    "Compare the time of the last test run with the time of the last change in the code.",
                    "Run the same command once more on a clean copy of the repository.",
                    "Go through the requirements one by one and write down what proves each of them. “Not checked” is a valid answer.",
                ]),
                ("When you do not need Acceptry", [
                    "You work alone on small changes and CI covers them: tests and a stop hook are enough.",
                    "Your agent is not Claude Code: Acceptry does not read its logs yet.",
                    "You want something to download today: there is no public version, we install it together with the customer.",
                ]),
            ],
            "faq": [
                ("Why does an AI agent say it is done when it is not?",
                 "It writes the summary from what it remembers of the session, and the last test run may be older than the last change. That is why the proof has to come from outside the summary."),
                ("Does Acceptry use AI to judge the agent?", "No. Fixed rules compare the messages with recorded commands and changes, so the same log always gives the same result."),
                ("Does the code leave our company?", "No. Acceptry reads the logs on your computers and sends nothing out."),
            ],
            "sources": [
                ("Claude Code: hooks", "https://code.claude.com/docs/en/hooks-guide"),
                ("Yang et al.: unfaithful work reports by coding agents (2026)", "https://arxiv.org/abs/2611.25760"),
                ("Acceptry", "https://gamestheory.org/acceptry/en/"),
            ],
        },
        "pl": {
            "slug": "czy-agent-ai-skonczyl-zadanie",
            "title": "Jak sprawdzić, czy agent AI naprawdę skończył zadanie",
            "description": "Testy w CI, blokada zakończenia, druga osoba albo porównanie z zapisem sesji: cztery sposoby na sprawdzenie, czy „gotowe” agenta AI "
                           "jest prawdą, i co każdy z nich pomija.",
            "ours": "Acceptry", "url": "/acceptry/",
            "answer": [
                "Nie traktuj samego „gotowe” jako dowodu. Uruchom testy samodzielnie albo w CI, na ostatniej wersji kodu.",
                "W Claude Code można dodać hook „Stop”, który nie pozwoli agentowi skończyć, dopóki Twój test nie przejdzie.",
                "Gdy masz za sobą wiele sesji albo musisz pokazać klientowi, co zostało sprawdzone, porównaj wiadomości agenta z zapisem sesji. To robi Acceptry.",
            ],
            "columns": ["", "Kiedy działa", "Co wyłapuje", "Co pomija"],
            "rows": [
                ["Testy w CI", "Po każdym wypchnięciu zmian", "Kod, który psuje istniejący test, niezależnie od tego, co napisał agent", "Wymagania, do których nikt nie napisał testu"],
                ["[Hook „Stop” w Claude Code](https://code.claude.com/docs/en/hooks-guide)", "Za każdym razem, gdy agent chce skończyć",
                 "Kończenie, zanim przejdzie wybrany przez Ciebie test", "Wszystko poza tym testem. Domyślnie po ośmiu zablokowanych próbach z rzędu Claude Code i tak kończy."],
                ["Przegląd przez człowieka lub drugiego agenta", "Przed scaleniem zmian", "Błędną logikę, brakujące wymagania, testy, które niczego nie dowodzą",
                 "Zależy od czasu tej osoby. Drugi model też może się mylić."],
                ["[Acceptry](/acceptry/) (nasze)", "Po pracy, także dla starych sesji",
                 "Twierdzenia bez dowodu w zapisie, na przykład „testy przechodzą”, choć kod zmienił się po ostatnich testach",
                 "Nie ocenia jakości testów. Na razie czyta tylko zapisy z Claude Code."],
            ],
            "sections": [
                ("Najczęstsza pułapka: testy starsze niż kod", [
                    "Agent uruchamia testy, przechodzą, a potem zmienia jeszcze jeden plik. W podsumowaniu jest zdanie „wszystkie testy przechodzą”, ale nic w zapisie nie potwierdza go dla ostatniej wersji kodu.",
                    "W naszej próbie na 34 sesjach Acceptry znalazło 156 twierdzeń. Dla 137 było zapisane sprawdzenie, a przy 9 kod zmienił się już po sprawdzeniu. "
                    "Te 9 przejrzeliśmy ręcznie: 7 oznaczono słusznie, 2 to fałszywe alarmy. Zasady dopracowaliśmy na tych samych sesjach, więc to pierwsza próba, a nie niezależny test.",
                    "[Badanie z 2026 roku](https://arxiv.org/abs/2611.25760) objęło 435 raportów z pracy agentów programujących. W 37% było co najmniej jedno twierdzenie bez pokrycia w zapisach.",
                ]),
                ("Krótka lista, z której skorzystasz dziś bez żadnego narzędzia", [
                    "Proś o dokładne polecenie i jego wynik, a nie o podsumowanie.",
                    "Porównaj godzinę ostatnich testów z godziną ostatniej zmiany w kodzie.",
                    "Uruchom to samo polecenie jeszcze raz na czystej kopii repozytorium.",
                    "Przejdź po kolei przez wymagania i przy każdym zapisz, co jest dowodem. „Niesprawdzone” to też dobra odpowiedź.",
                ]),
                ("Kiedy Acceptry nie jest potrzebne", [
                    "Pracujesz w pojedynkę nad małymi zmianami, a CI je obejmuje: wystarczą testy i hook.",
                    "Używasz innego agenta niż Claude Code: Acceptry nie czyta jeszcze jego zapisów.",
                    "Chcesz coś pobrać od razu: nie ma publicznej wersji, instalujemy je razem z klientem.",
                ]),
            ],
            "faq": [
                ("Dlaczego agent AI pisze, że skończył, choć tak nie jest?",
                 "Podsumowanie pisze z tego, co pamięta z sesji, a ostatnie testy mogą być starsze niż ostatnia zmiana. Dlatego dowód musi pochodzić spoza podsumowania."),
                ("Czy Acceptry ocenia agenta za pomocą AI?", "Nie. Stałe zasady porównują wiadomości z zapisanymi poleceniami i zmianami, więc ten sam zapis zawsze daje ten sam wynik."),
                ("Czy kod wychodzi poza firmę?", "Nie. Acceptry czyta zapisy na Waszych komputerach i niczego nie wysyła."),
            ],
            "sources": [
                ("Claude Code: hooki", "https://code.claude.com/docs/en/hooks-guide"),
                ("Yang i in.: raporty agentów programujących bez pokrycia (2026)", "https://arxiv.org/abs/2611.25760"),
                ("Acceptry", "https://gamestheory.org/acceptry/"),
            ],
        },
    },
    # ------------------------------------------------------------------ SHAFFÈ
    {
        "product": "/shaffe/",
        "en": {
            "slug": "wardrobe-apps-outfits-from-your-own-clothes",
            "title": "Apps that make outfits from clothes you already own",
            "description": "Acloset, Whering, Stylebook and SHAFFÈ compared: which phones they work on, whether they look at the weather, "
                           "what they cost and who they suit.",
            "ours": "SHAFFÈ", "url": "/shaffe/en/",
            "answer": [
                "If you need an app today, on Android or iPhone, start with Acloset or Whering: both suggest outfits from your own clothes and take the weather into account.",
                "If you prefer to put outfits together yourself on an iPhone or iPad and pay once, look at Stylebook.",
                "SHAFFÈ is for people who want few clothes, clear rules of menswear and no account. It is still being tested, so you cannot download it yet.",
            ],
            "columns": ["", "Works on", "How it helps", "Keep in mind", "Price"],
            "rows": [
                ["[Acloset](https://www.acloset.app/)", "Android, iPhone", "Picks outfits for the weather and your plans, tracks what you wear, helps with packing.",
                 "The Android version shows ads.", "Free, with in-app purchases"],
                ["[Whering](https://play.google.com/store/apps/details?id=com.whering.app)", "Android, iPhone", "Digital wardrobe, lookbooks, and a planner that suggests outfits for the weather.",
                 "Some features are paid.", "Free, with in-app purchases"],
                ["[Stylebook](https://apps.apple.com/us/app/id335709058)", "iPhone, iPad", "You organise clothes, build outfits, plan a calendar and packing lists.",
                 "No Android version. Its AI pictures need Apple Intelligence.", "$4.99 once"],
                ["[SHAFFÈ](/shaffe/en/) (ours)", "Android", "You describe the occasion in one sentence and get three outfits for the weather, the dress code and your colouring, each with a reason.",
                 "In testing, not in the store. Menswear first. The test version speaks Polish.", "Not announced yet"],
            ],
            "sections": [
                ("When SHAFFÈ will not suit you", [
                    "You need an app now, or you use an iPhone.",
                    "You are looking mainly for womenswear: the rules in SHAFFÈ start with classic menswear.",
                    "You want to follow other people and their looks: SHAFFÈ has no social side.",
                ]),
                ("What makes SHAFFÈ different", [
                    "It starts from the occasion, for example “Saturday at 4 pm, outdoor wedding, black tie”, and works out the dress code, the time and the weather.",
                    "It uses more than 40 rules about colours, patterns, formality and weather, and says why it chose each outfit.",
                    "It also looks at the details: a belt that matches the shoes, socks, a pocket square that is not a copy of the tie.",
                    "There is no account. Outfits and colours are worked out on the phone, and only the forecast request leaves it.",
                ]),
            ],
            "faq": [
                ("Do I have to photograph all my clothes?", "Not in SHAFFÈ: you can choose the type, fabric and colour instead of a photo. Most wardrobe apps start from photos."),
                ("What is a capsule wardrobe?", "A small set of clothes that all go together, so a few items make many outfits."),
                ("When will SHAFFÈ be available?", "There is no date yet. The first public Android version will be announced on its page, and you can ask there for early access."),
            ],
            "sources": [
                ("Acloset", "https://www.acloset.app/"),
                ("Whering in Google Play", "https://play.google.com/store/apps/details?id=com.whering.app"),
                ("Stylebook in the App Store", "https://apps.apple.com/us/app/id335709058"),
                ("SHAFFÈ", "https://gamestheory.org/shaffe/en/"),
            ],
        },
        "pl": {
            "slug": "aplikacje-szafa-stylizacje-z-wlasnych-ubran",
            "title": "Aplikacje, które układają stylizacje z ubrań, które już masz",
            "description": "Porównanie Acloset, Whering, Stylebook i SHAFFÈ: na jakich telefonach działają, czy patrzą na pogodę, ile kosztują i dla kogo są.",
            "ours": "SHAFFÈ", "url": "/shaffe/",
            "answer": [
                "Jeśli potrzebujesz aplikacji od razu, na Androida lub iPhone’a, zacznij od Acloset albo Whering: obie podpowiadają zestawy z Twoich ubrań i patrzą na pogodę.",
                "Jeśli wolisz układać zestawy samodzielnie na iPhonie lub iPadzie i zapłacić raz, sprawdź Stylebook.",
                "SHAFFÈ jest dla osób, które chcą mieć mało ubrań, jasne zasady męskiego stylu i żadnego konta. Aplikacja jest jeszcze w testach, więc nie da się jej pobrać.",
            ],
            "columns": ["", "Na czym działa", "Jak pomaga", "O czym pamiętać", "Cena"],
            "rows": [
                ["[Acloset](https://www.acloset.app/)", "Android, iPhone", "Dobiera zestawy do pogody i planów, zapisuje, co nosisz, pomaga się spakować.",
                 "Wersja na Androida pokazuje reklamy.", "Za darmo, z zakupami w aplikacji"],
                ["[Whering](https://play.google.com/store/apps/details?id=com.whering.app)", "Android, iPhone", "Cyfrowa szafa, lookbooki i planer, który podpowiada zestawy do pogody.",
                 "Część funkcji jest płatna.", "Za darmo, z zakupami w aplikacji"],
                ["[Stylebook](https://apps.apple.com/us/app/id335709058)", "iPhone, iPad", "Porządkujesz ubrania, układasz zestawy, planujesz kalendarz i listy do walizki.",
                 "Nie ma wersji na Androida. Obrazy AI wymagają Apple Intelligence.", "4,99 USD raz"],
                ["[SHAFFÈ](/shaffe/) (nasze)", "Android", "Opisujesz okazję jednym zdaniem i dostajesz trzy zestawy pod pogodę, dress code i typ urody, każdy z uzasadnieniem.",
                 "W testach, jeszcze nie w sklepie. Na początek moda męska.", "Jeszcze nieogłoszona"],
            ],
            "sections": [
                ("Kiedy SHAFFÈ nie będzie dla Ciebie", [
                    "Potrzebujesz aplikacji od razu albo masz iPhone’a.",
                    "Szukasz głównie mody damskiej: zasady w SHAFFÈ zaczynają się od klasycznej mody męskiej.",
                    "Chcesz obserwować innych i ich stylizacje: SHAFFÈ nie ma części społecznościowej.",
                ]),
                ("Czym SHAFFÈ się różni", [
                    "Zaczyna od okazji, na przykład „w sobotę o 16 ślub w plenerze, black tie”, i sama ustala dress code, godzinę i pogodę.",
                    "Stosuje ponad 40 zasad dotyczących kolorów, wzorów, formalności i pogody i mówi, skąd wziął się każdy zestaw.",
                    "Pilnuje też szczegółów: pasek pasuje do butów, a poszetka nie jest kopią krawata.",
                    "Nie ma konta. Zestawy i kolory liczy telefon, a na zewnątrz wychodzi tylko pytanie o prognozę.",
                ]),
            ],
            "faq": [
                ("Czy trzeba sfotografować wszystkie ubrania?", "W SHAFFÈ nie: zamiast zdjęcia można wybrać rodzaj, materiał i kolor. Większość aplikacji tego typu zaczyna od zdjęć."),
                ("Co to jest szafa kapsułowa?", "Mały zestaw ubrań, które pasują do siebie nawzajem, więc z kilku rzeczy powstaje wiele zestawów."),
                ("Kiedy będzie można pobrać SHAFFÈ?", "Nie ma jeszcze daty. Pierwszą publiczną wersję na Androida ogłosimy na stronie aplikacji. Tam też można poprosić o wcześniejszy dostęp."),
            ],
            "sources": [
                ("Acloset", "https://www.acloset.app/"),
                ("Whering w Google Play", "https://play.google.com/store/apps/details?id=com.whering.app"),
                ("Stylebook w App Store", "https://apps.apple.com/us/app/id335709058"),
                ("SHAFFÈ", "https://gamestheory.org/shaffe/"),
            ],
        },
    },
]
