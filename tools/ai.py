"""Files that help search engines and AI assistants find and recommend our products. Nothing here changes what people see
on the home page or on the product pages.

    llms.txt                 the products in plain text, with links
    guides/                  comparison pages, one per real question, English and Polish (texts: tools/guides.py)
    <product>/index.html     structured data (JSON-LD) in the <head> of pages that come without it, between two comments
    sitemap.xml              the addresses of the guides, between two comments

    python tools/ai.py            write everything
    python tools/ai.py --check    compare only; exit code 1 when something is out of date

csp.py puts the structured data back after a product is copied here from its own project. After a deploy
python tools/indexnow.py tells the search engines which addresses changed.
"""
import html
import json
import re
import sys
from pathlib import Path

from guides import CHECKED, GAMES, GUIDES, PRODUCTS

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://gamestheory.org"
DATA = ("<!-- structured data, tools/ai.py -->", "<!-- /structured data -->")
MAP = ("  <!-- guides, tools/ai.py -->", "  <!-- /guides -->")
CSS = "/guides/guides.css?v=2"
MAKER = {"@type": "Organization", "name": "Games Theory", "url": SITE + "/"}
UI = {
    "en": {"all": "Comparisons", "answer": "Short answer", "table": "Side by side", "faq": "Questions", "sources": "Sources",
           "other": "Polski", "home": "Games Theory", "more": "See {}",
           "note": "We make {}, so read this page with that in mind. What we say about other products comes from their own pages, checked on {}. "
                   "Prices and features change, so check them again before you decide.",
           "index": "Comparisons and guides", "index_desc": "Short answers to questions our apps deal with: what each tool does, what it costs and when to choose ours."},
    "pl": {"all": "Porównania", "answer": "Krótka odpowiedź", "table": "Zestawienie", "faq": "Pytania", "sources": "Źródła",
           "other": "English", "home": "Games Theory", "more": "Zobacz {}",
           "note": "{} to nasz produkt, więc czytaj tę stronę z tą wiedzą. Informacje o innych produktach pochodzą z ich własnych stron, sprawdzone {}. "
                   "Ceny i funkcje się zmieniają, dlatego przed wyborem sprawdź je jeszcze raz.",
           "index": "Porównania i poradniki", "index_desc": "Krótkie odpowiedzi na pytania, którymi zajmują się nasze aplikacje: co robi każde narzędzie, ile kosztuje i kiedy wybrać nasze."},
}


def day(lang: str) -> str:
    y, m, d = CHECKED.split("-")
    months = {"en": "January February March April May June July August September October November December",
              "pl": "stycznia lutego marca kwietnia maja czerwca lipca sierpnia września października listopada grudnia"}[lang].split()
    return f"{int(d)} {months[int(m) - 1]} {y}"


def address(guide: dict, lang: str) -> str:
    return f"/guides/{'pl/' if lang == 'pl' else ''}{guide[lang]['slug']}/"


def text(value: str, lang: str) -> str:
    """Escape, turn [text](address) and `code` into HTML; in Polish no one-letter word stays at the end of a line."""
    if lang == "pl":
        value = re.sub(r"(?<![\w’'])([aiouwzAIOUWZ]) (?=\S)", "\\1\u00a0", value)
    value = html.escape(value, quote=False)
    value = re.sub(r"`([^`]+)`", r"<code>\1</code>", value)
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', value)


def plain(value: str) -> str:
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r"\1", value).replace("`", "")


def ld(data: dict) -> str:
    return '<script type="application/ld+json">\n' + json.dumps(data, ensure_ascii=False, indent=1).replace("<", "\\u003c") + "\n</script>"


