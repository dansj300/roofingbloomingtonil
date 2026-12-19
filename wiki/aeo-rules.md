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
- **"Based in Bloomington, IL"** only once the owner supplies a real address (Sisters: no "based in" without one).
- Phone and address, once they exist, identical everywhere, character for character.
- The WordPress Site Title must read "Bloomington Roofing" (Sisters: it leaks into feeds and the head of every page). Owner's click, at build time.

## 3. LocalBusiness schema on every page (Owner)
Schema is a block of structured data in the page code that tells machines who the business is.
- Every page carries LocalBusiness schema in JSON-LD, output by the child theme. **Sisters use type `RoofingContractor`**, a LocalBusiness subtype on schema.org.
- **Open question (from the owner's matching-service disclosure, [business.md](business.md)):** is `RoofingContractor` still the honest type once the footer says the site matches customers with providers? Decide at the build or AEO step; do not guess.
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
- `RoofingContractor` versus the disclosure (rule 3).
- Which AI crawlers to name in `robots.txt`, from each engine's current documentation. Verify at the AEO pass.
- Outside listings: no Google Business Profile (owner decision); non-Google directories only, decided at the phone layer step.
