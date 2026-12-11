# Deploy

How the child theme gets from this folder to the live site. Related: [theme.md](theme.md), [business.md](business.md).

## The loop (owner, 2026-12-11)
Every change: make the edit, commit with a clear message, run `scripts/deploy.sh`, push to GitHub, tell the owner "refresh".

## The script: `scripts/deploy.sh`
Copied from the Metairie build (itself copied from Harrisburg), where it is proven. Only the header comment changed.
- Uploads `wp-content/themes/blocksy-child` to `public/wp-content/themes/blocksy-child` on Kinsta over SFTP (Kinsta's SFTP login lands one level above the site root).
- Reads `SFTP_HOST`, `SFTP_PORT`, `SFTP_USER`, `SFTP_PASS` from `.env`. Never prints them; error output is masked.
- Only changed files: fingerprints of the last successful deploy live in `.deploy-manifest` (local only, not in git). One line per file.
- A theme file deleted locally is removed from the server on the next deploy.
- Options: `--all` (upload everything), `--dry-run` (show, send nothing), `--list` (list the server's theme folder).
- Uses the Mac's built-in `sftp`; nothing extra installed.

## Test run 2026-12-11
- Before: the theme folder did not exist on the server (zip not uploaded yet).
- `deploy-test.txt` plus `style.css` and `functions.php` uploaded; `--list` showed all three; the public URL served the test file (HTTP 200, host masked).
- Test file deleted locally; next deploy removed it from the server; `--list` confirmed only `style.css` and `functions.php` remain.
- **Consequence:** the deploy created the theme folder, so WordPress already sees "Bloomington Roofing" under Appearance → Themes. The owner should **Activate** it there rather than upload `blocksy-child.zip` (an upload would hit "destination folder already exists").

## GitHub
- Private repo: not yet connected. On 2026-12-11 the prompt still had the placeholder `[PRIVATE GITHUB REPO URL]`; `github.com/dansj300/roofingbloomingtonil` (the sister-site naming pattern) answered "Repository not found" — either not created, or the keychain token does not cover it.
- The keychain token is limited to named repos: each new repo must be added (GitHub → Settings → Developer settings → Fine-grained tokens → edit → Repository access, Contents: Read and write). Source: Metairie `wiki/deploy.md`.

## Checking work
- Mask the site host in every command that prints part of a live page (`sed "s#$H#[host]#g"`), including redirect targets. Trim spaces from `SITE_URL` and add `https://` if missing.
- Kinsta's page cache and CDN can serve stale copies after a deploy. Add a throwaway query string (`?nocache=123`) when checking; if the owner sees no change, clear cache in MyKinsta (Sites → site → Caching).
