"""Is every product listed everywhere?

The home page is the source: game tiles (<a class="card">) and app stages (<article class="poster">). Every product also
needs a row on the About page with the same "Coming soon" tag, an entry in the structured data of the home page, a mention
in README.md and in llms.txt (tools/ai.py) and, when it lives in a folder of this site, a page in sitemap.xml.

    python tools/products.py       exit code 1 when something is missing or left over
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://gamestheory.org"


def products(html: str, block: str, title: str) -> dict[str, tuple[str, bool]]:
    """Address of every product on a page, with its name and whether it is tagged "Coming soon"."""
    found = {}
    for part in re.findall(block, html, re.S):
        address = re.search(r'<a class="(?:card|pbtn|row)" href="([^"]+)"', part).group(1)
        name = re.search(rf"<{title}[^>]*>([^<]+)", part).group(1).strip()
        found[address] = name, 'data-i18n="soon"' in part
    return found


def main() -> int:
    sys.stdout.reconfigure(errors="replace")  # "SHAFFÈ" does not fit into every Windows console
    index, about, sitemap, readme, llms = ((ROOT / f).read_text("utf-8") for f in ("index.html", "about.html", "sitemap.xml", "README.md", "llms.txt"))
    home = products(index, r'<a class="card".*?</a>|<article class="poster.*?</article>', "h[23]")
    rows = products(about, r'<a class="row".*?</a>', "b")
    if not home or not rows:
        print("no products found, check the patterns in this script")
        return 1
    problems = [f"{rows[a][0]}: on the About page, but not on the home page" for a in rows if a not in home]
    for address, (name, soon) in home.items():
        url = address if "://" in address else SITE + address
        if address not in rows:
            problems.append(f"{name}: no row on the About page (about.html)")
        elif rows[address][1] != soon:
            problems.append(f'{name}: "Coming soon" on one page only (index.html, about.html)')
        if f'"url": "{url}"' not in index:
            problems.append(f"{name}: missing in the structured data (index.html)")
        if url.startswith(SITE + "/") and f"<loc>{url}</loc>" not in sitemap:
            problems.append(f"{name}: missing in sitemap.xml")
        if name not in readme:
            problems.append(f"{name}: missing in the list in README.md")
        if name not in llms:
            problems.append(f"{name}: missing in llms.txt (PRODUCTS in tools/guides.py, then tools/ai.py)")
    print("\n".join(problems) or f"OK, {len(home)} products: " + ", ".join(name for name, _ in home.values()))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
