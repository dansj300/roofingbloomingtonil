# Competitor recon, raw captures, 2026-12-11

Collected by Claude. Machine extracts of public pages: title tag, meta description, headings, link inventory, phone link counts by page region, button text, schema types, keyword counts. No page text was copied. `extractor.py` is Metairie's extractor with Illinois terms swapped in (IDFPR, Illinois license-number pattern 104.0…, hail, ice dam, McLean County, local town names). `browser-captures.txt` holds the same fields for pages that refuse plain downloads, read in Claude's built-in browser with JavaScript.

## Towns
The prompt left the service and towns as placeholders. Used: roofing; primary **Bloomington, IL**; tangential **Normal, IL** and **Clinton, IL**.
Why Clinton: Ahrefs batch, 2026-12-11 (286 units). Monthly US searches: Normal variants about 430 in total (roof repair normal il 100, roofing companies 80, roofing 70, roofers 70, contractors 60, roof replacement 50); roofers clinton il 30; roofers pontiac il 30; roofers hudson il 20. No data (zero) for Towanda, Downs, Heyworth, Le Roy, Lexington, Danvers, Carlock, Ellsworth, Eureka, El Paso, McLean County. Clinton tied Pontiac and is the nearer town (distance not yet sourced).

## How the nine sites were chosen
- **Bloomington:** Ahrefs SERP overview for "roofing bloomington il" (US, 2026-12-11, 70 units): a live Google results page. Organic order after skipping Angi, GAF, Yelp, BBB: Sundown Exteriors (4), All Seasons Roofing (7), TJ's Roofing (8). Next: Action Roofing (9), Collins Roofing (10), Nordine Remodeling (12). Map pack: All Seasons, Sundown, Aloha Construction.
- **Normal:** Ahrefs' stored results page for "roofing normal il" is years old (lists a 2016 Thumbtack page, Angie's List, and the unhyphenated roofingbloomingtonil.com titled "index"). Not used. Web search "roofing company Normal IL" with directories blocked, top three new sites: Central Roofing, Cupples Construction, Normal Roofing Company (roofingnormal.com). Next: Nussbaum Roofing, Collins, Normal Elite Roofing.
- **Clinton:** Ahrefs has no stored results page for "roofers clinton il" (50 units). Web search "roofing company Clinton IL": Aloha Construction, Popejoy Roofing, Ridge Line Roofing (skipped: Cloudflare-blocked, toll-free 833 number, non-local "me" domain), so C & W Roofing (Clinton-based) was taken. Cupples also ranked (already counted).
- Web search order comes from Claude's search tool, not a Google page viewed in Bloomington. A fair sample, not a certified top 3.
- Ahrefs total for recon: 456 units (286 keywords + 70 + 60 + 50 results pages).

## Files
- `<domain>_.txt`: homepage (script).
- `NN_<domain>_<path>.txt`: main service page, location page, and the storm or hail page where one exists (script).
- `browser-captures.txt`: All Seasons (home, roofing), Central Roofing (home, residential, Normal page), Aloha (home, roof replacement, the dead Clinton page, the Bloomington-Normal redirect).
- `allseasonsroofing-il.com_.txt`, `centralroofingllc.net_.txt`, `ridgelineroofingme.com_.txt`: failed script attempts (403 bot screen, connection failure), kept as evidence.

## Extractor quirk (same as Metairie)
Phone counts show `9202499554` for links written `tel:(309)%20249-9554`: the encoded space `%20` is read as digits. Checked: roofingnormal.com's links dial 309-249-9554. Not a competitor error.

## Extra checks
- Official-source terms across all pages (National Weather Service, NOAA, Storm Prediction Center, IDFPR, Financial and Professional Regulation, City of Bloomington, Town of Normal, building/code/inspections department, Department of Insurance): **zero** on every page. "permit": Cupples roofing page 5, Sundown insurance page 1, none elsewhere. "Illinois State University": Cupples Normal page 1. "neighborhood": Cupples Normal page 6. "State Farm": Aloha replacement page 1.
- Aloha's header phone link is 800-555-1234, a placeholder-style number, on every page checked.
