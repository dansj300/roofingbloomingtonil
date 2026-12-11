# Site structure

Three options proposed 2026-12-11 from [recon-report.md](recon-report.md) and the keyword data in [niche.md](niche.md) (Source: Ahrefs, 2026-12-11). **Owner chose Option C on 2026-12-11.** A and B are kept below as the growth path. Nothing built yet. Related: [competitors.md](competitors.md), [towns.md](towns.md), [business.md](business.md), [on-page-rules.md](on-page-rules.md), [aeo-rules.md](aeo-rules.md).

Recon codes: **CP** = common pattern, **G** = gap, numbered as in [recon-report.md](recon-report.md). Volumes are US monthly searches (Ahrefs).

## Shared by all three
- Same pattern as the sister sites (owner, 2026-12-11): `/services/name/`, `/service-areas/town-il/`, `/guides/name/`; hub pages so every menu item is a real page.
- Phone and free estimate button in the header of every page (CP1, CP2; G8: four of nine make the phone hard to tap).
- Every H2 a homeowner's question; FAQ schema wherever an FAQ appears (G5; FAQ schema on only 3 of 9).
- "Bloomington, IL" and "Normal, IL" with the state, always ([on-page-rules.md](on-page-rules.md)).
- Residential only. No reviews, financing, warranty or pricing pages: they're common patterns (CP6), but the claims rules forbid them until a roofer is attached.
- The owner's matching-service disclosure in the homepage footer.
- Surrounding towns: the four with search demand (Normal 430, Clinton 30, Pontiac 30, Hudson 20). A 5th or 6th town has no data (see [towns.md](towns.md)); open for the owner.

## Option A, the mirror (17 pages)
```
Home (roofing Bloomington, IL)
├── Services (hub)
│   ├── Roof Replacement
│   ├── Roof Repair
│   ├── Hail and Storm Damage
│   ├── Roof Inspection
│   ├── Shingle Roofs
│   └── Metal Roofs
├── Service Areas (hub)
│   ├── Normal, IL
│   ├── Clinton, IL
│   ├── Pontiac, IL
│   └── Hudson, IL
├── About
├── Free Estimate (contact)
├── FAQ
└── Privacy Policy
```

## Option B, competitor informed (27 pages, plus up to 2 open towns)
```
Home: CP1; "roofing companies bloomington il" 200, "roofers" 150, "roofing" 100 (KD 9); G6, only Sundown puts the town in title and H1
├── Services (hub)
│   ├── Roof Replacement: CP4 (6 of 9 have the page); 100 Bloomington + 50 Normal
│   ├── Roof Repair: CP4 (5 of 9); 100 Bloomington + 100 Normal
│   ├── Hail and Storm Damage: CP3 (5 of 9 have a storm page); "hail damage roof bloomington il" 70; owner Q2
│   ├── Insurance Claim Help: CP3; Sundown's 1,568-word claims page is the benchmark; G1 (no source cited anywhere)
│   ├── Roof Inspection: Aloha, Normal Roofing Co., C & W; 20
│   ├── Emergency Roof Repair: C & W, Aloha, Normal Roofing Co., Cupples "24/7"
│   ├── Metal Roofs: Sundown, Central; "metal roofing bloomington il" 80
│   ├── Shingle Roofs: Sundown, Central, Normal Roofing Co.
│   └── Flat and Low-Slope Roofs: Sundown, Normal Roofing Co., All Seasons
├── Service Areas (hub): CP5 (6 of 9 have town pages)
│   ├── Normal, IL: ~430 across variants; Cupples' 3,105-word page is the benchmark
│   ├── Clinton, IL: 30; G7, Popejoy 750 words, Aloha's page is a 404
│   ├── Pontiac, IL: 30; G7, no dedicated page among the nine
│   ├── Hudson, IL: 20; G7, no dedicated page among the nine
│   └── (5th and 6th town: open, no search data)
├── Bloomington Roofing Guides (hub)
│   ├── Hail in Bloomington, IL: Storm History from the National Weather Service: G1, G4
│   ├── Roof Permits in Bloomington, Normal and Clinton: G2 ("permit" on 2 of 25 pages)
│   ├── How to Check a Roofer's Illinois License: G3 (nobody explains it)
│   ├── Bloomington-Normal Neighborhoods and Their Roofs: Cupples' named neighborhoods are the only local depth; G6
│   └── Repair or Replace?: Sundown and Aloha both have it; "People Also Ask" topics
├── About
├── Free Estimate (contact): CP1
├── FAQ: G5; the four "People Also Ask" questions from the results page
└── Privacy Policy
```

## Option C, the hybrid (15 pages)
```
Home (roofing Bloomington, IL)
├── Services (hub)
│   ├── Roof Replacement
│   ├── Roof Repair
│   └── Hail Damage and Insurance Claims          ← finding 1
├── Service Areas (hub)                            ← finding 2
│   ├── Normal, IL
│   ├── Clinton, IL
│   ├── Pontiac, IL
│   └── Hudson, IL
├── Bloomington Roof Permits and Roofer Licenses   ← finding 3
├── About
├── Free Estimate (contact)
├── FAQ
└── Privacy Policy
```
The three recon findings it carries:
1. **Hail damage and insurance claims on one page.** CP3 (5 of 9 have a storm page), the biggest service-specific search ("hail damage roof bloomington il", 70), and the owner's Q2 pillar. Built to beat Sundown's claims page, with Illinois Department of Insurance and National Weather Service sources (G1, G4).
2. **A real page for every town with demand.** CP5, and G7: outside Cupples' Normal page, competitor town coverage is thin or broken. Normal alone is ~430 searches a month.
3. **Official sources, starting with permits and licenses.** G1, G2, G3: zero of 25 competitor pages cite an official source, explain permits, or say how to check a license. One page, like Harrisburg's permits page, plus sourced facts throughout. Question H2s and the header phone (G5, G8) cost no extra pages.

