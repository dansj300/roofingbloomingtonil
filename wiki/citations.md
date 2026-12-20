# Citations (directory listings)

Related: [business.md](business.md), [aeo-rules.md](aeo-rules.md), [launch.md](launch.md).

## Request (owner, 2026-12-19)
A spreadsheet of 40 to 50 **no-cost** directory citations for the owner's VA to complete, with **no local address verification** (no postcard, no proof-of-address documents), carrying the NAP and all canonical business details.

## Deliverable
- `citations/bloomington-roofing-citations.xlsx`, built by `scripts/build-citations.py` (standard library only; no spreadsheet package on this Mac). Tabs: Start here (VA rules), NAP and canonical, Directories (46 rows with tracking columns), Left out.
- NAP and canonical values copy `functions.php` and the schema exactly: Bloomington Roofing · 1713 Tullamore Ave, Suite A, Bloomington, IL 61704 · 309-250-3740 (+1-309-250-3740) · https://roofing-bloomingtonil.com/ · open every day 9 a.m. to 5 p.m. · service area Bloomington, Normal, Hudson, Clinton, Pontiac.
- Descriptions use site wording only. Insurance wording is "document the damage for your insurance claim", matching the Hail Damage page (Illinois bars a roofer from representing the homeowner in the claim; see that page's sources). Blank by rule: year founded, license numbers, awards, reviews, prices, payment methods, staff names.

## Research, 2026-12-19
- Candidates from BrightLocal's contractor and USA citation lists, HubSpot's free-directory list and general knowledge; ~80 sites checked for being online (curl), then sign-up pages read (web fetch, and the in-app browser for sites that block scripts). Sites behind an interactive security check were not pushed past.
- Confidence column: **Checked 2026-12-19** (17: free confirmed on the sign-up page), **Well-known free** (6 social profiles), **Partly checked** (7), **Not confirmed** (16: online, but blocked automated checks). VA confirms cost on opening; the sheet tells the VA to skip anything paid or postcard-only.
- Verification facts used:
  - Yelp: claim is free; email, text or call to the listed number (Yelp's claim guide).
  - EZlocal: free; email, text or phone call (EZlocal FAQ).
  - Bing Places: free ("listing it on Bing for FREE", bing.com/forbusiness); PIN by phone, text, email or postcard, options vary by business, sometimes postcard only (Microsoft Q&A threads and third-party guides, not official docs). Kept, with "skip if postcard only".
  - US-Business.info: free, email confirmation, service-area option. Zipleaf: free, emailed login link. Find-Us-Here, Bizhwy, CityLocalPro: free, no verification described.
- Left out, with reasons in the sheet: Google Business Profile (owner decision; lead generation ineligible), Apple Business (new locations verified by documents such as a business license or utility bill: Apple support and third-party guides), Foursquare (free route is a postcard, otherwise a fee: third-party guides, conflicting), Angi/HomeAdvisor (paid), BuildZoom (tied to contractor license records), eLocal and HomeYou (pay per lead/call), Judy's Book (paid), n49 (Canada), Opendi (no US site), Roofer911 (a roofer's site), RoofersCoffeeShop (no free listing found), CallUpContact and Yelu (parked domains), AmericanTowns (winding down), MapQuest (no free route found), Directory-Free and Crunchbase (not local), Insider Pages (no add page), Fixr (no free profile found).

## Open
- **Business email: `contact@roofing-bloomingtonil.com`** (owner, 2026-12-20; replaced info@, chosen 2026-12-19). Forwarded through Mailgun to the owner and the VA; see [email.md](email.md). Owner sends a test before the VA starts.
- Verification calls and texts reach the call tracking line (recording notice plays first); the VA must coordinate with the owner for codes.
- Directory policies on lead-generation businesses and shared or virtual addresses vary; a listing can be removed if a directory decides the business doesn't qualify. Not checked per directory.
- When social profiles exist, add their URLs to the schema as `sameAs` (theme change, Claude).
