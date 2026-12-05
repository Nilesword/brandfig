# getbrandfig.com v2: redesign working notes

**Live since 2026-10-26.** The site now lives at the repo root: `build.py` writes `index.html` and `logo/`, `concepts/`,
`guidelines/`, `bento/`, `export/` (clean URLs), styled by `site.css`; assets in `img/` (decks, guides, loops, panels,
steps). Edit copy in `build.py`, run `python build.py`, commit, push. These notes are excluded from the published site
(`_config.yml`).

**2026-10-29 refinements:** (a shrinking hero that fit the first screen was tried and reverted: the owner prefers the
full 820 px stage with the panel at 360 × 720.) Hero pages and panel are WebP (half the
weight). Link previews: `img/og.jpg` (made from `notes/og.html`), Open Graph and Twitter tags and a canonical URL on every
page, `img/apple-touch-icon.png`. Old screenshots removed from `img/`. Older paths below that start with `v2/` or `img/...` inside v2 now live at the root.

Read this first when working on the new site. It holds every decision so far, so a new chat can pick up without
losing context. Keep it current after each session. The live site (`../index.html`, `../style.css`) is untouched
until the owner says to ship; nothing here is committed or pushed yet.

Sources of truth: product facts in `../../brandkit-figma-plugin/README.md`, voice in
`../../brandkit-figma-plugin/docs/brand-voice.md`, art direction in
`../../brandkit-figma-plugin/docs/community-design-direction.md`, the original page brief in
`../../brandkit-figma-plugin/docs/website-redesign-brief.md`.

## Process
- **Figma first**, then code. Design lives in the lab file (key `KiYNaekzc3oc3scGcuDK2c`), page **Website · v2**:
  desktop frame `getbrandfig.com · desktop 1440`, and the section **Website assets · panels** holds every panel image
  made for the site, with a note on how each was made. Every new panel goes there too.
- Motion and responsive behaviour are tried in a live prototype here (`hero-prototype.html`), because Figma can't play
  them. Preview it with the `brandfig-site` entry in `GitHub/.claude/launch.json` (port 5210):
  `http://localhost:5210/v2/hero-prototype.html`.

