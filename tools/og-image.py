# Regenerates og-image.jpg (1200x630) from the real card artwork in index.html and the colours in styles.css.
# Usage: python tools/og-image.py   (needs Pillow and Microsoft Edge or Chrome)
import re, shutil, subprocess, sys, tempfile
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
W, H = 1200, 630
browser = next((p for p in (shutil.which("msedge"), shutil.which("chrome"),
                            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                            r"C:\Program Files\Google\Chrome\Application\chrome.exe") if p and Path(p).exists()), None)
if not browser:
    sys.exit("Edge or Chrome not found")

page = (ROOT / "index.html").read_text(encoding="utf-8")
art = re.findall(r'<div class="(card|poster)__art"[^>]*>.*?(<svg .*?</svg>)\s*</div>', page, re.S)
stage = iter(re.findall(r'<article class="(poster poster--\w+)">', page))  # apps bring their own colours
mark = re.search(r'<svg class="brand__mark".*?</svg>', page, re.S).group(0)
assert len(art) == 7, f"expected 7 pieces of artwork, found {len(art)}"
tiles = "".join(f'<div class="t {next(stage) if kind == "poster" else ""}">'
                f'{svg.replace("<svg ", "<svg preserveAspectRatio=" + chr(34) + "xMidYMid slice" + chr(34) + " ", 1)}</div>' for kind, svg in art)
html = f"""<!DOCTYPE html><html lang="en"><meta charset="utf-8"><link rel="stylesheet" href="{(ROOT / 'styles.css').as_uri()}"><style>
*{{animation:none!important}}
body{{display:block;width:{W}px;height:{H}px;min-height:0;overflow:hidden;padding:0;background:radial-gradient(1100px 620px at 50% -120px,#2a3b63,transparent 78%) no-repeat var(--bg)}}
.b{{display:flex;align-items:center;justify-content:center;gap:16px;margin-top:62px}} .b .brand__mark{{width:46px;height:46px}} .b .brand__name{{font-size:27px}}
h1{{margin:40px 0 0;text-align:center;font:800 78px/1.1 var(--ff-display);letter-spacing:-.032em;padding-bottom:.1em;background:linear-gradient(112deg,var(--h-1) 22%,var(--h-2) 68%,var(--h-3) 100%);-webkit-background-clip:text;color:transparent}}
p{{margin:16px 0 0;text-align:center;font-size:26px;color:var(--dim)}}
.s{{position:absolute;left:36px;right:36px;bottom:52px;display:grid;grid-template-columns:repeat(7,1fr);gap:12px}}
.t{{height:86px;min-height:0;border-radius:15px;overflow:hidden;border:1px solid var(--line-2);background:var(--art);box-shadow:0 18px 34px -14px rgba(3,6,16,.8)}} .t svg{{display:block;width:100%;height:100%}}
.t.poster{{background:linear-gradient(168deg,var(--p1),var(--p2));border-color:transparent}}
</style><body><div class="b">{mark}<span class="brand__name">GAMES<em>THEORY</em></span></div><h1>From game theory<br>to everyday decisions.</h1><p>Free browser games and useful apps. No tracking.</p><div class="s">{tiles}</div></body></html>"""

with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
    src, png = Path(tmp) / "og.html", Path(tmp) / "og.png"
    src.write_text(html, encoding="utf-8")
    subprocess.run([browser, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                    f"--user-data-dir={Path(tmp) / 'p'}", f"--window-size={W},{H}", "--virtual-time-budget=3000",
                    f"--screenshot={png}", src.as_uri()], check=True, capture_output=True, timeout=90)
    out = ROOT / "og-image.jpg"
    Image.open(png).convert("RGB").crop((0, 0, W, H)).save(out, "JPEG", quality=88, optimize=True, progressive=True)
print("saved", out.name, out.stat().st_size // 1024, "KB")
