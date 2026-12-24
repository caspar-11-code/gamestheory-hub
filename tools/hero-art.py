# Draws the hero illustration on the home page: a payoff matrix whose chosen outcome grows into a decision tree
# with the six products as leaves. Usage: python tools/hero-art.py   (rewrites the block between the hero-art markers
# in index.html). No inline styles: the site CSP allows only styles.css, so colours are SVG attributes.
from pathlib import Path

P = Path(__file__).resolve().parent.parent / "index.html"
CX, CY, A = 300, 352, 100          # board centre and half side (2:1 isometric)


def iso(u, v, z=0):
    return CX + (u - v), CY + (u + v) * .5 - z


def pts(*p):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in p)


def block(u0, v0, u1, v1, z0, z1, top, left, right, stroke):
    a, b, c, d = iso(u0, v0, z1), iso(u1, v0, z1), iso(u1, v1, z1), iso(u0, v1, z1)
    b0, c0, d0 = iso(u1, v0, z0), iso(u1, v1, z0), iso(u0, v1, z0)
    return (f'<polygon points="{pts(d, c, c0, d0)}" fill="{left}" /><polygon points="{pts(c, b, b0, c0)}" fill="{right}" />'
            f'<polygon points="{pts(a, b, c, d)}" fill="{top}" stroke="{stroke}" stroke-width="1.2" stroke-linejoin="round" />')


def payoff(u, v, z, r, b, dim=False):
    x, y = iso(u, v, z)
    o = ' opacity=".62"' if dim else ""
    return (f'<text transform="matrix(1 .5 -1 .5 {x:.1f} {y:.1f})" x="0" y="9" text-anchor="middle" font-size="27" font-weight="800" '
            f'font-family="ui-monospace, Cascadia Code, Consolas, Menlo, monospace"{o}><tspan fill="#ff8a86">{r}</tspan><tspan fill="#8db4ff" dx="9">{b}</tspan></text>')


def pawn(x, y, n):
    return (f'<ellipse cx="{x}" cy="{y + 2}" rx="19" ry="8" fill="#000" opacity=".45" />'
            f'<path d="M{x - 15} {y - 2} C{x - 13} {y - 12} {x - 6} {y - 15} {x - 5} {y - 30} H{x + 5} C{x + 6} {y - 15} {x + 13} {y - 12} {x + 15} {y - 2} A15 6 0 0 1 {x - 15} {y - 2} Z" fill="url(#hg-p{n})" />'
            f'<ellipse cx="{x}" cy="{y - 30}" rx="9" ry="3.6" fill="url(#hg-h{n})" /><circle cx="{x}" cy="{y - 41}" r="11" fill="url(#hg-h{n})" />')


