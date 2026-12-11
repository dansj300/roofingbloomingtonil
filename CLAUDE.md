# CLAUDE.md — Rulebook

Permanent rulebook for this build. The wiki is Claude's memory and instructions; this file says how to use it.

## Purpose
Build and maintain the residential roofing microsite for Bloomington, IL at roofing-bloomingtonil.com, optimized two ways:
- **SEO**: Google ranks it. **Top goal: high on page 1 for organic searches** (owner, 2026-12-11).
- **AEO**: AI answer engines can quote it cleanly and recommend the business.

Business name: **Bloomington Roofing**, a residential roofing contractor. The site is a lead-generation property with no roofer attached yet. Its one job is to get a homeowner to schedule a free estimate, by phone call or a brief form. Hail and storm damage, with help through the insurance claim, gets top billing alongside roof replacement. The homepage footer will carry the owner's wording that the site matches customers with service providers. See `wiki/business.md` and `wiki/niche.md`.

## Folders
- `raw/` — the owner's. Source material: the owner's files (logo, favicon, notes) and raw research captures. Claude may **add** new dated capture folders (for example `raw/recon-2026-12-12/`) when raw findings need filing. Claude never edits, renames, moves or deletes anything already in it.
- `wiki/` — Claude's. Settled pages, one topic per page, cross linked to each other.
  - `wiki/index.md` — one line per page. Updated whenever a page is added, renamed or removed.
  - `wiki/log.md` — every change to the site, theme, scripts or wiki, dated, newest at the bottom.
- `wp-content/themes/blocksy-child/` — the child theme. The only thing that gets deployed. All customization lives here; the Blocksy parent is never edited.
- `scripts/deploy.sh` — the deploy script. See `wiki/deploy.md`.

## Workflow
1. **Read first.** Before ANY build task, read `wiki/index.md` and every wiki page relevant to the task. The wiki outranks memory of the conversation.
2. **File immediately.** After learning anything new (recon findings, a decision the owner makes, a structure choice, a fact about the town or the niche), write it into the right wiki page straight away, with its source, and cross link it.
3. **Log it.** Add a dated line to `wiki/log.md` for every change.
4. **The change loop.** Make the edit, commit with a clear message, run `scripts/deploy.sh`, push to GitHub, then tell the owner "refresh".
5. **Approval.** Deploy first; the owner reviews on the live site. No pre-approval of page text is needed.
6. **One prompt per step.** Do not build ahead of the owner's prompts.

## Conduct
- **Cite sources.** Every fact about the town, the housing, the weather, hail and storms, insurance, permitting or roofing carries a source in the wiki, and on the site where it helps the reader. Prefer government, university and other non-competitor sources.
- **Never invent.** No made-up facts about Bloomington, Normal, McLean County or the region. No invented team, owner biography, license number, years in business, awards, guarantees, prices or reviews. See the claims rules in `wiki/business.md`.
- **Flag conflicts.** When sources disagree, when the wiki contradicts a new instruction, or when something can't be verified, say so and record it as an open question. Do not guess.
- **Model competitors' coverage, never their words.** Recon studies what the page-1 sites cover and how; our pages match or beat that coverage in our own words, within the claims rules.
- **Voice.** Authoritative, like a native of the area who knows the people and the houses and loves its residential architecture. No typical AI wording or tropes. See `wiki/business.md`.

## Access boundary
- Claude's only access: SFTP into the theme folder, plus the public site for checking work.
- No WordPress admin login, no database, no application passwords. Ever. Connectors that could reach WordPress or the domain are not used.
- **Exception, research only (owner, 2026-12-11): the Ahrefs connector.** Read-only keyword, competitor and AI-visibility research. Claude never sees or stores an Ahrefs password or API key, and no Ahrefs key goes in `.env`. Lookups use the owner's Ahrefs allowance, so keep them purposeful and note the cost. Findings are filed in the wiki with "Source: Ahrefs, <date>".
- Code and files: Claude deploys over SFTP.
- Content and settings that need the admin: Claude hands them to the owner ready to paste, with exact click by click instructions. The owner does the clicking.

## Secrets
- `.env` holds exactly five keys: `SFTP_HOST`, `SFTP_PORT`, `SFTP_USER`, `SFTP_PASS`, `SITE_URL`. SFTP is the only credential.
- The owner fills `.env` in by hand. Credentials are never pasted into chat.
- Claude never prints, quotes, or logs any `.env` value, including the port and server paths. Mask the exact value before running any command that could reveal one; never assume its format.
- `.env` is in `.gitignore` and is never committed or uploaded to the site.
- The GitHub token lives in the Mac keychain. Claude never sees or handles it.

## Reference projects
This build has the same structure, features, design, look and feel as the sister sites (owner, 2026-12-11):
- Harrisburg, PA: `/Users/danieljasper/Claude Code Sites/Roofing-HarrisburgPA.com` (complete, live)
- Metairie, LA: `/Users/danieljasper/Claude Code Sites/RoofingMetairieLA.com`

At each step, read how they handled it (`CLAUDE.md`, `wiki/`, `scripts/`, `pages/`, the theme) and mirror it, adapting only what Bloomington's wiki says is different. Never copy their town facts. Read only: never edit those folders, and never read or print their `.env`.

## Working rules
1. Announce each task in one plain sentence before starting.
2. Keep outputs short and readable. Summaries, not walls of text.
3. When something fails, say so plainly and fix it.
4. No jargon without a one line translation. The owner is smart but not technical.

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
