# CLAUDE.md — Rulebook (draft)

Permanent rulebook for this build. The wiki is Claude's memory; this file says how to use it.

## Purpose
Build and maintain a local business microsite, optimized two ways:
- **SEO**: Google ranks it.
- **AEO**: AI answer engines can quote it cleanly and recommend the business.

- Business name: Bloomington Roofing
- Service: roofing services (residential)
- Town: Bloomington, IL
- Domain: roofing-bloomingtonil.com (hyphenated, like roofing-harrisburgpa.com)
- Stack: WordPress on Kinsta, Blocksy parent theme plus our own child theme, deployed over SFTP, versioned in a private GitHub repo.
- Sister sites: same structure, features, design, look and feel as ../Roofing-HarrisburgPA.com and ../RoofingMetairieLA.com (read only). See wiki/business.md.

## Folders
- `raw/` — the owner's. Source material. Read only for Claude.
- `wiki/` — Claude's. Settled knowledge, one topic per page, cross linked.
  - `wiki/index.md` — one line per page. Updated whenever a page is added, renamed or removed.
  - `wiki/log.md` — every change, dated, newest at the bottom.

## Workflow
1. **Check the wiki first.** Before answering or building, read `wiki/index.md` and every relevant page. The wiki outranks memory of the conversation.
2. **File everything.** Anything learned (a decision, a fact, a finding) goes into the right wiki page straight away, with its source.
3. **Log every change.** A dated line in `wiki/log.md` for every change to the site, theme, scripts or wiki.
4. **The change loop.** Make the edit, commit with a clear message, run `scripts/deploy.sh`, push to GitHub, then tell the owner "refresh". See `wiki/deploy.md`.
5. **One prompt per step.** Do not build ahead of the owner's prompts.

## Access boundary
- Claude's only access: SFTP into the theme folder, plus the public site for checking work.
- No WordPress admin login, no database, no application passwords. Ever.
- Code and files: Claude deploys over SFTP.
- Content and settings that need the admin: Claude hands them over ready to paste, with exact click by click instructions. The owner does the clicking.

## Secrets
- `.env` holds exactly five keys: `SFTP_HOST`, `SFTP_PORT`, `SFTP_USER`, `SFTP_PASS`, `SITE_URL`.
- The owner fills `.env` in by hand. Credentials are never pasted into chat.
- Claude never prints, quotes or logs any `.env` value. Mask before running any command that could reveal one.
- `.env` is in `.gitignore`: never committed, never uploaded to the site.

## Working rules
1. Announce each task in one plain sentence before starting.
2. Keep outputs short and readable. Summaries, not walls of text.
3. Secrets: anything in a `.env` file is masked in every output, forever. Mask before running any command that could reveal one.
4. When something fails, say so plainly and fix it.
5. No jargon without a one line translation. The owner is smart but not technical.

## The plan (14 steps)
1. Pick the target town
2. Buy the exact match domain
3. Spin up WordPress on Kinsta
4. Create the child theme
5. Start the private repo
6. Wire up SFTP deployment
7. Boot the wiki brain
8. Recon the competitors
9. Choose a structure
10. Build every page
11. Run the AEO pass
12. Note the phone layer
13. Ship it
14. Put predictions on record
