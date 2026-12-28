# gamestheory.org: hub

Landing page for **gamestheory.org**: the apps first, each on its own wide stage (work, then personal), then a tile per game.
Bilingual (EN/PL, auto-detected, switchable), pure static HTML/CSS/JS with no dependencies,
no tracking and a strict Content-Security-Policy.

Games (tiles):

- **Two Buttons Dilemma** → https://twobuttons.gamestheory.org
- **CANDLE** → https://candles.gamestheory.org
- **Wind Tunnel** → https://tunnel.gamestheory.org
- **Morse Trainer** → https://morse.gamestheory.org (repo: caspar-11-code/morse-trainer, Android APK in its releases)

Apps (stages), in two groups:

- **Work:** **Męczydupek / AssPainer** (`/meczydupek/`) and **Acceptry** (`/acceptry/`)
- **Personal:** **SHAFFÈ** (`/shaffe/`) and **MioCanto** (`/miocanto/`, Polish in `/miocanto/pl/`), a Windows program for choir singers,
  beta (repo: caspar-11-code/miocanto, installer in its releases)

Their pages are copied here from their own projects. The first three are self-contained files. The MioCanto page is built with
`python site/build_site.py --hub <this folder>` and has no inline scripts or styles, so the strict policy for `/*` is enough and it is not
in `tools/csp.py`.

## Stages, tiles and their little scenes

A stage is an `<article class="poster poster--name">`: artwork, tags, name, one sentence, three points, one button and
one link. Its colours (`--p1`, `--p2`, `--pt`, `--pd`, `--pb` …) belong to the product and do not change with the theme.
Stages stand side by side with their artwork from 640 px up; below that the artwork is on top. The first button covers
the whole stage, the second link stays clickable above it.

Every artwork plays a short scene on hover and on keyboard focus (`:focus-visible`, so a stage clicked with the mouse does not keep
playing after the way back; `.rest` in `hub.js` does the same for a mouse position that is out of date). A touch screen has no hover, so there `hub.js` adds
`.live` to the stage or tile whose artwork is in the middle of the screen. Nothing moves with reduced motion.

## Themes

Dark by default whatever the system says, light on request (button in the header). The choice is
kept in `localStorage` under `gt-theme`, shared with the Męczydupek page and its panel demo.
`theme.js` applies it before the first paint, `hub.js` runs the button. Every colour, also inside
the card artwork, is a variable at the top of `styles.css` (`:root` and `:root[data-theme="light"]`),
so new artwork should use `var(--a-…)` for anything that must change with the theme.

After changing `styles.css`, `hub.js` or `theme.js` raise the `?v=` numbers in `index.html`, `about.html` and
`404.html` (browsers keep the files for a few hours). `404.html` is served for every address that
does not exist. `python tools/og-image.py` rebuilds the share picture from the real artwork.

## Content-Security-Policy of the product pages

`/shaffe/`, `/meczydupek/` and `/acceptry/` are single files with their scripts and styles inside. `_headers` allows exactly those scripts and
`<style>` blocks, by their sha256; anything else inline is blocked, only `style="..."` attributes work. After every change of these pages run `python tools/csp.py` (the publish scripts of
the products do it), `python tools/csp.py --check` only compares. Inline handlers such as `onclick=` do not work there.

Security contact: `/.well-known/security.txt`, the same file on every subdomain; renew `Expires` once a year.

## Adding a product (game or app)

Both the home page and the About page list every product, so a new one always goes into both:

1. **Home page** (`index.html`). A game is a copy of one `<a class="card">…</a>` tile, an app is a stage (see above) in the group
   it belongs to, Work or Personal. Point it
   at the new subdomain or folder and name it in the structured data, in the meta description and in the last paragraph.
2. **About page** (`about.html`). One `<a class="row">` under Work, Personal or Games, with the same description key as on the home page.
   The story on top gives examples, not a list: change it only when the new product tells it better. The page speaks as a small
   team ("we"), not as one person. It is the only About page: games and products do not get their own.
3. **Texts** (EN + PL) go to `STR` in `hub.js`, referenced with `data-i18n`. The long paragraphs of the About page
   (class `even`) are justified; Chrome cannot hyphenate Polish, so `BREAKS` in `hub.js` says where their longer words may break.
4. **Address.** A folder of this site: its pages in `sitemap.xml` and the folder in `FOLDERS` in `tools/csp.py`. A new subdomain:
   one more `Canonical` line in `/.well-known/security.txt`, here and in every game.
5. The list at the top of this file and the `?v=` numbers of the changed files.
6. **The way back.** Every game and product page has a home tile in its top bar (the house icon, next to theme and language) that
   leads to `https://gamestheory.org/?lang=` with the language of the page, labelled as the link to all games and apps.
7. **For search engines and AI assistants:** a few facts in `PRODUCTS` in `tools/guides.py`, then `python tools/ai.py` (next chapter).
8. `python tools/products.py` tells what is still missing. Then commit and push, Cloudflare Pages deploys automatically.

The same goes for changes: a new name, a new address, or a product that is out and loses its "Coming soon" tag.

## For search engines and AI assistants

Files that help people find the products through Google, Bing, ChatGPT, Claude, Gemini or Perplexity. They do not change what
people see on the home page and the product pages. One small link in the footer (Comparisons) leads to the guides. `python tools/ai.py` writes them, `--check` only compares:

- `llms.txt`: every product in plain text. No proof that assistants read it, but it costs nothing.
- `guides/`: comparison pages, one per real question, in both languages. Texts and rules for them: `tools/guides.py`. Facts about
  other products come from their own pages and carry a date (`CHECKED`); each page says when another tool is the better choice.
- Structured data in the `<head>` of product pages that come without it. `tools/csp.py` puts it back after a product is copied here.
- `robots.txt`: assistants may search and quote, copying texts for training is refused. In Cloudflare the same choice is
  Security → Settings → AI Crawler and Agent access policies: Search allowed, Training disallowed.

After a deploy `python tools/indexnow.py` tells Bing and others which addresses changed (the 32-character `.txt` file is its public key).

## License

Made by Kacper (KWH), copyright 2026. License: [PolyForm Noncommercial 1.0.0](LICENSE).

You may use, change and share this project for any noncommercial purpose. Every copy you pass on has to come with the license
and with the `Required Notice` line that says who made it. Commercial use needs a license from the author:
[write to me](https://gamestheory.org/meczydupek/en/#contact) or open an issue here.
