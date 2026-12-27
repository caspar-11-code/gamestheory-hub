"""Tell search engines (Bing, and those that share its list: Yandex, Seznam, Naver) which addresses changed. Run after a deploy.

    python tools/indexnow.py                 every address from sitemap.xml
    python tools/indexnow.py /miocanto/ ...  only these

The key is public on purpose: the file with the same name on our site proves that the message comes from its owner.
Google does not take part, it reads sitemap.xml by itself.
"""
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOST = "gamestheory.org"


def main() -> None:
    key = next(p.stem for p in ROOT.glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}", p.stem))
    urls = [f"https://{HOST}{path}" for path in sys.argv[1:]] or re.findall(r"<loc>(.*?)</loc>", (ROOT / "sitemap.xml").read_text("utf-8"))
    proof = urllib.request.Request(f"https://{HOST}/{key}.txt", headers={"User-Agent": "Mozilla/5.0 (gamestheory.org indexnow.py)"})
    with urllib.request.urlopen(proof, timeout=20) as answer:  # Cloudflare refuses Python's own User-Agent
        if answer.read().decode().strip() != key:
            sys.exit("the key file is not on the site yet, deploy first")
    message = json.dumps({"host": HOST, "key": key, "keyLocation": f"https://{HOST}/{key}.txt", "urlList": urls}).encode()
    request = urllib.request.Request("https://api.indexnow.org/indexnow", message, {"Content-Type": "application/json; charset=utf-8"})
    with urllib.request.urlopen(request, timeout=30) as answer:
        print(f"IndexNow: {len(urls)} addresses, answer {answer.status}")


if __name__ == "__main__":
    main()
