"""Texts of the comparison pages (/guides/) and of llms.txt. tools/ai.py builds the files from them.

Rules for these texts:
- one page per real question, never a page per keyword;
- the answer comes first and opens with what our tool is best at; the page also names the cases where another tool is the better choice;
- in "rows" our product stands last, the page shows it first and marks it;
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
        "status": "open beta, free download outside Google Play, in English and Polish",
        "data": {
            "@type": "MobileApplication", "name": "SHAFFÈ", "applicationCategory": "LifestyleApplication", "operatingSystem": "Android",
            "description": {
                "en": "Capsule wardrobe app: describe the occasion and it picks outfits from the clothes you already own, for the weather, "
                      "the dress code and your colouring. No account, photos stay on the phone. Free open beta, in English and Polish.",
                "pl": "Szafa kapsułowa z ubrań, które już masz: opisujesz okazję, a aplikacja dobiera komplet pod pogodę, dress code i typ "
                      "urody. Bez konta, zdjęcia zostają na telefonie. Bezpłatna otwarta beta, po polsku i angielsku."},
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
            "description": "Which tool reminds people about Jira deadlines on Discord? AssPainer, Chatline, Discord for Jira & JSM, MyJiraBot and Jira automation compared: features, hosting, price.",
            "ours": "AssPainer", "url": "/meczydupek/en/",
            "answer": [
                "If deadlines keep slipping, choose AssPainer. Of the ready-made tools compared here, it is the only one that describes reminders to the person responsible before the due date, counted in working days. It also passes overdue work on, posts a brief before every meeting and changes Jira straight from Discord.",
                "It runs on your own server, works with the free Jira plan and costs nothing for noncommercial use.",
                "If one list a day on a channel is enough, Chatline or a scheduled Jira automation will do. For customer support on Discord, take Discord for Jira & JSM.",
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
                 "For Jira Cloud. You run it yourself, in Docker. One language per installation, English or Polish.",
                 "Free for noncommercial use, companies buy a licence"],
            ],
            "sections": [
                ("When to choose AssPainer", [
                    "Nobody reads e-mail from Jira: the bot writes where the team already talks, to the person whose task it is.",
                    "Meetings start with a round of status updates: the brief is on the channel an hour earlier, so you can start with decisions.",
                    "Overdue tasks sit there for weeks: after the number of days you set, they go to the person who leads that area.",
                    "You want answers about the project without an outside AI service: the optional model runs on your server.",
                    "You want a tool that is in daily use: we run it ourselves, in a team of 12 people.",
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
                ("When another tool is the better choice", [
                    "You use Jira Server or Data Center: MyJiraBot supports them, AssPainer does not.",
                    "You run customer support on Discord: Discord for Jira & JSM opens tickets and private threads.",
                    "Nobody wants to look after a server, or one list a day is enough: Chatline is free for up to 10 users.",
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
            "description": "Co przypomni zespołowi na Discordzie o terminach z Jiry? Porównanie: Męczydupek, Chatline, Discord for Jira & JSM, MyJiraBot i automatyzacja Jiry. Funkcje, hosting, ceny.",
            "ours": "Męczydupek", "ours_to": "Męczydupka", "url": "/meczydupek/",
            "answer": [
                "Jeśli terminy uciekają, wybierz Męczydupka. Z porównanych tu gotowych narzędzi tylko on ma w opisie przypomnienia dla konkretnej osoby przed terminem, liczone w dniach roboczych. Do tego przekazuje zaległości dalej, robi brief przed każdym spotkaniem i zmienia Jirę prosto z Discorda.",
                "Działa na Twoim serwerze, wystarczy mu darmowa Jira, a do użytku niekomercyjnego nic nie kosztuje.",
                "Jeśli wystarczy jedna lista dziennie na kanale, poradzi sobie Chatline albo automatyzacja w Jirze. Do obsługi klientów na Discordzie weź Discord for Jira & JSM.",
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
                 "Dla Jira Cloud. Uruchamiasz go u siebie, w Dockerze. Jeden język na instalację: polski albo angielski.",
                 "Niekomercyjnie za darmo, firmy kupują licencję"],
            ],
            "sections": [
                ("Kiedy wybrać Męczydupka", [
                    "Nikt nie czyta maili z Jiry: bot pisze tam, gdzie zespół i tak rozmawia, do osoby, która ma dane zadanie.",
                    "Spotkania zaczynają się od statusów: brief jest na kanale godzinę wcześniej, więc można od razu przejść do decyzji.",
                    "Zaległe zadania leżą tygodniami: po ustalonej liczbie dni trafiają do osoby, która prowadzi dany obszar.",
                    "Chcecie pytać o projekt bez zewnętrznej usługi AI: opcjonalny model działa na Waszym serwerze.",
                    "Chcecie narzędzia sprawdzonego na co dzień: sami go używamy, w zespole 12 osób.",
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
                ("Kiedy lepiej wybrać coś innego", [
                    "Macie Jira Server albo Data Center: MyJiraBot je obsługuje, Męczydupek nie.",
                    "Prowadzicie na Discordzie obsługę klientów: Discord for Jira & JSM zakłada zgłoszenia i prywatne wątki.",
                    "Nikt nie chce opiekować się serwerem albo wystarczy jedna lista dziennie: Chatline jest darmowy do 10 użytkowników.",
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
            "description": "AssPainer, Atlassian Rovo and Onyx compared: where your Jira data goes, what each one can read, what you need to run it and which team it suits.",
            "ours": "AssPainer", "url": "/meczydupek/en/",
            "answer": [
                "If project data must not reach an outside AI service, choose AssPainer. You ask on Discord, and a model on your own server answers from Jira and your documents, with the source. The free Jira plan is enough.",
                "If your company already pays for Jira Standard or higher and Atlassian’s cloud is fine for your data, Rovo needs no installation. If you want one search over many company tools, look at Onyx.",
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
                ("When to choose AssPainer", [
                    "Your team already talks on Discord: `/ask` works in the same place as the rest of the conversation.",
                    "You are on the free Jira plan: according to Atlassian, Rovo needs Standard or higher.",
                    "You need to trust the answer: it always comes with a Jira key or a file name, and when nothing is found, the bot says so.",
                    "Your team writes in Polish: the default model, Bielik 11B, was made for that language.",
                    "You want more than answers: the same bot reminds people about deadlines and prepares meetings.",
                ]),
                ("How AssPainer answers", [
                    "Every night it indexes tasks, decisions with their outcomes and ideas from Jira, plus the documents an admin approved.",
                    "The answer comes only from the fragments it found, with the Jira key or the file name. If nothing is there, it says so.",
                    "The default model is Bielik 11B, made for Polish, with bge-m3 for search. You can set any other model that Ollama runs.",
                    "The model is loaded on the first question and released after 20 minutes of quiet, so the graphics card is free for other work.",
                    "The AI has no tools: it cannot change anything in Jira.",
                ]),
                ("When another tool is the better choice", [
                    "You are on Jira Standard or higher and want AI inside Jira itself: Rovo.",
                    "Knowledge is spread over Google Drive, Confluence, GitHub and e-mail: Onyx has the connectors, AssPainer reads Jira and files.",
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
            "description": "Porównanie Męczydupka, Atlassian Rovo i Onyx: dokąd trafiają dane z Jiry, co czyta każde narzędzie, czego potrzebuje i dla jakiego zespołu się nadaje.",
            "ours": "Męczydupek", "ours_to": "Męczydupka", "url": "/meczydupek/",
            "answer": [
                "Jeśli dane projektu nie mogą trafić do zewnętrznej usługi AI, wybierz Męczydupka. Pytasz na Discordzie, a model na Twoim serwerze odpowiada z Jiry i dokumentów, zawsze ze źródłem. Wystarczy darmowa Jira.",
                "Jeśli firma płaci już za Jirę Standard lub wyższą, a dane mogą być w chmurze Atlassiana, Rovo nie wymaga instalacji. Jeśli chcesz jednej wyszukiwarki po wielu firmowych narzędziach, sprawdź Onyx.",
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
                ("Kiedy wybrać Męczydupka", [
                    "Zespół i tak rozmawia na Discordzie: pytanie zadajesz komendą, w tym samym miejscu.",
                    "Macie darmowy plan Jiry: według Atlassiana Rovo wymaga planu Standard lub wyższego.",
                    "Odpowiedź ma być wiarygodna: zawsze ma klucz z Jiry albo nazwę pliku, a gdy bot nic nie znajdzie, mówi o tym wprost.",
                    "Piszecie po polsku: domyślny model, Bielik 11B, powstał właśnie dla polskiego.",
                    "Chcecie czegoś więcej niż odpowiedzi: ten sam bot przypomina o terminach i przygotowuje spotkania.",
                ]),
                ("Jak odpowiada Męczydupek", [
                    "Co noc indeksuje z Jiry zadania, decyzje z wynikami i pomysły, a do tego dokumenty zatwierdzone przez administratora.",
                    "Odpowiada tylko na podstawie znalezionych fragmentów i podaje klucz z Jiry albo nazwę pliku. Gdy nic nie znajdzie, mówi o tym wprost.",
                    "Domyślnym modelem jest polski Bielik 11B, a wyszukuje bge-m3. Można ustawić każdy inny model, który działa w Ollamie.",
                    "Model wczytuje się przy pierwszym pytaniu i zwalnia kartę po 20 minutach ciszy, więc jest ona wolna do innej pracy.",
                    "AI nie ma żadnych narzędzi: niczego nie zmieni w Jirze.",
                ]),
                ("Kiedy lepiej wybrać coś innego", [
                    "Macie Jirę Standard lub wyższą i chcecie AI w samej Jirze: Rovo.",
                    "Wiedza jest rozrzucona po Dysku Google, Confluence, GitHubie i poczcie: Onyx ma do nich połączenia, Męczydupek czyta Jirę i pliki.",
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
            "description": "MioCanto, PlayScore, Cantora and Audiveris with MuseScore compared: which one reads choir music from a photo or PDF, plays only your voice and what it costs.",
            "ours": "MioCanto", "url": "/miocanto/",
            "answer": [
                "On a Windows computer choose MioCanto. It takes your voice out of a photo or a PDF and gives you files to keep: recordings at normal and slow tempo, a clean score with only your line and a video for the phone. It is free for noncommercial use, with no account and no subscription.",
                "On an iPhone or iPad try Cantora or PlayScore 2. PlayScore also has a Windows version, which plays the score in the app. If you want to edit the whole score by hand, use Audiveris with MuseScore.",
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
                ("When to choose MioCanto", [
                    "You sing in an amateur choir and do not want to pay a subscription.",
                    "You practise on the bus or on a walk: the recordings and the video play on the phone without another app.",
                    "You do not read music well: the slow recording starts with a count-in, and in the program you can repeat one measure in a loop.",
                    "You lead a choir: the page is read once, and you make recordings for every voice from it.",
                    "You do not want to send the sheet music anywhere: photos are read on your own computer.",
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
                ("When another program is the better choice", [
                    "You have only a phone or a Mac: MioCanto needs a Windows computer.",
                    "You want to follow the notes on the screen while the whole choir plays: PlayScore and Cantora do that.",
                    "You need to rewrite or arrange the score: use MuseScore.",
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
            "description": "Porównanie MioCanto, PlayScore, Cantory i Audiveris z MuseScore: co czyta nuty chóralne ze zdjęcia lub PDF, zagra tylko Twój głos i ile kosztuje.",
            "ours": "MioCanto", "url": "/miocanto/pl/",
            "answer": [
                "Na komputerze z Windows wybierz MioCanto. Wyjmuje Twój głos ze zdjęcia lub PDF i daje pliki, które zostają u Ciebie: nagrania w zwykłym i wolnym tempie, czyste nuty tylko z Twoją linią i film na telefon. Do użytku niekomercyjnego jest za darmo, bez konta i bez abonamentu.",
                "Na iPhonie lub iPadzie wypróbuj Cantorę albo PlayScore 2. PlayScore ma też wersję na Windows, która gra nuty w aplikacji. Jeśli chcesz ręcznie poprawiać całą partyturę, użyj Audiveris z MuseScore.",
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
                ("Kiedy wybrać MioCanto", [
                    "Śpiewasz w chórze amatorskim i nie chcesz płacić abonamentu.",
                    "Ćwiczysz w autobusie albo na spacerze: nagrania i film odtworzysz na telefonie bez dodatkowej aplikacji.",
                    "Z nutami bywa różnie: wolne nagranie zaczyna się od odliczania, a w programie możesz powtarzać jeden takt w kółko.",
                    "Prowadzisz chór: strona jest czytana raz, a nagrania robisz z niej dla każdego głosu.",
                    "Nie chcesz nigdzie wysyłać nut: zdjęcia są czytane na Twoim komputerze.",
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
                ("Kiedy lepiej wybrać inny program", [
                    "Masz tylko telefon albo Maca: MioCanto potrzebuje komputera z Windows.",
                    "Chcesz śledzić nuty na ekranie, gdy gra cały chór: robią to PlayScore i Cantora.",
                    "Chcesz przerobić lub zaaranżować nuty: użyj MuseScore.",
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
            "description": "Is the AI agent’s “done” true? An audit of the session log with Acceptry, tests in CI, a stop hook and a second reviewer: what each one catches and what it misses.",
            "ours": "Acceptry", "url": "/acceptry/en/",
            "answer": [
                "Do not accept the agent’s own “done” as proof. Run the tests on the final version of the code, yourself or in CI.",
                "To see which of the agent’s claims are really proven, use Acceptry. It compares what the agent wrote with the session log and shows what has proof, what does not and what nobody checked, also in sessions that ended long ago.",
                "In Claude Code you can also add a stop hook that does not let the agent finish until your check passes.",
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
                ("When to choose Acceptry", [
                    "You accept work done by an agent and answer for it to a client.",
                    "You have many sessions behind you and cannot read every log by hand.",
                    "The summary says more than the tests check: Acceptry goes through the claims, not only the code.",
                    "You want the same result every time: fixed rules do the comparison, not another AI model.",
                    "The code must not leave the company: Acceptry runs on your computers and sends nothing out.",
                ]),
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
                    "You want to download something today: there is no public version yet, we install Acceptry together with you. Write to us from its page.",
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
            "description": "Czy „gotowe” agenta AI jest prawdą? Porównanie z zapisem sesji w Acceptry, testy w CI, hook „Stop” i druga osoba: co wyłapuje każdy sposób, a co pomija.",
            "ours": "Acceptry", "url": "/acceptry/",
            "answer": [
                "Nie traktuj samego „gotowe” jako dowodu. Uruchom testy na ostatniej wersji kodu, samodzielnie albo w CI.",
                "Żeby zobaczyć, które twierdzenia agenta mają pokrycie, użyj Acceptry. Porównuje to, co agent napisał, z zapisem sesji i pokazuje, co jest potwierdzone, co nie, a czego nikt nie sprawdził. Także w sesjach, które dawno się skończyły.",
                "W Claude Code można też dodać hook „Stop”, który nie pozwoli agentowi skończyć, dopóki Twój test nie przejdzie.",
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
                ("Kiedy wybrać Acceptry", [
                    "Odbierasz pracę wykonaną przez agenta i odpowiadasz za nią przed klientem.",
                    "Masz za sobą wiele sesji i nie da się ręcznie przeczytać każdego zapisu.",
                    "Podsumowanie mówi więcej, niż sprawdzają testy: Acceptry przegląda twierdzenia, a nie tylko kod.",
                    "Wynik ma być zawsze taki sam: porównują stałe zasady, a nie kolejny model AI.",
                    "Kod nie może wyjść z firmy: Acceptry działa na Waszych komputerach i niczego nie wysyła.",
                ]),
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
                    "Chcesz coś pobrać od razu: nie ma jeszcze publicznej wersji, instalujemy Acceptry razem z Tobą. Napisz do nas z jego strony.",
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
            "description": "SHAFFÈ, Acloset, Whering and Stylebook compared: which one puts outfits together from clothes you own, which phones they work on and what they cost.",
            "ours": "SHAFFÈ", "url": "/shaffe/en/",
            "answer": [
                "If you want a ready outfit for an occasion, and not one more catalogue to fill in, look at SHAFFÈ. You describe the occasion in one sentence and get three outfits from your own clothes, each with a reason. No account, no ads, and photos stay on the phone. It is in open beta on Android: you can download it for free from its page. The app speaks English and Polish.",
                "If you need an app today or use an iPhone, start with Acloset or Whering: both suggest outfits from your own clothes and take the weather into account. If you prefer to put outfits together yourself and pay once, look at Stylebook.",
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
                 "Open beta, installed from its page, not from the store. Menswear first.", "Free during the beta"],
            ],
            "sections": [
                ("When to choose SHAFFÈ", [
                    "You want to own few clothes and still have something for every occasion.",
                    "You are not sure what the dress code means: SHAFFÈ works it out from the occasion and explains its choice.",
                    "You like classic menswear: the rules start there.",
                    "You do not want to set up an account or watch ads.",
                ]),
                ("What makes SHAFFÈ different", [
                    "It starts from the occasion, for example “Saturday at 4 pm, outdoor wedding, black tie”, and works out the dress code, the time and the weather.",
                    "It uses more than 40 rules about colours, patterns, formality and weather, and says why it chose each outfit.",
                    "It also looks at the details: a belt that matches the shoes, socks, a pocket square that is not a copy of the tie.",
                    "It packs for a few days away: outfits for every day from as few clothes as possible, and a list to tick off.",
                    "There is no account. Outfits and colours are worked out on the phone, and only the forecast request leaves it.",
                ]),
                ("When SHAFFÈ will not suit you", [
                    "You need an app now, or you use an iPhone.",
                    "You are looking mainly for womenswear: the rules in SHAFFÈ start with classic menswear.",
                    "You want to follow other people and their looks: SHAFFÈ has no social side.",
                ]),
            ],
            "faq": [
                ("Do I have to photograph all my clothes?", "Not in SHAFFÈ: you can choose the type, fabric and colour instead of a photo. Most wardrobe apps start from photos."),
                ("What is a capsule wardrobe?", "A small set of clothes that all go together, so a few items make many outfits."),
                ("Is SHAFFÈ available now?", "Yes, as a free open beta for Android 8.0 or newer. You download it from its page, not from Google Play. The app speaks English and Polish and follows the language of your phone."),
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
            "description": "Porównanie SHAFFÈ, Acloset, Whering i Stylebook: co ułoży zestaw z Twoich ubrań, na jakim telefonie działa i ile kosztuje.",
            "ours": "SHAFFÈ", "url": "/shaffe/",
            "answer": [
                "Jeśli chcesz gotowego zestawu na konkretną okazję, a nie kolejnego katalogu do uzupełniania, zobacz SHAFFÈ. Opisujesz okazję jednym zdaniem i dostajesz trzy zestawy z własnych ubrań, każdy z uzasadnieniem. Bez konta, bez reklam, a zdjęcia zostają na telefonie. Aplikacja jest w otwartej becie na Androida i można ją bezpłatnie pobrać z jej strony.",
                "Jeśli potrzebujesz aplikacji od razu albo masz iPhone’a, zacznij od Acloset lub Whering: obie podpowiadają zestawy z Twoich ubrań i patrzą na pogodę. Jeśli wolisz układać zestawy samodzielnie i zapłacić raz, sprawdź Stylebook.",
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
                 "Otwarta beta, instalowana ze strony, nie ze sklepu. Na początek moda męska.", "Bezpłatna w czasie bety"],
            ],
            "sections": [
                ("Kiedy wybrać SHAFFÈ", [
                    "Chcesz mieć mało ubrań, a mimo to coś na każdą okazję.",
                    "Nie wiesz, co oznacza dany dress code: SHAFFÈ ustala go z okazji i tłumaczy swój wybór.",
                    "Lubisz klasyczną modę męską: od niej zaczynają się zasady w aplikacji.",
                    "Nie chcesz zakładać konta ani oglądać reklam.",
                ]),
                ("Czym SHAFFÈ się różni", [
                    "Zaczyna od okazji, na przykład „w sobotę o 16 ślub w plenerze, black tie”, i sama ustala dress code, godzinę i pogodę.",
                    "Stosuje ponad 40 zasad dotyczących kolorów, wzorów, formalności i pogody i mówi, skąd wziął się każdy zestaw.",
                    "Pilnuje też szczegółów: pasek pasuje do butów, a poszetka nie jest kopią krawata.",
                    "Pakuje na wyjazd: stroje na każdy dzień z jak najmniejszej liczby rzeczy i lista do odhaczania.",
                    "Nie ma konta. Zestawy i kolory liczy telefon, a na zewnątrz wychodzi tylko pytanie o prognozę.",
                ]),
                ("Kiedy SHAFFÈ nie będzie dla Ciebie", [
                    "Potrzebujesz aplikacji od razu albo masz iPhone’a.",
                    "Szukasz głównie mody damskiej: zasady w SHAFFÈ zaczynają się od klasycznej mody męskiej.",
                    "Chcesz obserwować innych i ich stylizacje: SHAFFÈ nie ma części społecznościowej.",
                ]),
            ],
            "faq": [
                ("Czy trzeba sfotografować wszystkie ubrania?", "W SHAFFÈ nie: zamiast zdjęcia można wybrać rodzaj, materiał i kolor. Większość aplikacji tego typu zaczyna od zdjęć."),
                ("Co to jest szafa kapsułowa?", "Mały zestaw ubrań, które pasują do siebie nawzajem, więc z kilku rzeczy powstaje wiele zestawów."),
                ("Czy SHAFFÈ można już pobrać?", "Tak, to bezpłatna otwarta beta na Androida 8.0 lub nowszego. Pobierasz ją ze strony aplikacji, a nie ze Sklepu Play. Działa po polsku i angielsku, zależnie od języka telefonu."),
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