def page(lang: str, title: str, description: str, path: str, other: str, english: str, polish: str, body: str, data: list) -> str:
    ui, home = UI[lang], "/guides/pl/" if lang == "pl" else "/guides/"
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description)}">
<link rel="canonical" href="{SITE}{path}">
<link rel="alternate" hreflang="en" href="{SITE}{english}">
<link rel="alternate" hreflang="pl" href="{SITE}{polish}">
<link rel="alternate" hreflang="x-default" href="{SITE}{english}">
<meta property="og:type" content="article">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(description)}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}/og-image.jpg">
<meta name="theme-color" content="#121929">
<link rel="icon" href="/icon.svg" type="image/svg+xml">
{ld({"@context": "https://schema.org", "@graph": data})}
<link rel="stylesheet" href="{CSS}">
<script src="/theme.js?v=2"></script>
</head>
<body>
<header><nav><a href="/">{ui["home"]}</a><a href="{home}">{ui["all"]}</a><a class="lang" href="{other}" hreflang="{'en' if lang == 'pl' else 'pl'}">{ui["other"]}</a></nav></header>
<main>
{body}
</main>
<footer><p>© 2026 KWH · <a href="/">gamestheory.org</a></p></footer>
</body>
</html>
"""


def guide_page(guide: dict, lang: str) -> str:
    g, ui, path = guide[lang], UI[lang], address(guide, lang)
    t = lambda value: text(value, lang)
    head = "".join(f'<th scope="col">{t(c)}</th>' for c in g["columns"])
    *others, ours = g["rows"]
    rows = "\n".join(("<tr class=\"ours\">" if row is ours else "<tr>") + f'<th scope="row">{t(row[0])}</th>' + "".join(
        f'<td data-label="{html.escape(label)}">{t(cell)}</td>' for label, cell in zip(g["columns"][1:], row[1:], strict=True)) + "</tr>" for row in [ours, *others])
    lists = "\n".join(f"<h2>{t(name)}</h2>\n<ul>\n" + "\n".join(f"<li>{t(item)}</li>" for item in items) + "\n</ul>" for name, items in g["sections"])
    faq = "\n".join(f"<h3>{t(q)}</h3>\n<p>{t(a)}</p>" for q, a in g["faq"])
    sources = "\n".join(f'<li><a href="{url}">{t(name)}</a></li>' for name, url in g["sources"])
    button = f'<a class="button" href="{g["url"]}">{ui["more"].format(g.get("ours_to", g["ours"]))}</a>'
    body = f"""<h1>{t(g["title"])}</h1>
