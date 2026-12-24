# gamestheory.org: hub

Landing page for **gamestheory.org**: a tile per game, bilingual (EN/PL,
auto-detected, switchable), pure static HTML/CSS/JS with no dependencies,
no tracking and a strict Content-Security-Policy.

Current tiles:

- **Two Buttons Dilemma** → https://twobuttons.gamestheory.org
- **CANDLE** → https://candles.gamestheory.org
- **Wind Tunnel** → https://tunnel.gamestheory.org
- **Morse Trainer** → https://morse.gamestheory.org (repo: caspar-11-code/morse-trainer, Android APK in its releases)

Apps: **SHAFFÈ** (`/shaffe/`) and **Męczydupek / AssPainer** (`/meczydupek/`), self-contained
product pages copied here from their own projects.

## Themes

Dark by default whatever the system says, light on request (button in the header). The choice is
kept in `localStorage` under `gt-theme`, shared with the Męczydupek page and its panel demo.
`theme.js` applies it before the first paint, `hub.js` runs the button. Every colour, also inside
the card artwork, is a variable at the top of `styles.css` (`:root` and `:root[data-theme="light"]`),
so new artwork should use `var(--a-…)` for anything that must change with the theme.

After changing `styles.css`, `hub.js` or `theme.js` raise the `?v=` numbers in `index.html` and
`404.html` (browsers keep the files for a few hours). `404.html` is served for every address that
does not exist. `python tools/og-image.py` rebuilds the share picture from the real artwork.

## Adding a new game tile

1. Copy one of the `<a class="card">…</a>` blocks in `index.html` and point
   it at the new subdomain.
2. Add the description strings (EN + PL) to the `STR` dictionary in `hub.js`
   and reference them via `data-i18n`.
3. Commit + push. Cloudflare Pages deploys automatically.

## License

[PolyForm Noncommercial License 1.0.0](LICENSE). Copyright Kacper (2026).
