# Business

Who the site is, what it may claim, and how it talks. Source for everything here: the owner's instructions and interview answers, 2026-12-11. On Q1 the owner carried over the sister sites' model, call to action, claims rules, voice, approval and the no-Google-profile decision unchanged (text below adapted from `../RoofingMetairieLA.com/wiki/business.md`).

Related: [niche.md](niche.md), [towns.md](towns.md), [on-page-rules.md](on-page-rules.md), [aeo-rules.md](aeo-rules.md), [hosting.md](hosting.md), [theme.md](theme.md).

## Name, service, town, domain (decided)
- Business name: **Bloomington Roofing** (owner, 2026-12-11). Not a name clearance: the owner may want to check the Illinois Secretary of State business search.
- Service wording: **residential roofing contractor** (carried over from the sister sites). The owner's step 4 prompt said "Roofing Services"; that is the service line, not the business description.
- Town: **Bloomington, IL**.
- Domain: **roofing-bloomingtonil.com** (owner bought it at Namecheap, 2026-12-11). The unhyphenated roofingbloomingtonil.com belongs to someone else: never use or link to it. The project folder and GitHub repo keep the old spelling (names only). See [hosting.md](hosting.md).
- Written exactly this way everywhere. See [aeo-rules.md](aeo-rules.md) rule 2.

## Sister sites: same build (owner, 2026-12-11)
Same **site structure, features, design, look and feel** as Harrisburg (`../Roofing-HarrisburgPA.com`, live) and Metairie (`../RoofingMetairieLA.com`). At structure (step 9), pages (step 10) and design, start from their wiki pages and theme code, then swap in Bloomington's own sourced facts. Never copy town facts. Read only.

## Top goal (owner, Q5, 2026-12-11)
**Rank high on page 1 for organic searches.** Do careful recon of the leading, top-ranked sites and model what they do and say about their services: services covered, page structure, topics and questions answered, depth. Our pages match or beat that coverage in our own words. The claims rules below still filter what we say.

## Model
- Lead generation ("rank and rent"). No roofer is attached yet. Leads will be passed to, or the site rented to, a local roofer later.
- **Disclosure (owner, Q1):** the homepage footer will carry language explaining that the site exists to match customers with service providers. **The owner supplies the wording; Claude does not draft it.**
- **Disclosure wording (owner, 2026-12-19), printed verbatim:** "This site is a free referral service connecting homeowners with qualified local contractors. All contractors are independent, fully-licensed service providers." Set in `functions.php` (`BR_DISCLOSURE`); printed in the footer of the homepage only, as the owner's Q1 instruction said ("the homepage footer"). It is the owner's statement, not Claude's: it promises every contractor is licensed, which Illinois requires of roofers anyway (IDFPR, see [towns.md](towns.md) and the Permits page), so the owner must only pass leads to, or rent to, a roofer holding an Illinois roofing license.
- **Voice decided (owner, 2026-12-19):** all site copy stays in the voice of the contractor, "we", throughout, despite the disclosure. Earlier conflict (sister sites present as "a distinct local roofing service brand") resolved this way. Consequence: the schema keeps type `RoofingContractor`, which matches the voice (see [aeo-rules.md](aeo-rules.md)).

## The one action
Every page drives to **schedule a free estimate**, by:
- a phone call, or
- a brief form on the site.

No pricing anywhere on the site.

## Claims rules
The test for every sentence: could any reputable Bloomington roofer who later rents this site live up to it?

Never state or imply:
- license, registration or insurance numbers
- years in business, founding date, crew size, named staff, an owner's biography
- awards, certifications, manufacturer partnerships
- reviews, ratings, testimonials, job counts
- prices, price ranges, discounts, financing terms
- specific guarantees or warranty lengths
- any promise about what an insurance company will pay, or that a roof will qualify for a discount or claim

Safe ground: what residential roofing work involves, what a homeowner should expect, local housing, weather, hail and storm knowledge with sources, and the promise of a free estimate.

