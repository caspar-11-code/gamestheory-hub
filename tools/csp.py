"""Allow only our own inline scripts and style blocks on the product pages (shaffe/, meczydupek/, acceptry/).

The landing pages are single files with their scripts and styles inside. Instead of letting everything inline work
('unsafe-inline'), _headers lists the sha256 of each script and each <style> block that is really in the pages. Anything
injected into a page does not match and is blocked by the browser. Only style="..." attributes stay allowed: they cannot
select or read other elements.

    python tools/csp.py            write the current hashes into _headers (the publish scripts of both products run this)
    python tools/csp.py --check    compare only; exit code 1 when _headers is out of date
"""
import base64
import hashlib
import re
import sys
from pathlib import Path

import ai

ROOT = Path(__file__).resolve().parent.parent
HEADERS = ROOT / "_headers"
FOLDERS = ("shaffe", "meczydupek", "acceptry")
SCRIPT = re.compile(r"<script\b([^>]*)>(.*?)</script\b[^>]*>", re.S | re.I)
STYLE = re.compile(r"<style\b[^>]*>(.*?)</style\b[^>]*>", re.S | re.I)
DATA = re.compile(r"""type\s*=\s*["']?application/(?:ld\+)?json""", re.I)  # data blocks never run, so they need no hash
HANDLER = re.compile(r"""<[a-z][^>]*?\s(on[a-z]+)\s*=\s*["']|(?:href|src|action)\s*=\s*["']\s*(javascript:)""", re.I)
LINE_LIMIT = 2000  # Cloudflare Pages: characters per line in _headers


def sha256(code: str) -> str:
    return "'sha256-" + base64.b64encode(hashlib.sha256(code.encode("utf-8")).digest()).decode() + "'"


def hashes(folder: str) -> dict[str, list[str]]:
    scripts, styles = set(), set()
    for page in sorted((ROOT / folder).rglob("*.html")):
        if "demo" in page.relative_to(ROOT).parts:
            continue  # the panel demo has its own, stricter rule: no inline code at all
        html = page.read_bytes().decode("utf-8").replace("\r\n", "\n")
        outside = SCRIPT.sub("", html)
        if blocked := HANDLER.search(outside):
            sys.exit(f"{page.relative_to(ROOT)}: {blocked.group(1) or blocked.group(2)} would be blocked, use addEventListener")
        for attributes, code in SCRIPT.findall(html):
            if re.search(r"\bsrc\s*=", attributes) or DATA.search(attributes):
                continue
            scripts.add(sha256(code))
        styles.update(sha256(code) for code in STYLE.findall(outside))
    if not scripts or not styles:
        sys.exit(f"{folder}/: no inline scripts or styles found, check the pages")
    return {"script-src": sorted(scripts), "style-src-elem": sorted(styles)}


def main() -> None:
    if missing := ai.write(ai.product_data(), check="--check" in sys.argv[1:]):  # data blocks for search engines, see ai.py
        print("structured data " + ("missing, run python tools/ai.py: " if "--check" in sys.argv[1:] else "added: ") + ", ".join(missing))
        if "--check" in sys.argv[1:]:
            sys.exit(1)
    old = HEADERS.read_bytes().decode("utf-8")
    text = old
    for folder in FOLDERS:
        for directive, allowed in hashes(folder).items():
            rule = re.compile(rf"(^/{folder}/\*\n(?:  .*\n)*?  Content-Security-Policy: .*?{directive} )[^;]*(;.*$)", re.M)
            text, count = rule.subn(lambda m, allowed=allowed: m.group(1) + " ".join(["'self'", *allowed]) + m.group(2), text)
            if count != 1:
                sys.exit(f"_headers: expected one rule for /{folder}/* with a {directive}, found {count}")
    if too_long := [line[:60] for line in text.splitlines() if len(line) > LINE_LIMIT]:
        sys.exit(f"_headers: line longer than {LINE_LIMIT} characters: {too_long[0]}...")
    if text == old:
        print("_headers: script and style hashes are up to date")
    elif "--check" in sys.argv[1:]:
        sys.exit("_headers: script or style hashes are out of date, run python tools/csp.py")
    else:
        HEADERS.write_bytes(text.encode("utf-8"))
        print("_headers: script and style hashes updated")


if __name__ == "__main__":
    main()
