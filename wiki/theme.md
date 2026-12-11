# Child theme

Where all customization lives, so Blocksy can update without touching our work. Related: [business.md](business.md).

- Path: `wp-content/themes/blocksy-child/` (same as the sister sites).
- Files: `style.css` (theme header: Theme Name "Bloomington Roofing", Template "blocksy", Version 1.0, plus brand color variables) and `functions.php` (loads Blocksy's stylesheet, then ours). Nothing else yet.
- Prefix for our names: `br-` in CSS, `br_` in PHP (Harrisburg uses `hr`, Metairie `mr`).
- Brand colors are **placeholders** (copied from Metairie's starting set) until the owner confirms: `--br-primary #1f3f73`, `--br-accent #b8401f`, `--br-dark #161616`, `--br-light #fcfbf7`, `--br-alt #f3f1ea`.
- Upload copy: `blocksy-child.zip` in the project root, for a one-time install through WordPress admin (Appearance > Themes > Add New > Upload Theme). After that, changes go over SFTP. The zip is kept out of git; the folder is what gets versioned.