## Messaging pillars
Carried from the sister sites, with hail and storms moved up for Bloomington (owner, Q2):
1. **Local expertise.** Bloomington-Normal's houses and roofs, central Illinois weather, local permitting and the offices involved. See [towns.md](towns.md).
2. **Hail and storm damage.** Hail and wind damage, inspections after a storm, and help through the insurance claim. Top billing alongside replacement. See [niche.md](niche.md).
3. **Speed.**
4. **Dependability.**
5. **Trust.**
6. **Easy to reach.** Phone and estimate button at the top and repeated down every page (proved out in Metairie's recon).
7. **Plain, sourced answers.** Headings are homeowners' questions, answered with official sources.
Recon (step 8, [recon-report.md](recon-report.md)) confirmed the order: hail and storm is the shared language, and pillar 7 (plain, sourced answers) is the clearest gap: no competitor page cites an official source. Pillar 6 also holds: four of nine competitors make the phone hard to tap.

## Voice
- Authoritative. Sounds like a native of the area who knows the people, knows the houses and roofs, and loves the area for its beauty and residential architecture.
- No typical AI wording or tropes. In particular, no "it's not this, it's that" constructions.
- Guard rail: the voice may sound local, but it never invents a person or a personal history.
- **First person "we", as the contractor, on every page** (owner, 2026-12-19), even with the referral-service disclosure on the homepage.

## Approval
Deploy first; the owner reviews on the live site.

## Territory
**Bloomington, IL plus 5 to 6 surrounding towns, Normal included**, each kept only if search demand proves present (owner, Q3). Recon picks them. See [towns.md](towns.md).

## Google Business Profile
**No Google Business Profile** for this or any of the owner's rank-and-rent sites (owner decision 2026-12-04, carried over on Q1). Google's policy lists lead-generation businesses as ineligible (https://support.google.com/business/answer/13762416, cited by Metairie). Do not suggest GBP setup at the phone layer step; outside listings, if any, are non-Google directories.

## Open decisions
- **Phone number: 309-250-3740** (owner, 2026-12-19). Set once in `functions.php` (`BR_PHONE`); the theme swaps the `[TRACKING NUMBER]` placeholder on every page, makes every call button tap-to-call (`tel:+13092503740`) and writes `+1-309-250-3740` into the schema. Page markup keeps the placeholder, so no re-paste is needed. OPEN: is it a call-tracking line, and are calls recorded? If either, the Privacy Policy must say so before launch (it currently promises to update first). Illinois generally requires every party's consent to record a private call (720 ILCS 5/14-2); owner to confirm with the provider or a lawyer, not legal advice.
- **Calls are recorded** (owner, 2026-12-19). Illinois law: recording a private conversation "in a surreptitious manner" without the consent of all parties is eavesdropping (720 ILCS 5/14-2(a)(2)); "surreptitious" means "obtained or made by stealth or deception, or executed through secrecy or concealment" (720 ILCS 5/14-1(g)). Source: Illinois General Assembly, https://www.ilga.gov/Documents/legislation/ilcs/documents/072000050K14-2.htm and ...K14-1.htm, read 2026-12-19. Not legal advice; the owner may want a lawyer's view.
  - Notice on the site: footer line on every page, "Calls to this number are recorded." with a link to the Privacy Policy (theme, `footer.php`). Privacy Policy wording in `pages/15-privacy-policy.html` (owner pastes).
  - Notice on the call: the Privacy Policy says a short message at the start of each call announces the recording. **The owner must keep that announcement switched on at the call tracking provider**; the site's wording depends on it.
- **Address: 1713 Tullamore Ave, Suite A, Bloomington, IL 61704** (owner, 2026-12-19). Written exactly that way everywhere ("Ave", "Suite A"). Set in `functions.php` (`BR_STREET`, `BR_CITY`, `BR_REGION`, `BR_ZIP`); shown in the footer, the Contact page and the schema on all 15 pages (build script requires it). Mirrors Harrisburg. Not checked by Claude: what is at the address, or whether it lies inside City of Bloomington limits (a Bloomington mailing address is not proof), so no page says the business is "in the City" or invites walk-ins. **"Based in Bloomington, IL" approved by the owner 2026-12-19**, after being told it presents this address as the business's base and that city limits are unverified; see [aeo-rules.md](aeo-rules.md). No Google Business Profile still (see above).
- **Opening hours (owner, 2026-12-19): same as Harrisburg and Metairie, 9 a.m. to 5 p.m., every day (Sunday through Saturday).** Set once in `functions.php` (`BR_OPENS`, `BR_CLOSES`, `BR_HOURS_TEXT` = "Open every day, 9 a.m. to 5 p.m."); shown in the footer of every page, in the Contact page's address block (as Harrisburg) and in the schema on every page (build script requires it). A renting roofer must be able to keep these hours. Pages still promise "we reply within one business day".
- **WordPress tagline:** "Residential roofing contractor serving Bloomington, IL" (owner changed it 2026-12-19 from "Roofing Services in Bloomington IL").
- **Disclosure wording:** owner to supply.
- **Logo and favicon:** supplied by the owner 2026-12-19 in `raw/` (`Bloomington Roofing Illinois Logo.png`, navy and red with the Illinois outline and star; `Navy House Logo with Illinois Star.png`, a square "BR" icon). In use on the site; see [theme.md](theme.md).
- **Brand colors:** matched to the logo (owner, 2026-12-19): navy #08213e, red #a0191b, gold #c29c52. See [theme.md](theme.md).
- **Business email: `contact@roofing-bloomingtonil.com`** (owner, 2026-12-20; replaced info@, chosen 2026-12-19), for directory listings. Runs through Mailgun like the sister sites: a route forwards it to the owner and the VA; steps in [email.md](email.md). Not shown on the website; see [citations.md](citations.md).

## Interview record, step 7 (owner, 2026-12-11)
1. Carry over sister rules? Yes, all; plus the matching-service disclosure.
2. Top billing besides replacement? Hail and storm damage.
3. Surrounding towns? Normal plus recon picks, 5 to 6 in all, if demand is present.
4. Phone, address, hours? Later. (Phone and address supplied 2026-12-19; hours still not.)
5. Local knowledge? Nothing new; careful recon of page-1 sites; page-1 ranking is the priority.
6. Extra rules? None. Ahrefs stays allowed for read-only research.