# ---- leaves: id, centre, colours (top, bottom, accent), icon, links ----
ICONS = {
    "tb": '<g><ellipse cx="-15" cy="9" rx="17" ry="8" fill="#131a28" /><path d="M-29 1 V8 A14 6.4 0 0 0 -1 8 V1 Z" fill="#8f1c25" /><ellipse cx="-15" cy="1" rx="14" ry="6.6" fill="#ff6b6b" /><ellipse cx="-18" cy="-1.4" rx="6" ry="2" fill="#fff" opacity=".5" />'
          '<ellipse cx="16" cy="9" rx="17" ry="8" fill="#131a28" /><path d="M2 1 V8 A14 6.4 0 0 0 30 8 V1 Z" fill="#2350b8" /><ellipse cx="16" cy="1" rx="14" ry="6.6" fill="#6fa3ff" /><ellipse cx="13" cy="-1.4" rx="6" ry="2" fill="#fff" opacity=".5" /></g>',
    "cd": '<g stroke-linecap="round"><path d="M-22 -2 V22 M-8 -10 V16 M6 -16 V8" stroke="#dff7ec" stroke-width="2" opacity=".8" /><rect x="-26.500" y="4" width="9" height="13" rx="2" fill="#35e0a1" /><rect x="-12.500" y="-4" width="9" height="13" rx="2" fill="#ff6f73" /><rect x="1.500" y="-11" width="9" height="14" rx="2" fill="#35e0a1" /><rect x="16" y="-21" width="11" height="19" rx="2.500" fill="none" stroke="#ffc46b" stroke-width="2" stroke-dasharray="3.500 3.500" /><path d="M-27 20 L-8 9 L6 0 L21 -10" fill="none" stroke="#ffc46b" stroke-width="2" opacity=".55" /></g>',
    "wt": '<g fill="none" stroke-linecap="round" stroke-width="3.600"><path d="M-27 -10 H6 C17 -10 18 -24 8 -24 C3 -24 1 -20.500 2 -17.500" stroke="#fff" /><path d="M-27 1 H19 C30 1 30 -12.500 21 -12.500" stroke="#d9f6ff" /><path d="M-27 12 H8 C19 12 19 25 9.500 25 C5 25 3 22 3.800 19" stroke="#a7e8fb" /></g>',
    "mo": '<g><path d="M-26 8 H-17 V-13 H-8 V8 H1 V-13 H20 V8 H27" fill="none" stroke="#fff3da" stroke-width="3.600" stroke-linecap="round" stroke-linejoin="round" /><circle cx="-12.500" cy="20" r="3.200" fill="#3a2203" /><rect x="0" y="16.800" width="21" height="6.400" rx="3.200" fill="#3a2203" /></g>',
    "sh": '<g transform="translate(-32 -32)" fill="none" stroke-width="3.600" stroke-linecap="round" stroke-linejoin="round"><path d="M29.500 28V25.500C29.500 23 33.700 22 33.700 18.400A4.200 4.200 0 0 0 25.300 18.400M29.500 28 45.500 37.500H13.500Z" stroke="#faf7f0" /><path d="M13.500 37.500V39.500A11.500 11.500 0 0 0 25 51H34A11.500 11.500 0 0 0 45.500 39.500V37.500M45.500 40.500H47A4.250 4.250 0 0 1 47 49H43.700" stroke="#f2dec8" /></g>',
    "mz": '<g transform="translate(-30.500 -32) scale(1.050)"><path d="M15 13h25a6 6 0 0 1 6 6v11a6 6 0 0 1-6 6H25l-8 7v-7h-2a6 6 0 0 1-6-6V19a6 6 0 0 1 6-6z" fill="none" stroke="#efeaff" stroke-width="3.600" stroke-linejoin="round" /><circle cx="45" cy="44" r="10.500" fill="#1b1f3b" stroke="#ffc46b" stroke-width="3.600" /><path d="M45 38.500v5.500l4 2.800" fill="none" stroke="#ffc46b" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" /></g>',
}
NODE_G, NODE_A = (232, 178), (436, 184)
LEAVES = [
    ("tb", 52, 190, "#33405c", "#151d2e", "#ff8a86", NODE_G, 'href="https://twobuttons.gamestheory.org/"', "Two Buttons Dilemma"),
    ("cd", 112, 84, "#1c6b55", "#0b2e27", "#35e0a1", NODE_G, 'href="https://candles.gamestheory.org/"', "CANDLE"),
    ("wt", 226, 44, "#2aa7d6", "#0f4f86", "#6fd6f7", NODE_G, 'href="https://tunnel.gamestheory.org/"', "Wind Tunnel"),
    ("mo", 342, 60, "#f7b44f", "#b8690f", "#ffc46b", NODE_G, 'href="https://morse.gamestheory.org/"', "Morse Trainer"),
    ("sh", 470, 76, "#5b8160", "#2f4632", "#b5d6b0", NODE_A, 'href="/shaffe/en/" data-href-en="/shaffe/en/" data-href-pl="/shaffe/"', "SHAFFÈ"),
    ("mz", 546, 184, "#7566f0", "#31298c", "#b3a9ff", NODE_A, 'href="/meczydupek/en/" data-href-en="/meczydupek/en/" data-href-pl="/meczydupek/"', "Męczydupek / AssPainer"),
]
T = 37                              # half of a tile


