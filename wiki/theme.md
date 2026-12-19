# Child theme

Where all customization lives, so Blocksy can update without touching our work. Related: [business.md](business.md).

- Path: `wp-content/themes/blocksy-child/` (same as the sister sites).
- Files: `style.css` (theme header: Theme Name "Bloomington Roofing", Template "blocksy", Version 1.0, plus brand color variables) and `functions.php` (loads Blocksy's stylesheet, then ours). Nothing else yet.
- Prefix for our names: `br-` in CSS, `br_` in PHP (Harrisburg uses `hr`, Metairie `mr`).
- Brand colors: started as Metairie's placeholders; **matched to the logo 2026-12-19 (owner)**. See "Brand colors" below.
- Upload copy: `blocksy-child.zip` in the project root, for a one-time install through WordPress admin (Appearance > Themes > Add New > Upload Theme). After that, changes go over SFTP. The zip is kept out of git; the folder is what gets versioned.

## Build (step 10, 2026-12-11)
- Theme rebuilt from Metairie's (prefix `br`): `header.php` (top bar with phone, text brand "Bloomington Roofing" until a logo exists, menu location `br-primary`, call button), `footer.php` (closing call to action, link columns, disclosure slot), `page.php` (content only; the H1 lives in the page), `functions.php` (name, phone placeholder, disclosure constant, title and meta map, schema loader and fallback, image sizes, pages-only redirects, head trimming), `style.css` (Metairie's look, Domine and Poppins fonts, placeholder colors).
- Blocksy's own stylesheet is not loaded, as on the sister sites; Blocksy must still be installed as the parent.
- `BR_PHONE` is `309-250-3740` (owner, 2026-12-19); pages keep the placeholder and the theme swaps it on output; `BR_DISCLOSURE` is empty until the owner sends the wording (printed on the homepage footer only).
- Address `BR_STREET`/`BR_CITY`/`BR_REGION`/`BR_ZIP` = 1713 Tullamore Ave, Suite A, Bloomington, IL 61704 (owner, 2026-12-19): footer brand column, Contact page, schema `address` on every page. No hours yet.
- Photos: 12 compressed copies in `assets/img/` (all under 100 kB). Left out: "Bloomington Roof Inspection Crew-5" (shirt reads "Central Illinois Roofing", another company's name), "Suburban Roof Renovation in Progress-2" (dumpster sign reads "Bloomington Roofing / Roofing · Siding · Gutters" and shows manufacturer-branded underlayment and bundles: implies a real job, siding and gutters, and a manufacturer tie), "Autumn Gutter Installation" (gutters, off the roofing-only brief).
- Live check 2026-12-11: the site was running a theme named "Ipsum"; Blocksy (parent) is not installed. Owner to install Blocksy and activate "Bloomington Roofing".

## Logo and favicon (owner, 2026-12-19)
- Originals in `raw/` (kept out of git, as on Harrisburg). Web copies made with macOS `sips` plus a small Python compositor (no Pillow or ImageMagick on this Mac; Swift toolchain mismatched).
- Header logo: `assets/img/bloomington-roofing-logo.jpg`, 440x150, 33 KB, JPEG (the original has a white background and no transparency, which suits the white header). Shown 64px tall on desktop, 50px on phones (`.br-header .br-logo`). Replaces the text brand; alt text is the business name. Footer keeps the text name on the dark background.
- Favicon: `favicon-32.png`, `favicon-192.png`, `apple-touch-icon` `favicon-180.png`, printed by `br_favicon()` in the head. The original's inside is transparent, so the copies sit on a white rounded tile to stay readable on dark browser tabs.
- Schema: the home page's business node carries `logo` and `image` (the header logo), as on Harrisburg; the PHP fallback carries `logo`.

## Brand colors (owner, 2026-12-19: "Match the logo")
- Measured from the logo original by averaging its pixel clusters: navy **#08213e**, red **#a0191b**, gold **#c29c52**.
- `--br-navy #08213e`: headings, menu links, top bar, navy strip, footer, form focus ring, phone browser bar (`theme-color`).
- `--br-accent #a0191b` (hover `--br-accent-d #7f1416`): buttons, links, numbered steps, closing call-to-action band, form button.
- `--br-gold #c29c52`: a 4px rule along the top of the footer only.
- Unchanged: body text `#161616`, cream page `#fcfbf7`, alternate bands `#f3f1ea`, lines `#e4e0d6`.
- Contrast (WCAG): white on red 7.8:1, white on navy 15.8:1, red links on cream 7.6:1, footer text `#c9d1dc` on navy 10.3:1, legal `#a6b3c4` on navy 7.4:1. All pass AA, most AAA.

