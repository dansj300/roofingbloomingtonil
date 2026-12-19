# AEO rules

Answer engine optimization: making the site easy for AI answer engines (Google's AI Overviews, ChatGPT, Perplexity, Copilot and similar) to quote and to recommend. Related: [on-page-rules.md](on-page-rules.md), [business.md](business.md), [towns.md](towns.md).

Sources: the four core rules come from the owner's step 7 prompt (marked **Owner**). Items marked **Sisters** were settled in the Harrisburg (2026-12-01) and Metairie (2026-12-04) AEO passes and apply here from the start (see `../RoofingMetairieLA.com/wiki/aeo-rules.md`). Anything else is working knowledge, **not yet verified**: verify at this build's AEO pass (step 11) and add the source.

## 1. Content an AI can quote cleanly (Owner)
- Each page opens with a self-contained answer that makes sense with no surrounding context. Same as the liftable first paragraph in [on-page-rules.md](on-page-rules.md).
- **First paragraph test (Sisters):** it names the business, says what it does, names the town as "Bloomington, IL" (or the page's own town with ", IL"), and says how fast. No word that depends on the page around it ("below", "here", an opening "Yes").
- Each H2 is a question. **The first sentence under it is a full sentence that restates the subject (Sisters)**: no bare "Yes.", "No.", "It depends.".
- Name things in full: "hail damage roof repair in Bloomington, IL", not "it" or "our service", in sentences meant to be lifted.
- State facts plainly with their source. A sourced, specific sentence is more quotable than a general one.
- One idea per paragraph. Tables and lists for comparisons and steps.
- Nothing essential hidden in images, tabs, click-to-load accordions or scripts.
- **Theme text repeated on every page is never an H2 (Sisters)**, so every H2 on the site is a buyer question.

## 2. Name, service and town identical everywhere (Owner)
- Written exactly the same on every page, header, footer, title tags, schema and any outside listing: **Bloomington Roofing** · **residential roofing contractor** · **Bloomington, IL**. See [business.md](business.md).
- **Town wording (Sisters, tightened for Bloomington):** "Bloomington, IL" (and "Normal, IL" and so on) wherever the town is named as a place in a title, heading, first paragraph or first answer sentence. The bare name only as a describing word ("Bloomington homeowners"), in official names ("City of Bloomington", "McLean County"), and in the Census Bureau's own label. Reason: Bloomington, IN and Bloomington, MN compete for the same name.
- **"Based in Bloomington, IL" is now used (owner, 2026-12-19)**, worded exactly that way everywhere; never "in the City of Bloomington" (city limits unverified for 1713 Tullamore Ave). Applied: schema description on every page (build script fails without it), footer description, meta descriptions for Home, Service Areas and About, and the first paragraphs of Home, About, Service Areas and the four town pages. "There" may stand for "Bloomington, IL" only in the same sentence that names it (Metairie rule).
- Phone and address, once they exist, identical everywhere, character for character.
- The WordPress Site Title must read "Bloomington Roofing" (Sisters: it leaks into feeds and the head of every page). Owner's click, at build time.

## 3. LocalBusiness schema on every page (Owner)
Schema is a block of structured data in the page code that tells machines who the business is.
- Every page carries LocalBusiness schema in JSON-LD, output by the child theme. **Sisters use type `RoofingContractor`**, a LocalBusiness subtype on schema.org.
- **Settled (2026-12-19):** `RoofingContractor` stays. The owner's disclosure went on the homepage footer, but the owner ruled that all copy keeps the contractor's "we" voice, and the schema matches that voice. See [business.md](business.md).
- Fields match the visible page exactly: name, URL, phone, area served, services.
- FAQ, breadcrumb and Service schema where the page has that content.
- **Never invent schema data.** No ratings, review counts, opening hours, address, price range or founding date unless real and confirmed.
- **How (Sisters):** a build script, `scripts/build-schema.py`, generates one JSON-LD file per page into the theme, refuses forbidden fields, and is re-run before any deploy that changes a title, meta description, phone, H1 or FAQ. Mirror it at the build step.
- Google lists `address` as the one required property for its LocalBusiness rich result (https://developers.google.com/search/docs/appearance/structured-data/local-business, cited by Sisters). The owner gave the address 2026-12-19 (see [business.md](business.md)), so every page's business node now carries `address`; towns stay in `areaServed`.

## 4. Eligibility in the indexes AI reads (Owner)
An answer engine can only cite a page it can find and read.
- Crawlable and indexed by Google and Bing; several AI engines draw on those two indexes.
- `robots.txt` blocks no search or AI crawler.
- An XML sitemap exists and is submitted.
- Google Search Console and Bing Webmaster Tools set up: owner's accounts, Claude supplies the clicks.
- WordPress's "discourage search engines" setting is off at launch. Owner's click.
- Pages load fast and carry their main content in the first HTML.
- **Kinsta temporary addresses send a "noindex" header (Sisters).** Nothing is indexed until roofing-bloomingtonil.com is attached at the ship step; confirm the header is gone then.

## Open questions
- Which AI crawlers to name in `robots.txt`: nothing is blocked today (checked 2026-12-19), so nothing needs naming.
- ~~"Based in Bloomington, IL"~~ Decided 2026-12-19: yes (see rule 2).
- Outside listings: no Google Business Profile (owner decision); non-Google directories only, decided at the phone layer step.

## AEO pass, 2026-12-19 (step 11): what was done and what we learned
Done on the owner's step 11 prompt, mirroring Harrisburg (2026-12-01) and Metairie (2026-12-04). See [log.md](log.md).

### Starting point
Pages were written to these rules from the start, so this was a cleanup. All 15 live pages matched `pages/` except Contact (the owner has not yet pasted the address paragraph). Every page already served valid schema and one meta description under 160 characters, through the theme.

### Schema (rule 3)
- Every page: `RoofingContractor` (a LocalBusiness subtype) with name, URL, description ("residential roofing contractor serving homes in Bloomington, IL and nearby towns, including Normal, Hudson, Clinton and Pontiac"), telephone `+1-309-250-3740`, PostalAddress (1713 Tullamore Ave, Suite A, Bloomington, IL 61704, US) and areaServed (five towns, each inside its county); plus `WebSite`, the page node and a breadcrumb trail (all but Home). Service and town pages add a `Service` with `serviceType`; FAQ is a `FAQPage` with all 14 questions.
- **Home is the fullest:** adds logo, image, slogan, `ContactPoint` and the catalog of the three services.
- The prompt's template placeholders map to: [BUSINESS NAME] = Bloomington Roofing, [TOWN] = Bloomington, IL, region = IL (in the address) plus counties (in areaServed). The "phone placeholder" is the real number, supplied 2026-12-19.
- ~~**Opening hours left out:** not supplied.~~ **Added 2026-12-19** (owner: same as the sisters): `OpeningHoursSpecification`, Sunday through Saturday, 09:00 to 17:00, on every page; the build script now requires it.
- "Service type" for the business is carried by the type `RoofingContractor`, the description and the Service nodes; schema.org has no `serviceType` on a LocalBusiness.
- Validated by `scripts/build-schema.py` (JSON parses, required fields, phone and address match, no forbidden fields, no placeholder) before deploy. Not done: Google's Rich Results Test, which needs the real domain (ship step).

### Liftable first paragraphs
Test applied, as an answer engine would: names the business, says what it does, names the town with ", IL", says how fast, and quotes cleanly with nothing around it. 12 of 15 passed. Failed and rewritten:
- **Roof Permits and Licenses (worst):** "...and this guide sets out which office issues it in each town..." depended on the page and never said what the business is. Now: "Bloomington Roofing, a residential roofing contractor, pulls the roof permit for every job in Bloomington, IL and nearby towns, where each town issues its own roof permit and every roofing contractor must hold an Illinois roofing license."
- Hail Damage: "we cover what is open" was unclear out of context; now "we put a temporary cover over any opening".
- Privacy Policy: dropped "This page explains what we collect..." (page-dependent).
- Length is not part of the test. The book's 300-character guide is a target, not a fail: first paragraphs run 264 to 339 characters, in line with the sisters (268 to 459).

### Question coverage
All 95 H2s on the 15 pages were already questions. Fixed 8 answer openings: 6 bare "Yes." / "No." (Hail Damage, Hudson, Pontiac, Permits, FAQ twice), 1 "It may:" (Normal), 1 "every service on this page" (Services). Each now opens with a full sentence that restates the subject.

### Entity sweep (live site, before fixes)
- "Bloomington Roofing": 164 occurrences, 0 variants. "residential roofing contractor": 41, 0 variants for the business ("a roofing contractor" in sentences about Illinois law means roofers in general, not drift). "Bloomington, IL": 327. "Normal, IL": 73.
- **Drift found: 8.** (1) Home "Bloomington, Illinois"; (2) Service Areas "Bloomington and Normal"; (3) Clinton "than Bloomington"; (4, 5) two Normal H2s with bare "Normal"; (6) Pontiac H2 "Pontiac's building code"; (7) Permits meta description "Bloomington, Normal, ... and Pontiac, IL"; (8) WordPress tagline "Roofing Services in Bloomington IL" (shows in /wp-json/ and anywhere WordPress uses it).
- **Fixed: 7** (6 in `pages/`, the owner re-pastes; 1 in the theme, deployed). The tagline is the owner's click in Settings → General.

### Wording rules settled in this pass
- **Owner's "identical" rule beats the book's "vary the place name" tip.** No "Bloomington, Illinois" in page text; always "Bloomington, IL" (on-page-rules.md updated).
- **Allowed exceptions, confirmed:** a town list after an anchored town ("Bloomington, IL and four nearby towns: Normal and Hudson..."); a repeat of the town later in a sentence that already says "Normal, IL"; possessives used as describing words ("Clinton's homes"); official names ("City of Pontiac's building code").
- **"Normal" never stands alone in a heading**, even as a describing word ("a Normal historic district" reads as the everyday word). Write "a historic district in Normal, IL".
- **Every promise of speed reads "one business day"**, including meta descriptions.
- A second paragraph may say "This page explains..." (the book's teaser); the first paragraph may not.

### Meta descriptions
All 15 are output by the theme (`br_seo_map()`); no admin edit needed. Two rewritten: Permits (town anchored) and Service Areas (now names the services and the reply time). All under 160; the build script fails any over 159 or without a town with ", IL".

### Eligibility (rule 4)
`robots.txt` blocks only /wp-admin/ and lists the sitemap. The temporary Kinsta address still sends `x-robots-tag: noindex`, expected until the ship step. WordPress Site Title reads "Bloomington Roofing".

### Scorecard (2026-12-19)
| Measure | Before | After |
|---|---|---|
| Pages with valid LocalBusiness schema | 15/15 | 15/15 (address, phone and, from 2026-12-19, hours on all) |
| Pages passing the liftable test | 12/15 | 15/15 (live, verified 2026-12-19) |
| H2s that are buyer questions | 95/95 | 95/95; 8 answer openings fixed |
| Entity drift | 8 found | 8 fixed (live, verified 2026-12-19) |
| Meta descriptions under 160, with service and town | 14/15 | 15/15 |

### Open after this pass
- ~~Owner re-pastes 11 pages plus the Contact address paragraph.~~ Done 2026-12-19 as targeted in-editor edits, one page at a time (far less work than full re-pastes for one-to-three-line changes). Two slips caught by the live check and fixed: Service Areas got a duplicated phrase (the "…" excerpt was pasted in), and Contact's address landed inside the previous paragraph with raw line breaks. **Lesson:** never give an excerpt with "…" as paste text; give the whole replacement paragraph. For multi-line blocks (address), hand over block markup for the code editor, not plain lines.
- ~~Tagline~~ Done: "Residential roofing contractor serving Bloomington, IL" (verified in /wp-json/).
- FAQ schema and the visible FAQ match, 14 of 14 answers. All 15 live pages match `pages/`.
- Still open: opening hours (not supplied); disclosure wording and voice; "based in Bloomington, IL" (owner's choice). **Step 11 complete.**