## Comparison
| | A, mirror | B, competitor informed | C, hybrid |
|---|---|---|---|
| Pages | 17 | 27 (+2 open towns) | 15 |
| Wins | Every core search, including metal roofing (80); looks complete | Every pattern and every gap; the deepest local and AI-quotable coverage | All demand that matters plus the three biggest gaps; same shape as the sister sites; ships today |
| Risks | Material pages (shingle, metal) are thin with no proof to show; ignores the gaps that set us apart | Most facts to source (permits in 3 places, NWS hail history, licensing, neighborhoods); many 0-volume pages; most owner pasting | Metal roofing (80) and repair-or-replace wait until after launch; no separate inspection or emergency page |
| Build time, this session | 5-7 hours | 2-3 days (sourcing is the bottleneck) | 4-5 hours |

Build time covers the theme (header, footer, title map, schema script, copied and adapted from the sister sites), page markup, sourcing facts, and the owner creating and pasting each page. Metairie's 14-page C build went from structure to all pages live on 2026-12-03 in one day.

## Decision
**Option C, chosen by the owner 2026-12-11** (15 pages). Grow toward B after launch, starting with Metal Roofs (80 searches a month) and the guide pages (hail history, repair or replace, neighborhoods).
- Surrounding towns: the four with search demand, Normal, Clinton, Pontiac and Hudson. Choosing C settles the town count at four for launch; a 5th or 6th town (owner's Q3 asked for 5 to 6) waits for data or the owner's word.

## Build status (step 10, started 2026-12-11)
Page markup lives in `pages/NN-slug.html`; schema files are built by `scripts/build-schema.py` into the theme's `schema/` folder. Theme (header, footer, page template, title map, photos) deployed 2026-12-11.

| # | Page | Slug | Status |
|---|---|---|---|
| 1 | Home | / (front page) | posted by owner 2026-12-11; verified live (front page setting still pending) |
| 2 | Services (hub) | /services/ | posted, verified live 2026-12-11 |
| 3 | Roof Replacement | /services/roof-replacement/ | posted, verified live 2026-12-11 |
| 4 | Roof Repair | /services/roof-repair/ | posted, verified live 2026-12-11 |
| 5 | Hail Damage and Insurance Claims | /services/hail-damage/ | posted, verified live 2026-12-11 |
| 6 | Service Areas (hub) | /service-areas/ | posted, verified live 2026-12-11 |
| 7 | Normal, IL | /service-areas/normal-il/ | posted, verified live 2026-12-11 |
| 8 | Hudson, IL | /service-areas/hudson-il/ | posted, verified live 2026-12-11 |
| 9 | Clinton, IL | /service-areas/clinton-il/ | posted, verified live 2026-12-11 |
| 10 | Pontiac, IL | /service-areas/pontiac-il/ | posted, verified live 2026-12-11 |
| 11 | Roof Permits and Roofer Licenses | /roof-permits-licenses/ | posted, verified live 2026-12-11 |
| 12 | About | /about/ | posted, verified live 2026-12-11 |
| 13 | Contact (free estimate) | /contact/ | posted, form verified live 2026-12-11 |
| 14 | FAQ | /faq/ | posted, verified live 2026-12-11 (14 questions in FAQPage schema) |
| 15 | Privacy Policy | /privacy-policy/ | posted, verified live 2026-12-11 |
Page order: hubs before their spokes, so each spoke can be given its parent when created. Permits page sits at the top level (no guides hub in Option C).

### Live sitemap and link audit (2026-12-11, all 15 pages posted)
Counted from the live pages, page content only (header menu and footer links not counted). "Links" = in-content internal links; "to" = distinct other pages linked; "from" = distinct pages linking in.

```
/                                   Home                         H2 7   links 14  to 12  from 5
├── /services/                      Services hub                 H2 5   links 14  to 11  from 9
│   ├── roof-replacement/           Roof Replacement             H2 7   links  9  to  5  from 10
│   ├── roof-repair/                Roof Repair                  H2 7   links  8  to  5  from 9
│   └── hail-damage/                Hail Damage and Claims       H2 7   links  8  to  7  from 12
├── /service-areas/                 Service Areas hub            H2 5   links 11  to 10  from 9
│   ├── normal-il/                  Normal, IL                   H2 6   links  8  to  7  from 6
│   ├── hudson-il/                  Hudson, IL                   H2 5   links  8  to  7  from 6
│   ├── clinton-il/                 Clinton, IL                  H2 5   links  8  to  7  from 7
│   └── pontiac-il/                 Pontiac, IL                  H2 6   links  8  to  7  from 8
├── /roof-permits-licenses/         Permits and Licenses         H2 6   links 11  to 10  from 12
├── /about/                         About                        H2 4   links  6  to  5  from 0 (menu + footer only)
├── /contact/                       Contact (Fluent Forms)       H2 4   links  5  to  5  from 14
├── /faq/                           FAQ (FAQPage, 14 Qs)         H2 14  links 12  to 11  from 3
└── /privacy-policy/                Privacy Policy               H2 7   links  3  to  2  from 1
```
133 in-content internal links; no links to missing pages. Every page has 1 H1 and its JSON-LD schema.