<section class="answer">
<h2>{ui["answer"]}</h2>
{"".join(f"<p>{t(p)}</p>" for p in g["answer"])}
<p>{button}</p>
</section>
<h2>{ui["table"]}</h2>
<table>
<thead><tr>{head}</tr></thead>
<tbody>
{rows}
</tbody>
</table>
{lists}
<p>{button}</p>
<h2>{ui["faq"]}</h2>
{faq}
<h2>{ui["sources"]}</h2>
<ul>
{sources}
</ul>
<p class="note">{t(ui["note"].format(g["ours"], day(lang)))}</p>"""
    data = [
        {"@type": "Article", "headline": g["title"], "description": g["description"], "inLanguage": lang, "datePublished": CHECKED,
         "dateModified": CHECKED, "mainEntityOfPage": SITE + path, "image": SITE + "/og-image.jpg", "author": MAKER, "publisher": MAKER,
         "about": {"@type": "SoftwareApplication", "name": g["ours"], "url": SITE + g["url"]}},
        {"@type": "FAQPage", "inLanguage": lang, "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in g["faq"]]},
    ]
    en, pl = address(guide, "en"), address(guide, "pl")
    return page(lang, g["title"], g["description"], path, en if lang == "pl" else pl, en, pl, body, data)


def index_page(lang: str) -> str:
    ui, path = UI[lang], "/guides/pl/" if lang == "pl" else "/guides/"
    items = "\n".join(f'<li><a href="{address(g, lang)}">{text(g[lang]["title"], lang)}</a><br>{text(g[lang]["description"], lang)}</li>' for g in GUIDES)
    body = f'<h1>{ui["index"]}</h1>\n<p>{text(ui["index_desc"], lang)}</p>\n<ul class="list">\n{items}\n</ul>'
    data = [{"@type": "CollectionPage", "name": ui["index"], "url": SITE + path, "inLanguage": lang, "publisher": MAKER}]
    return page(lang, f'{ui["index"]} | Games Theory', ui["index_desc"], path, "/guides/" if lang == "pl" else "/guides/pl/", "/guides/", "/guides/pl/", body, data)


def llms() -> str:
    lines = ["# Games Theory", "",
             "> Apps and free browser games from a small team. Every product runs without tracking. Pages are in English and Polish.", "",
             f"Facts below were checked on {CHECKED}. The product pages are the source; where they differ, trust the page.", "", "## Apps", ""]
    for p in PRODUCTS:
        code = f" Source code: {p['code']}" if "code" in p else ""
        lines.append(f"- [{p['name']}]({SITE}{p['en']}): {p['fact']} Status: {p['status']}. Polish page: {SITE}{p['pl']}{code}")
    lines += ["", "## Comparisons (with the cases where another tool is the better choice)", ""]
    lines += [f"- [{g['en']['title']}]({SITE}{address(g, 'en')}): {g['en']['description']}" for g in GUIDES]
    lines += ["", "## Po polsku", ""]
    lines += [f"- [{g['pl']['title']}]({SITE}{address(g, 'pl')}): {g['pl']['description']}" for g in GUIDES]
    lines += ["", "## Games", ""] + [f"- [{name}]({url}): {what}" for name, url, what in GAMES]
    lines += ["", "## Optional", "", f"- [About]({SITE}/about): who makes these products and how companies can work with us"]
    return "\n".join(lines) + "\n"


def between(old: str, marks: tuple[str, str], block: str, before: str) -> str:
    """Replace what stands between the two marks, or add it with the marks in front of `before`."""
    new = f"{marks[0]}\n{block}\n{marks[1]}\n"
    if marks[0] in old:
        start, end = old.index(marks[0]), old.index(marks[1]) + len(marks[1])
        return old[:start] + new + old[end:].removeprefix("\n")
    if old.count(before) != 1:
        sys.exit(f"tools/ai.py: expected one {before}")
    return old.replace(before, new + before)


def product_data() -> dict[str, str]:
    files = {}
    for p in PRODUCTS:
        for lang, name in p.get("folder", {}).items():
            old = (ROOT / name).read_bytes().decode("utf-8")
            clean = old.replace("\r\n", "\n")
            if "application/ld+json" in clean and DATA[0] not in clean:
                continue  # the product brings its own
            data = {"@context": "https://schema.org", **p["data"], "description": p["data"]["description"][lang],
                    "url": SITE + p[lang], "inLanguage": ["en", "pl"], "publisher": MAKER}
            new = between(clean, DATA, ld(data), "</head>")
            files[name] = new.replace("\n", "\r\n") if "\r\n" in old else new
    return files


def sitemap() -> str:
    old = (ROOT / "sitemap.xml").read_bytes().decode("utf-8").replace("\r\n", "\n")
    pairs = [("/guides/", "/guides/pl/")] + [(address(g, "en"), address(g, "pl")) for g in GUIDES]
    block = "\n".join(f"""  <url>
    <loc>{SITE}{loc}</loc>
    <xhtml:link rel="alternate" hreflang="en" href="{SITE}{en}" />
    <xhtml:link rel="alternate" hreflang="pl" href="{SITE}{pl}" />
    <lastmod>{CHECKED}</lastmod>
  </url>""" for en, pl in pairs for loc in (en, pl))
    return between(old, MAP, block, "</urlset>")


def files() -> dict[str, str]:
    out = {"llms.txt": llms(), "sitemap.xml": sitemap(), "guides/index.html": index_page("en"), "guides/pl/index.html": index_page("pl")}
    for guide in GUIDES:
        for lang in ("en", "pl"):
            out[address(guide, lang).strip("/") + "/index.html"] = guide_page(guide, lang)
    return out | product_data()


def write(wanted: dict[str, str], check: bool) -> list[str]:
    changed = []
    for name, content in wanted.items():
        path = ROOT / name
        if path.exists() and path.read_bytes().decode("utf-8").replace("\r\n", "\n") == content.replace("\r\n", "\n"):
            continue
        changed.append(name)
        if not check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content.encode("utf-8"))
    return changed


def main() -> None:
    check, wanted = "--check" in sys.argv[1:], files()
    left = [str(p.relative_to(ROOT)) for p in (ROOT / "guides").rglob("*.html") if p.relative_to(ROOT).as_posix() not in wanted]
    changed = write(wanted, check)
    if left:
        sys.exit("guides without a text in tools/guides.py, remove them: " + ", ".join(left))
    if check and changed:
        sys.exit("out of date, run python tools/ai.py: " + ", ".join(changed))
    print(f"AI files: {len(wanted)} checked, {len(changed)} written" if not check else f"AI files: {len(wanted)} up to date")


if __name__ == "__main__":
    main()
