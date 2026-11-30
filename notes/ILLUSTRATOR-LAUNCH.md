# Illustrator launch: what changes on the site

Decided (2026-12-01): installed by **downloading from getbrandfig.com**, **one license** for Figma and Illustrator
(same $7 / $56, same two computers), **Illustrator 2024 and newer**. Platforms not decided yet.

## The switch (in `build.py`)
- `AI_LIVE = False` keeps the site as it is. On launch day set it to `True`, then build, check and publish.
- `AI_DOWNLOAD`: the installer's address (a file in the repo or a release link). Must be real before going live.
- `AI_VERSIONS`: "Adobe Illustrator 2024 and newer". `AI_PLATFORMS`: fill in (e.g. "Windows and macOS"); left out while empty.
- Preview without changing the file: `BRANDFIG_AI=1 PYTHONUTF8=1 python build.py`, look at localhost:5210, then
  build again without it and delete `illustrator/` before committing.

## What `AI_LIVE = True` changes
- Home title and description say "for Figma and Illustrator".
- Home hero: "Adobe Illustrator, Coming soon" becomes a "Get it for Illustrator" button to /illustrator/.
- New page `/illustrator/`: aimed at "logo construction plugin for Illustrator" and "brand guidelines plugin for
  Illustrator". Download button, the five tools as they work in Illustrator, install steps, five questions,
  SoftwareApplication data for the Illustrator version.
- FAQ: "Is it coming to Illustrator?" becomes "Does it work in Illustrator?".
- Footer: "inside Figma and Illustrator", and an Illustrator link. Sitemap: /illustrator/ is added.
- Structured data: operatingSystem lists Illustrator.

## Still to do before launch (not covered by the switch)
- [ ] The installer and its address (`AI_DOWNLOAD`). Check the install steps on the page match it (close Illustrator,
      run the installer, Window > Extensions > Brandfig). Platforms in `AI_PLATFORMS`.
- [ ] Legal pages (hand-written): terms.html and privacy.html only mention Figma (install from Figma Community, data stays
      in Figma, plugin storage). They need Illustrator wording. refund.html still mentions a free version (out of date).
      The owner reviews legal text.
- [ ] Illustrator pictures: a loop or screenshot of the panel in Illustrator for /illustrator/ (none exists yet).
      Use real output only.
- [ ] Plugin side: the upgrade sheet's Pro list gets "Installation guide" when Illustrator ships (see plugin notes).
- [ ] Tool pages and guides say "in Figma". Keep them (they rank for Figma searches); add Illustrator guides instead.

## After launch: search
Illustrator is where most logo grid searches are (Akrivi, Gridit and Gridcraft compete there). Guides to add, each with
Illustrator steps, a cover and a link to /illustrator/:
1. How to make a logo construction grid in Illustrator
2. How to export logo files from Illustrator (AI, EPS, PDF, SVG, PNG)
3. How to make brand guidelines in Illustrator
4. Logo clear space in Illustrator
- Ask for indexing of /illustrator/ and the home page in Search Console on launch day; run `python notes/indexnow.py`.
- Launch posts: lead with the problem (an Illustrator designer's moment), not the feature list.