def edge(n, x, y):
    nx, ny = n
    if abs(x - nx) > 90 and y > ny - 60:            # leaf beside the node: leave sideways
        s = 1 if x > nx else -1
        return f"M{nx} {ny} C{nx + s * 40} {ny} {x + s * -(T + 42)} {y} {x - s * T} {y}"
    return f"M{nx} {ny} C{nx} {ny - 44} {x} {y + T + 46} {x} {y + T}"


def build():
    o = ['<svg class="hero__art" viewBox="0 0 600 478" aria-hidden="true" focusable="false">', "<defs>"]
    for i, _, _, a, b, *_ in LEAVES:
        o.append(f'<linearGradient id="hg-{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}" /><stop offset="1" stop-color="{b}" /></linearGradient>')
    o.append('''<linearGradient id="hg-pr" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ff8a86" /><stop offset=".45" stop-color="#e8434c" /><stop offset="1" stop-color="#7c1620" /></linearGradient>
          <linearGradient id="hg-pb" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#a4c4ff" /><stop offset=".45" stop-color="#4f8cff" /><stop offset="1" stop-color="#1b3b8c" /></linearGradient>
          <radialGradient id="hg-hr" cx=".36" cy=".3" r=".8"><stop offset="0" stop-color="#ffd0cd" /><stop offset=".4" stop-color="#f0555c" /><stop offset="1" stop-color="#8f1c25" /></radialGradient>
          <radialGradient id="hg-hb" cx=".36" cy=".3" r=".8"><stop offset="0" stop-color="#dbe8ff" /><stop offset=".4" stop-color="#5a94ff" /><stop offset="1" stop-color="#1f459f" /></radialGradient>
          <radialGradient id="hg-glow"><stop offset="0" stop-color="#2f6bff" stop-opacity=".34" /><stop offset=".55" stop-color="#1f58d8" stop-opacity=".1" /><stop offset="1" stop-color="#1f58d8" stop-opacity="0" /></radialGradient>
          <radialGradient id="hg-pick"><stop offset="0" stop-color="#3df0b0" stop-opacity=".75" /><stop offset="1" stop-color="#16c784" stop-opacity="0" /></radialGradient>
          <linearGradient id="hg-beam" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#3df0b0" /><stop offset="1" stop-color="#7aa8ff" /></linearGradient>
          <linearGradient id="hg-cell" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#25334d" /><stop offset="1" stop-color="#172136" /></linearGradient>
          <linearGradient id="hg-win" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1d7f62" /><stop offset="1" stop-color="#0f4a3d" /></linearGradient>
          <linearGradient id="hg-shine" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".34" /><stop offset=".5" stop-color="#fff" stop-opacity="0" /></linearGradient>
          <pattern id="hg-dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.100" fill="#6b84b3" /></pattern>
          <radialGradient id="hg-fade"><stop offset=".2" stop-color="#fff" stop-opacity=".34" /><stop offset="1" stop-color="#fff" stop-opacity="0" /></radialGradient>
          <mask id="hg-mask"><rect width="600" height="478" fill="url(#hg-fade)" /></mask>''')
    o.append("</defs>")
    o.append('<rect width="600" height="478" fill="url(#hg-dots)" mask="url(#hg-mask)" /><ellipse cx="300" cy="300" rx="290" ry="200" fill="url(#hg-glow)" />')
    # board: shadow, base plate, four cells (the chosen one is raised)
    o.append(f'<ellipse cx="{CX}" cy="{CY + 44}" rx="216" ry="74" fill="#000" opacity=".42" />')
    g, w = 5, A
    o.append(block(-w - 9, -w - 9, w + 9, w + 9, -26, -12, "#121b2d", "#0c1322", "#0a101c", "#33456a"))
    cell = lambda u0, v0, u1, v1, z: block(u0, v0, u1, v1, -12, z, "url(#hg-cell)", "#131c2f", "#0f1727", "#3b4f78")
    win = block(-w, -w, -g / 2, -g / 2, -12, 12, "url(#hg-win)", "#0d5a45", "#0a4335", "#3df0b0")
    wx, wy = iso(-w / 2, -w / 2, 12)
    # tree behind the front cells
    o.append(f'<g class="hero__win">{win}<ellipse cx="{wx}" cy="{wy}" rx="86" ry="42" fill="url(#hg-pick)" /></g>')
    sx, sy = wx, 226
    trunk = f"M{wx} {wy} V{sy + 12}"
    o.append(f'<path d="{trunk}" stroke="url(#hg-beam)" stroke-width="9" opacity=".22" stroke-linecap="round" /><path d="M{wx - .01} {wy} L{wx} {sy + 12}" stroke="#7df5cb" stroke-width="3" stroke-linecap="round" />')
    for nx, ny in (NODE_G, NODE_A):
        d = f"M{sx} {sy + 12} C{sx} {sy - 22} {nx} {sy + 8} {nx} {ny}"
        o.append(f'<path d="{d}" fill="none" stroke="#5f8fe8" stroke-width="2.600" stroke-linecap="round" />')
    o.append(f'<circle cx="{sx}" cy="{sy + 12}" r="6.500" fill="#0b0f17" stroke="#7df5cb" stroke-width="3" />')
    for k, (i, x, y, _, _, acc, n, link, name) in enumerate(LEAVES):
        d = edge(n, x, y)
        o.append(f'<a class="leaf leaf--{k + 1}" {link} tabindex="-1"><title>{name}</title>'
                 f'<path class="leaf__edge" d="{d}" fill="none" stroke="#425888" stroke-width="2.400" stroke-linecap="round" />'
                 f'<path class="leaf__pulse" d="{d}" pathLength="100" fill="none" stroke="{acc}" stroke-width="3.200" stroke-linecap="round" stroke-dasharray="12 200" stroke-dashoffset="14" />'
                 f'<g class="leaf__tile"><rect x="{x - T + 3}" y="{y - T + 9}" width="{2 * T - 6}" height="{2 * T - 4}" rx="20" fill="#000" opacity=".42" />'
                 f'<rect x="{x - T}" y="{y - T}" width="{2 * T}" height="{2 * T}" rx="20" fill="url(#hg-{i})" />'
                 f'<rect x="{x - T + .75}" y="{y - T + .75}" width="{2 * T - 1.5}" height="{2 * T - 1.5}" rx="19.300" fill="url(#hg-shine)" stroke="{acc}" stroke-opacity=".6" stroke-width="1.500" />'
                 f'<g transform="translate({x} {y})">{ICONS[i]}</g></g></a>')
    for (nx, ny), key, txt, hw in ((NODE_G, "nav_games", "Games", 36), (NODE_A, "nav_apps", "Apps", 44)):
        o.append(f'<rect x="{nx - hw}" y="{ny - 14}" width="{2 * hw}" height="28" rx="14" fill="#101a2e" stroke="#5f8fe8" stroke-width="1.600" />'
                 f'<text x="{nx}" y="{ny + 5}" text-anchor="middle" font-size="14" font-weight="700" fill="#e6edf3" font-family="-apple-system, Segoe UI, Roboto, Helvetica, Arial, sans-serif" data-i18n="{key}">{txt}</text>')
    o.append(payoff(-w / 2, -w / 2 + 25, 12, 3, 3))
    o.append(cell(g / 2, -w, w, -g / 2, 0) + payoff(w / 2, -w / 2, 0, 5, 0, True))
    o.append(cell(-w, g / 2, -g / 2, w, 0) + payoff(-w / 2, w / 2, 0, 0, 5, True))
    o.append(cell(g / 2, g / 2, w, w, 0) + payoff(w / 2, w / 2, 0, 1, 1, True))
    o.append(pawn(128, 436, "r") + pawn(472, 436, "b"))
    o.append("</svg>")
    return "\n        ".join(o)


if __name__ == "__main__":
    t = P.read_text(encoding="utf-8")
    a, b = "<!-- hero-art:start (tools/hero-art.py) -->", "<!-- hero-art:end -->"
    i, j = t.index(a) + len(a), t.index(b)
    svg = build()
    P.write_text(t[:i] + "\n        " + svg + "\n        " + t[j:], encoding="utf-8", newline="\n")
    print(f"hero art: {len(svg) / 1024:.1f} KB")