## Decided
- **Message:** everything is about Brandfig doing the repetitive parts so designers hand over faster. Tagline
  "Brand work, automated." Category line "Automation for brand designers, inside Figma". Sub-line (2026-10-20, automation voice): "Brandfig automates your brand design workflow, from construction
  to the final files. Create faster, ship sooner." Never relief framing ("no more redrawing", "tired of").
  Under the buttons: "3 days free, then $7/month. Cancel anytime." (no free tier since 2026-10-20) then
  the platforms as buttons, in the site's pill style (owner: small tags didn't fit): **Get it on Figma** with the Figma
  logo (links to the Community page, on every page), and a quieter, non-clickable **Adobe Illustrator · Coming soon** pill
  (dark #141418, the Illustrator app icon: #330000 square, orange #FF9A00 "Ai" in Geist). Hero only (owner removed it from Pricing). Never
  "Figma plugin today", never a date (the Illustrator panel is in development in `../../brandfig-illustrator`).
- **Structure:** the tools are told as three stages, not five separate blocks: **Create faster** (construction, base
  grids, clear space, lockups) · **Present sooner** (concept decks, bento) · **Hand over ready** (guidelines, export).
- **Look:** dark ink #0A0A0C, text #EDEDEA, quiet #8B8B93, Brandfig blue #133FFF for the main button. Flat colour, no
  glow or gradients. Geist only, letter spacing 0. Wide side margins (content 1200 px).
- **Panel rule:** never a crop of a panel that hides what it is, and never a redrawn one. Show the **real panel**
  (the plugin's current `ui.html`), whole, at the size Figma opens it: **360 × 720**, no Figma title bar. The content
  past 720 px is cut off by that size, just as in Figma. It is **filled** so it looks in use.
- **Hero panel:** Logo tool, **Construction** tab (owner's pick 2026-10-20: the tab looks better and shows we do
  construction too, while the rows show decks and guidelines). Horizontal, Vertical, Diagonal, Circles and Anchors on,
  Key lines, Draw construction ready, "Redraw when the logo changes" on. Caption under the hero: "Construction, concept
  decks and brand guidelines, built from your brand. Everything stays editable."
  The earlier Concepts-tab panel (Northwind / Wayfinder, `img/panels/concepts-filled@2x.png`) is kept for the
  Present sooner section.
- **Hero motion:** two rows of real template pages flow out to the right from **behind** the panel (desktop: nothing
  shows left of the panel). Top row 80 s loop, bottom 110 s. Never pauses on hover (owner's call);
  still under reduced motion. Phone (≤ 760 px): the rows run full width above
  the panel, which overlaps the lower row by 72 px; panel 300 px wide.
- **Slides (curated):** real plugin output only. "Northwind" appears once (the deck cover). No placeholder pages
  (the guide's construction / clear space / business card pages are intentionally "run the tool here" areas) and no
  Logoipsum wordmark. No "Overview" dividers and at most two type pages, so nothing repeats.
  - Top row: Northwind, Transit dot pattern, Kestrel, Fieldwork, Sundae, Riot Club, Basalt.
  - Bottom row: Northwind colour, Funhaus typefaces, Kestrel brief, Full Circle pattern, Fieldwork concept opener,
    Arcadia palette, Basalt type, Riot Club next steps, Transit contents, Sundae three words, Basalt thanks.
    Northwind's colour page comes first so it matches the panel. Only two colour pages (owner: too many palettes).
  - Owner swapped out (2026-10-20): Full Circle "Overview" divider, Transit app icons, Kestrel type. Many deck pages
    (Digital, Side by side, In use, References) are out because they show the Logoipsum wordmark or empty photo areas;
    the guides' pattern pages are empty "place the pattern" areas except Full Circle and Transit.
- **Not doing (for now):** running the Logo tool in Figma to make construction / clear space slides.

## Assets (`img/`)
- `img/decks/*.png`, `img/guides/*.png`: 960 × 540 exports of the lab file's template pages (Presentation designs,
  Plugin build · lab templates). Guide file names use the current template names (Northlight = signal, Blocklab =
  module, Loudhouse = statement, Funhaus = play, Full Circle = shape, Ribbon = bands, Bluebird = tone, Arcadia = arch).
- `img/panels/logo-construction@2x.png`: the hero panel, 720 × 1440 (2x).
- `img/panels/concepts-filled@2x.png`: Concepts tab filled with Northwind, for the Present sooner section.
- `img/wordmark.svg`: copy of `../img/wordmark.svg`.
- `slide-set.png`: both rows in order, for review. `hero-motion-preview.mp4`, `hero-phone-preview.png`: earlier previews.

## How to remake a panel image
In `../../brandfig-video`: `node sync-plugin-ui.mjs` (copies the plugin's current `ui.html`), then
`node panel-window.mjs <tool> <mode> <out.png> [on]`, e.g. `node panel-window.mjs logo construction out/panel.png draft.showCircles,draft.liveRedraw`
(`on` switches on controls by their `data-p`).
`panel-window.html` boots the real panel the way Figma does and answers its requests (logo previews, font list);
edit its `DOC` for different content. Then copy the PNG into `img/panels/` and upload it to the Figma assets section.

## Site structure (owner, 2026-10-20: split instead of one huge page)
- **Home** (`getbrandfig.com · desktop 1440`): hero · How it works · Tools (tabs showcase with the loops) · Pricing ·
  FAQ · footer. The "Why it's faster" band was removed (owner, 2026-10-22): the Tools loops already show it.
- **One page per tool** (`getbrandfig.com/<tool> · desktop 1440`, side by side on the Figma page): nav · tool hero
  (stage · tool, headline from the bank, sub-line, buttons) · real filled panel(s) + result · What's inside (one card per
  mode) · footer CTA.
  - `/logo` (Create faster): Clear space panel + the owner's real construction run on the pinwheel.
  - `/concepts` (Present sooner): Concepts panel + six Northwind deck pages.
  - `/guidelines` (Hand over ready): Brand assets panel + six Transit guide pages.
  - `/bento` (Present sooner): Bento panel (frame selected) + result area. **To do (owner):** run Bento on a 1920 × 1080
    frame and paste it in (note above that page in Figma).
  - `/export` (Hand over ready): two panels, Logos and Files ("Export 87 files"), plus "What's in the zip": the
    real folder tree from `src/main/export.js` with default settings (Northwind.zip > Northwind > Mark / Logotype /
    Full logo, each AI EPS PDF PNG SVG; Fonts.txt, Which file to use.pdf, guidelines PDF; 87 files).
- Home middle sections, each with its own look (owner: the card run felt bland): How it works steps each lead with a
  picture (the pinwheel selected with Figma's selection box; the five tool icons with Concepts on; the owner's real
  construction); Tools is a **tabs showcase** (owner picked it after two misses on cards): the five tools down the left (icon +
  name; the selected one shows its line and "See the … tool"), and on the right that tool's real filled panel plus its
  output. Figma shows Concepts selected (concepts panel + six Northwind pages). On the site each tab swaps in its own
  pair: Logo = Clear space panel + the construction run; Guidelines = Brand assets panel + Transit pages; Bento = Bento
  panel + (real bento still to come); Export = Files panel + the zip tree; Why it's faster is a full-width blue band of big white lines, no cards.
- Home Tools cards carry each tool's panel icon (Lucide, same as the plugin tabs). Pricing ends with the Illustrator
  "Coming soon" line.
- **Support email: contact@getbrandfig.com** (footer, Contact links). Already in the plugin; the live site's
  index/privacy/refund/terms now use it too (edited locally, not pushed).
- Panels in `img/panels/` (all also in the Figma assets section): logo-construction (home hero), logo-clear,
  concepts-filled, guidelines-assets, bento (`FRAME=1`), export-logos, export-files.
  `panel-window.html` holds Northwind's brand assets (`doc.brand`) so Guidelines and Export fill in.

- Transit's Typefaces page now has its own fuller layout in the plugin (`S.typefacesPage` in `src/main/skins.js`:
  specimen, name, use, a short note on how to set it, character set). The other templates keep the shared page.
  Lab page 406:731 and its copy on the Guidelines page match it; not committed.

## Footer (2026-10-22, all six pages)
Closing CTA ("Brand work, automated.", "Try every tool free for 3 days. Cancel anytime.", Start free trial + Get it on Figma),
then columns: wordmark + category line + contact@getbrandfig.com · Tools (five) · Product (Pricing, FAQ, Figma Community)
· Follow (Instagram, Threads) · Legal (Terms, Privacy, Refunds); bottom line "© 2026 Brandfig" and "Made by Nilesh Shukla
(Nilesword)" (no country). Space only, no rules.

## Tool loops (2026-10-21)
- `img/loops/<tool>.mp4` + `<tool>.jpg` (logo, concepts, guidelines, bento, export): silent, seamless loops of the real
  panel doing each tool's steps with the real output beside it (from `../../brandfig-video/features.html` loop mode;
  remake with `node render-loops.mjs` there). 1404 × 1080, H.264, 0.2 to 0.6 MB. Poster = the finished state.
- Used in the home Tools showcase (tab list narrowed to 232 px, video 936 × 720) and on each tool page (1200 × 923),
  replacing the panel + result images. In code: `<video autoplay muted loop playsinline preload="none" poster>`; load
  the clip when its tab opens; reduced motion shows the poster only.

## Built in code (2026-10-24, not live yet)
`build.py` writes `index.html` and the five tool pages (`logo.html`, `concepts.html`, `guidelines.html`, `bento.html`,
`export.html`) from shared parts (nav, buttons, footer, FAQ), styled by `site.css`. Edit copy in `build.py`, then
`python build.py`. Uses the Dodo checkout links (monthly, yearly) and the Community link from the live site; Instagram
and Threads point to @getbrandfig; legal links go to the live `../terms.html` etc. Loops lazy-load and play only when
visible; reduced motion shows the posters. Preview: `http://localhost:5210/v2/index.html`. The live site (`../index.html`)
is untouched until the owner says to ship; nothing committed.

## Next
- **Hero is layout B, product first (owner, 2026-10-20; the old eyebrow / headline / sub / buttons stack read like
  Akrivi's):** nav, then the stage (panel left, pages flowing out from behind it), then a one-line "Brand work,
  automated." (104 px), the sub-line, the three buttons in one row and the price note. No eyebrow, no caption.
0. **Done 2026-10-20:** no free tier. Every tool is Pro with the 3-day card trial; the plugin opens a welcome sheet on
   first launch and settings stay explorable without a license. Hero note, prototype and the live site's pricing and
   FAQ are updated.
   **Plan choice (no monthly/yearly toggle on v2):** the two pricing cards are the choice. "Monthly · $7/month" and
   "Yearly · $56/year, save 33%" (blue, featured), each with its own "Start free trial" button that opens that
   plan's Dodo checkout (both products carry the 3-day trial). Every other trial button on the site (nav "Try free
   for 3 days", hero, footer, tool pages) scrolls to `#pricing` instead of going straight to a checkout. Subhead:
   "Every tool, one key for two computers. Pick a plan; both start with 3 free days."
1. Owner reviews home + tool pages in Figma; runs Bento for the Bento page.
2. Build the pages in code (`index.html` + one HTML per tool, shared `style.css`); phone at 375 px; keep the Dodo and
   Community links.

## Open ideas (not decided)
- A one-time "build moment" on load: a cursor clicks the panel's main button, then the rows start flowing.


## SEO (2026-11-22)
- Search titles and descriptions live in `SEO` in `build.py` (keywords: logo construction grid, brand guidelines generator,
  logo concept presentation templates, brand bento grid, export logo files; all "for Figma"). Visible copy is unchanged.
- Structured data: WebSite + SoftwareApplication (offers $7 / $56, featureList, publisher) + FAQPage on home;
  BreadcrumbList on tool pages. No ratings (never invent them).
- `sitemap.xml` and `robots.txt` are generated by `build.py`.
- At launch Brandfig did not appear in search at all: submit the sitemap in Google Search Console and Bing Webmaster Tools.

## IndexNow (2026-11-23)
- Key file `8291206bcc9476f90046d8dd5e8ef3a7.txt` at the root (keep it). After any deploy that adds or changes pages, run
  `python notes/indexnow.py`: it sends every URL in `sitemap.xml` to Bing, Yandex, Seznam and Naver via api.indexnow.org.
- First submission 2026-11-23: 202 Accepted, 9 URLs.

## SEO, second pass (2026-11-25)
- Google had 0 pages on 24 Nov and lists 8 on 25 Nov (with the old titles; /concepts not yet). On 24 Nov Bing ranked the site first for "brandfig". Nothing on the site blocks Google.
- Tool pages (`PAGES` in `build.py`): a plain search line above the headline inside the h1 ("Logo construction for Figma"),
  How it works and a FAQ (template-page slides were removed the same day: the owner found them boring) that links between tools, with FAQPage data.
  "What's inside" is now an h2. The stage name ("Create faster") no longer sits above tool headlines.
- "Is it AI?" uses the owner's 24 Nov wording (no geometry).
- Sitemap: legal pages keep their own date.
- Search Console "video indexing" notices (owner saw 5, reason not checked yet): the loops illustrate the pages and aren't
  their main content. Video indexing is separate from page indexing. Don't add VideoObject just to clear them.

## Guides (2026-11-25)
- Search guides live in `GUIDES` in `build.py`, built to `guides/<slug>/` with Article, breadcrumb and FAQ data. First one:
  `guides/export-logo-files-from-figma/`, linked from the footer (Product column) and the Export page FAQ.
- Figma facts checked against help.figma.com (PNG, JPG, SVG, PDF only; SVG and PDF at 1x; text outlined in SVG by default).
- No template slides on tool pages: the owner decided the videos are enough. Search Console's video notice is
  "Video isn't on a watch page": harmless, don't press Validate Fix.
- Plan: 5 guides, not a blog (no schedule). Next: logo construction grid; clear space and minimum size; brand guidelines
  checklist; presenting logo concepts. Add a `/guides/` list page and a footer "Guides" link when the second one ships.
- 2026-11-25: second guide `guides/logo-construction-grid-in-figma/`, list page `guides/`, footer "Guides" link (replaces
  the direct export-guide link). Each guide's `tool` picks its loop. Left: clear space, guidelines checklist, presenting concepts. Guides is also in the top menu (owner asked
  for a page listing them all).
- 2026-11-25: three more guides: client logo package, clear space and minimum size, brand guidelines checklist. Subjects come
  from looking at what designers search for (and Akrivi's Learn topics); text is our own, never copied. The export guide's package section
  moved to the package guide. Next: presenting concepts (2), lockups, logo versions, base grids, file formats, bento. 2 or 3 a week.
- 2026-11-25: read Akrivi's Learn (12 articles in full, 16 by headings and opening) for how they write. What we took: open with a designer's
  moment, define the term early, a picture per section (still to do), link related guides ("More guides" at the end). Not their
  wording, order, examples, figures or pitches. No made-up experience claims.
- Guide pictures: `img/articles/`, all ET Robotics. Logo versions and colours are cropped from the real Logo pack (lab file 987:104); guideline pages
  from the film guide (brandfig-video/assets/features/et-guide-4..6); clear-space.svg is drawn with the plugin's drawClearSpace() measurements.
- Guide covers: 1:1, drawn by `notes/covers.py`. Rules, list and how to add one: `notes/GUIDE-COVERS.md`.
- Categories: `cat` on each guide, order in `CATS`; a category shows once it has a guide. Filter on /guides/, linkable (`/guides/#logo-files`).

## SEO, third pass (2026-11-30)
- Lighthouse before (live, mobile): home 88 performance / 94 accessibility, first paint 2.7 s. After (local): 95 / 100, first paint 1.2 s.
- Geist is self-hosted (`fonts/`, copied from the plugin) and preloaded; no Google Fonts request on generated pages.
  The hand-written legal pages still load Google Fonts (they use the old `style.css` with Geist Mono).
- Loop posters are `.webp` (30 to 60 KB, were 100 to 180 KB jpg). Images carry width and height.
- Footer column titles are `<p class="ct">`, not h4 (heading order). Contrast fixes: "Coming soon" text, selection label blue `#0a6cc7`.
- Structured data: one Organization (`/#org`) and Person (`/#nilesh`) that every page points to; WebPage on tool pages;
  CollectionPage + ItemList on /guides/; Article has the cover, section and language. LinkedIn added to sameAs and the footer.
- Tool pages end with their guides (Logo, Guidelines, Export). `404.html` (noindex) links home, tools and guides.
- Sitemap dates are honest: `notes/lastmod.json` keeps a hash per page; the date moves only when the page's content changes.
- Legal pages got a description and canonical link. Their nav still has old anchors (#features, #how), not fixed.
- Not fixable on GitHub Pages: cache lifetime (10 min) and compression settings. Cloudflare in front would fix both.
- 2026-12-01: three more guides: how to present logo concepts (opens Logo presentations), brand bento grid in Figma (opens Bento grids),
  brand book in Figma (for the "figma brand book" search seen in Search Console). Logo page now targets "logo construction plugin"
  (title, kicker, FAQ); for that search Google shows Figma Community and YouTube, so a YouTube tutorial is the other half.
- 2026-12-01 (second batch): logo lockups in Figma, logo file formats (vector, raster, PPI, DPI, with print widths for Figma),
  which logo grid to use. Subjects from Akrivi's Learn list; our angle: Figma steps, sizing by shape, Figma has no PPI setting.
- 2026-12-01: Illustrator launch prepared behind `AI_LIVE` in build.py (off). Everything it changes and what's left:
  `notes/ILLUSTRATOR-LAUNCH.md`.
- 2026-12-05 from Search Console queries: "Brand Fig" as alternateName (Organization and app); export guide title leads with
  "Figma to EPS and AI"; package guide says "logo deliverables" and its folder section is "an example"; clear space guide says
  "minimum logo size" and has "How much detail a logo can have"; new guide scale-logo-in-figma (German query "vektorlogo figma skalieren").
- 2026-12-05: favicon is now the "bfig" logo (owner retired the mark): favicon.ico (16/32/48), img/favicon-32/48/192/512.png
  (rounded corners), img/apple-touch-icon.png (square, iOS rounds it). Made from brandfig-social/brand/bfig-linkedin-400.png
  (a 400 px raster; redo from a vector when there is one). Organization logo in structured data: img/favicon-512.png.
- 2026-12-05: the Illustrator button (Coming soon, or Get it for Illustrator when AI_LIVE) now sits beside "Get it on Figma" everywhere: home, tool pages and the footer CTA on every page.
- 2026-12-05: phone header (under 520 px): wordmark 26 px, the trial button says "Try free" (40 px tall, same as the menu button), 8 px gaps.
- 2026-12-05: no blue tap highlight and no text selection when tapping buttons, tabs, menus and FAQ on phones (same fix as the old style.css, commit abfa320; it was lost in v2). Keyboard focus rings stay.
- 2026-12-05: the sticky bar no longer shrinks on scroll (padding 22 to 12 moved the page and made it flicker near the top). Fixed 16 px padding; only the background shade changes.
