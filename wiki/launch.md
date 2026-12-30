# Launch: pre-launch inspection and ship list

Related: [hosting.md](hosting.md), [deploy.md](deploy.md), [aeo-rules.md](aeo-rules.md), [structure.md](structure.md), [theme.md](theme.md). Mirrors Harrisburg's and Metairie's launch.md (2026-12-01, 2026-12-04).

## Pre-launch inspection, 2026-12-19 (run against the Kinsta temporary address)
| # | Check | Result |
|---|---|---|
| 1 | Internal links | **Pass.** 15 internal targets across all pages (menu, footer, body), all 200; an unknown address returns 404. 21 outside links: 19 answer 200; the two City of Bloomington pages refuse automated checks (403) and were opened in a browser: both load and still say what the site cites (Roof/Window/Siding Permit Application; contractor registration required). |
| 2 | Titles and H1 | **Pass.** 15 unique titles, 36 to 53 characters; exactly one H1 per page. |
| 3 | Phone | **Pass.** 309-250-3740 on all 15 pages; 75 tap-to-call links, all `tel:+13092503740`. The only other numbers are government offices quoted in the copy (Hudson, Clinton, Pontiac, IDFPR). |
| 4 | Placeholders | **Pass.** No "[", TODO, lorem, example or "placeholder" in any page's text or attributes; no `[TRACKING NUMBER]` or shortcode left in the served HTML. (The form's `placeholder=` hint attributes are meant to be there.) |
| 5 | Images | **Pass.** 13 images (logo plus 12 photos), all with alt text, all 200, none broken in a browser. |
| 6 | Sitemap, robots, noindex | **Pass.** `/sitemap.xml` 301s to `/wp-sitemap.xml`, which lists exactly the 15 pages. `robots.txt` blocks only /wp-admin/ and names the sitemap. No noindex meta tag on any page (WordPress's "discourage search engines" is off). The temporary address sends `x-robots-tag: noindex`, as Kinsta does on temporary addresses: **re-check on the real domain.** |
| 7 | SSL | **Pass.** Every http address (home, inner pages, sitemap) and www 301s in one step to https. No http:// resources in the pages or stylesheets. |
| 8 | Mobile | **Pass.** At 375 px on all 15 pages: nothing wider than the screen, no broken images, menu opens with all 12 links (sub-items stacked under Services and Service Areas), tap-to-call uses the one number, form fits (335 px), logo 50 px tall, header call button hidden in favor of the top bar. The three wide tables (Permits, Service Areas) scroll sideways inside their own box. Tested through a local relay (`.claude/launch.json`, kept out of git) so the site address never appeared in tool output. |
| 9 | Speed | **Pass.** First byte 0.09 to 0.16 s cached, 0.12 to 0.2 s uncached; Brotli; about 15 to 16 kB of HTML per page; CSS about 19 kB, one 10 kB script; photos 86 to 98 kB, only the first loads up front, the rest lazy; font preconnect present. Easy win applied: unused head links removed (RSD/xmlrpc, oEmbed discovery, REST link). Not done: dropping Blocksy's own stylesheet (16 kB) risks the layout; left alone, as on the sisters. |
| 10 | Schema | **Pass.** 15 of 15 valid `RoofingContractor` with zero drift: name, phone, address, hours, "based in Bloomington, IL", page title, description and H1 all match the visible page; FAQ schema matches the page 14 of 14. |

### Fixed through the theme at the inspection
- Head trimmed: `rsd_link`, `wp_oembed_add_discovery_links`, `rest_output_link_wp_head` and the REST `Link` header removed (`br_trim_head()`). The REST API itself still works (the form uses admin-ajax).
- Nothing needed the admin.

## The ship list (handed to the owner 2026-12-19)
### 1. DNS at Namecheap
Domain DNS is Namecheap BasicDNS (nameservers dns1/dns2.registrar-servers.com), checked 2026-12-19. Today: `@` A 192.64.119.181 (Namecheap parking), `www` CNAME parkingpage.namecheap.com, and Namecheap email forwarding (five eforward MX records and SPF TXT `v=spf1 include:spf.efwd.registrar-servers.com ~all`).
- MyKinsta first: Sites → site → Domains → Add domain → `roofing-bloomingtonil.com`, "Add www. subdomain" on → **Quick setup** (new domain, no traffic; Kinsta: may cause 1 to 3 minutes of downtime). MyKinsta shows the A record value; it is site-specific (Kinsta docs, updated August 5, 2026).
- Expected value: the temporary Kinsta address resolves to 162.159.134.42 and 162.159.135.42, and the live sisters point at those same two (Harrisburg .134, Metairie .135). **Use the value MyKinsta shows.**
- At Namecheap (Advanced DNS): delete the `@` parking record and the `www` CNAME (Kinsta: remove conflicting records for the same host, even of another type); add A `@` and A `www` to the Kinsta IP, TTL Automatic. Leave the email-forwarding MX and SPF records alone.
- Then: "OK, I've done it"; make primary; confirm Force HTTPS still on; clear cache; set `SITE_URL` to `https://roofing-bloomingtonil.com`. Kinsta says www ↔ root redirects are not automatic: check www after launch (both sisters 301 www to the root).
### 2. Sitemap
`https://roofing-bloomingtonil.com/wp-sitemap.xml`, submitted in Google Search Console and Bing Webmaster Tools after the domain is live. (Harrisburg's owner chose Omega Indexer over Search Console on 2026-12-02 to keep sites off one Google account; owner's call here too. IndexNow, as on Harrisburg, can be added after launch.)
### 3. Brave
`https://search.brave.com/submit-url` (opened 2026-12-19: "Insert the URL to be re-fetched", one "Enter a valid url" box, Submit). Submit `https://roofing-bloomingtonil.com/`.

## After the domain points at Kinsta
Claude re-runs the full inspection on the real domain: noindex header gone, http and www redirect in one step, no temporary-address references, canonical, sitemap and schema on the real domain, email-forwarding records intact. Owner: a test through the Contact form on the real domain (confirm the entry and the email), tap the number on a real phone.

## Go-live check, 2026-12-19 (owner said "live")
- DNS: done. Public DNS (1.1.1.1, 8.8.8.8) answers 162.159.134.42 for the root and www. Namecheap email forwarding (5 MX, SPF) intact. No `_acme-challenge` record, which Quick setup doesn't need.
- `SITE_URL` in `.env` now points at the real domain. Certificate valid (curl verify OK).
- **Not done: the domain is not primary yet.** WordPress still treats the temporary Kinsta address as its home: every http, www and root address 301s to the temporary address. Canonicals, `robots.txt` and the sitemap still name it. Fix (owner, MyKinsta): Domains, then ⋮, then Make primary domain, then clear cache. Re-check after.
- Slip: one check printed the temporary address before masking. From here on, inspection output masks `*.kinsta.cloud`.

## LIVE on the real domain, 2026-12-19
Owner made roofing-bloomingtonil.com primary in MyKinsta, kept Force HTTPS on and cleared the cache. Claude re-ran the full inspection on the real domain. **All ten checks pass.**
- Every http, www and www+https address 301s in one step to `https://roofing-bloomingtonil.com/...`; `/sitemap.xml` 301s to `/wp-sitemap.xml`; unknown addresses 404; the leftover "Hello world!" address 301s home.
- The noindex header is gone; no noindex meta tag. No page mentions the temporary Kinsta address (0 references across 15 pages). Canonicals, `robots.txt`, the sitemap (15 pages, all on the real domain) and the schema all use the real domain.
- 35 internal addresses (pages, CSS, JS, images) all 200. 15 unique titles of 36 to 53 characters, one H1 each. One phone number, 75 tap-to-call links to `+13092503740`. Zero placeholder hits. 13 images with alt text. No http:// resources.
- Mobile (375 px, real domain): nothing overflows, menu opens with 12 links, one tel link, no broken images.
- Speed: first byte 0.07 to 0.16 s, Brotli, Kinsta cache HIT, 15 to 19 kB of HTML.
- Schema: 15 of 15 valid, zero drift.
- DNS: 162.159.134.42 for root and www; Namecheap email forwarding records (5 MX, SPF) intact.

### Left for the owner after launch
- Submit `https://roofing-bloomingtonil.com/wp-sitemap.xml` in Bing Webmaster Tools, and in Google Search Console unless the owner uses Omega Indexer as on Harrisburg.
- Submit `https://roofing-bloomingtonil.com/` at https://search.brave.com/submit-url.
- Send a test through the Contact form on the real domain and confirm the entry and the email.
- Tap the number on a real phone.
- Call recording: owner confirmed 2026-12-19 that calls are recorded. Footer notice live; Privacy Policy updated and verified live 2026-12-19; caller announcement is the owner's setting at the provider. See business.md.

## Outbound links to other sites (Home page)
- Built through the theme, never by re-pasting the page, as on the sister sites (Harrisburg and Metairie `wiki/launch.md`). `br_outbound_links()` in `functions.php` is the list (`lead`, `before`, `text`, `url`); `br_outbound_lines()` prints one line per entry on the front page only, right after the towns list in "Which towns near Bloomington, IL do you serve?". Marker: `All roofing service areas near Bloomington, IL</a></li>`; if that list item is ever reworded, the lines disappear until the marker is updated.
- `pages/01-home.html` is unchanged, so live Home has one paragraph the file does not; page checks must allow for it.
- **2026-12-30, first link (owner):** https://bloomingtonilconcrete.com/ (returns 200, no redirect). Line: "Need concrete work too? For a driveway, patio or foundation in Bloomington, IL, see Bloomington Concrete." The sister sites' "Outside our area?" wording does not fit a business in the same town. Plain link, no rel attribute, same tab, like the sister sites.
- Name difference: the owner calls it "Bloomington Concrete"; the site calls itself "Bloomington IL Concrete" and says it is a referral site. The owner's name is used as the link text, and the line does not call it a contractor or recommend it.
- It did not link back to this site when checked 2026-12-30. Google's spam policy names excessive link exchanges: https://developers.google.com/search/docs/essentials/spam-policies
