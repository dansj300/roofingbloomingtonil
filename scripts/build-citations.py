#!/usr/bin/env python3
"""Build citations/bloomington-roofing-citations.xlsx (no third-party libraries).

The NAP and canonical values mirror functions.php and the schema; the directory
research is filed in wiki/citations.md (checked 2026-12-19). Run: python3 -I scripts/build-citations.py
"""
import os, zipfile
from xml.sax.saxutils import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'citations', 'bloomington-roofing-citations.xlsx')
SITE = 'https://roofing-bloomingtonil.com/'
CHECKED = 'Checked 2026-12-19'
NOTCONF = 'Not confirmed (site blocks automated checks)'

START = [
    ['Bloomington Roofing: citation directory for the VA', ''],
    ['', ''],
    ['What this is', '46 free business directories to list Bloomington Roofing on. None should need a postcard or other proof sent to the address. Work top to bottom. "Checked 2026-12-19" rows were confirmed free by reading the sign-up page; "Partly checked" and "Not confirmed" rows are online, but confirm they are free when you open them (several block automated checks).'],
    ['Rule 1: copy, never retype', 'Copy every value from the "NAP and canonical" tab. Name, address, phone and website must be character-for-character identical on every site (same "Ave", same "Suite A", same phone format).'],
    ['Rule 2: never pay', 'Free listings only. Decline every upgrade, trial that needs a card, ad package or lead credit. If a site insists on a card or payment to publish, stop and mark the row "Skipped - paid".'],
    ['Rule 3: no mailed verification', 'If a site\'s only verification option is a postcard or letter to the address, or it asks for documents proving the address (utility bill, lease, license), stop and mark "Skipped - address verification". Phone, text and email verification are fine.'],
    ['Rule 4: phone verification', 'Verification calls and texts go to 309-250-3740, a call tracking line that plays a recording notice first. Arrange with the owner before you trigger a call or text code so someone can pass you the code.'],
    ['Rule 5: say only what the site says', 'Use the descriptions and services exactly as written. Leave blank: year founded, license or insurance numbers, awards, reviews, prices, payment methods, number of employees, owner or staff names. Do not add keywords to the business name.'],
    ['Rule 6: logins', 'Use the business email for every account. Record the login email on each row. Passwords go in the owner\'s password manager, never in this sheet.'],
    ['Rule 7: no Google', 'Do not create a Google Business Profile, and do not import from one (owner decision). Apple Maps and Foursquare are left out on purpose (see the "Left out" tab).'],
    ['Tracking', 'For every row fill in Status (Live / Pending / Skipped - reason), Date submitted, Login email and the live listing URL once it appears. Social profile URLs go back to the owner: they get added to the website.'],
    ['Before you start', 'The owner confirms contact@roofing-bloomingtonil.com is receiving mail (send it a test). Confirmation links from every directory go there.'],
]

NAP = [
    ['Field', 'Value (copy exactly)', 'Notes'],
    ['Business name', 'Bloomington Roofing', 'Exactly this. No extra words, no keywords, no "LLC".'],
    ['Street address (line 1)', '1713 Tullamore Ave', 'Abbreviate "Ave" exactly like this.'],
    ['Address line 2 / suite', 'Suite A', 'If there is only one address line, use "1713 Tullamore Ave, Suite A".'],
    ['City', 'Bloomington', ''],
    ['State', 'IL', 'Illinois, where a full name is required.'],
    ['ZIP', '61704', ''],
    ['Country', 'United States', ''],
    ['Full address, one line', '1713 Tullamore Ave, Suite A, Bloomington, IL 61704', ''],
    ['Show address publicly?', 'Yes', 'The website, footer and schema show the full address, so listings should match. Use "hide address" only if a site requires it for service-area businesses.'],
    ['Phone', '309-250-3740', 'Main and only number. Where a site formats it, (309) 250-3740 is the same number.'],
    ['Phone, international', '+1-309-250-3740', 'As in the website schema.'],
    ['Website', SITE, 'Always the home page, with https and the hyphen. Never roofingbloomingtonil.com (someone else owns it).'],
    ['Contact / estimate page', SITE + 'contact/', 'Where a site asks for a booking or quote link.'],
    ['Business email', 'contact@roofing-bloomingtonil.com', 'Decided by the owner 2026-12-20 (replaces info@). Use it for every account. It forwards through Mailgun to the owner and the VA; the owner confirms it works before the VA starts.'],
    ['Hours', 'Monday to Sunday, 9:00 AM to 5:00 PM', 'Open every day, same hours. Same as the website and schema.'],
    ['Primary category', 'Roofing Contractor', 'Pick the closest match: Roofing Contractor, Roofer, Roofing Service.'],
    ['Extra categories (if allowed)', 'Roof Repair; Roof Replacement; Storm Damage Repair', 'Only roofing. No siding, gutters or windows.'],
    ['Services', 'Roof replacement; Roof repair; Leak repair; Hail damage repair; Wind and storm damage repair; Hail and wind damage documented for insurance claims; Free roof estimates', 'Residential (homes) only.'],
    ['Service area', 'Bloomington, IL; Normal, IL; Hudson, IL; Clinton, IL; Pontiac, IL', 'Counties, where asked: McLean, DeWitt and Livingston counties, Illinois.'],
    ['Tagline / slogan', 'Residential roofing contractor serving Bloomington, IL', 'Same as the website tagline.'],
    ['Short description (156 characters)', 'Residential roofing contractor based in Bloomington, IL: roof replacement, roof repair and hail damage repair. Free estimates; we reply in one business day.', 'For fields with a 160-character limit.'],
    ['Long description (about 450 characters)', 'Bloomington Roofing is a residential roofing contractor based in Bloomington, IL, serving homes there and in nearby towns, including Normal, Hudson, Clinton and Pontiac. We replace and repair roofs, repair hail and wind damage, and document the damage for your insurance claim. Every job starts with a free roof estimate: call 309-250-3740 or send the short form at roofing-bloomingtonil.com, and we reply within one business day. We work on homes only.', 'Do not add claims (years, licenses, awards, reviews, prices, guarantees).'],
    ['Logo (wide)', SITE + 'wp-content/themes/blocksy-child/assets/img/bloomington-roofing-logo.jpg', '440 x 150 pixels.'],
    ['Logo (square icon)', SITE + 'wp-content/themes/blocksy-child/assets/img/favicon-192.png', '192 x 192 pixels. If a site needs a larger square image, ask the owner for the original square logo file.'],
    ['Year founded', '(leave blank)', 'Not stated anywhere on the site.'],
    ['License / insurance numbers', '(leave blank)', ''],
    ['Payment methods, prices', '(leave blank)', ''],
    ['Owner / contact person', '(owner decides)', 'Do not invent a name.'],
    ['Languages', 'English', ''],
    ['Social profiles', '(fill in as created)', 'Facebook, LinkedIn, Instagram, Pinterest, X, YouTube URLs go back to the owner.'],
]

H = ['#', 'Directory', 'Type', 'Sign-up / claim URL', 'Cost', 'Verification (what the site or sources say)', 'Checked by Claude', 'VA notes', 'Status', 'Date submitted', 'Login email', 'Live listing URL', 'VA comments']
D = [
    ('Bing Places for Business', 'Search engine / maps', 'https://www.bing.com/forbusiness/', 'Free ("listing it on Bing for FREE")', 'PIN by phone, text, email or postcard; the options offered vary by business (Microsoft Q&A and third-party guides)', CHECKED, 'Pick phone, text or email. If postcard is the only option, mark "Skipped - address verification". Do not import from Google.'),
    ('Yelp for Business', 'Review site / directory', 'https://biz.yelp.com/claim', 'Free ("Claiming your page is free")', 'Email, text or call to the business number (Yelp claim guide)', CHECKED, 'If not found, use "Add to Yelp for free". Decline ads. Log in at least every 90 days or the claim can lapse.'),
    ('BBB (Better Business Bureau)', 'Directory', 'https://www.bbb.org/get-listed', 'Free profile; accreditation is paid', 'Not stated on the page', CHECKED, 'Request a free Business Profile only. Do not apply for accreditation.'),
    ('Nextdoor Business Page', 'Neighborhood network', 'https://nextdoor.com/create-business', 'Free ("Claim your free Business Page")', 'Must be the owner or an authorized representative; some businesses are asked for business documents', CHECKED, 'If it asks for documents proving the address, mark "Skipped - address verification".'),
    ('Facebook Page', 'Social profile', 'https://www.facebook.com/pages/create', 'Free', 'None to create a Page', 'Well-known free', 'Create under the owner-controlled account. Category: Roofing Contractor. Add address, phone, website, hours.'),
    ('LinkedIn Company Page', 'Social profile', 'https://www.linkedin.com/company/setup/new/', 'Free', 'Needs a personal LinkedIn account to create', 'Well-known free', 'Owner decides whose LinkedIn account creates it.'),
    ('Instagram (business account)', 'Social profile', 'https://www.instagram.com/', 'Free', 'None', 'Well-known free', 'Switch to a business or professional account; add phone, address and website.'),
    ('Pinterest Business', 'Social profile', 'https://www.pinterest.com/business/create/', 'Free', 'None to create; claiming the website needs a code added to the site', 'Well-known free', 'If it offers to claim the website, send the meta tag to the owner (Claude adds it through the theme).'),
    ('X (Twitter)', 'Social profile', 'https://x.com/', 'Free', 'Email or phone for the account', 'Well-known free', 'Name: Bloomington Roofing. Bio: short description. Website: home page.'),
    ('YouTube channel', 'Social profile', 'https://www.youtube.com/', 'Free', 'Needs a Google account', 'Well-known free', 'Owner decides whether to use a Google account for this (owner avoids a Google Business Profile). Skip if unsure.'),
    ('Manta', 'Directory', 'https://www.manta.com/business-listings/free-business-listing', 'Free ("Manage your page for free")', 'Not stated', CHECKED, 'Decline the paid "Verified" and upgrade packages.'),
    ('Cylex USA', 'Directory', 'https://www.cylex.us.com/register-company', 'Free ("Set up a free business profile")', 'Starts with an email address', CHECKED, ''),
    ('EZlocal', 'Directory', 'https://ezlocal.com/free-business-listing/', 'Free ("100% free")', 'Email, text or phone call (EZlocal FAQ)', CHECKED, 'Decline the 14-day trial and the paid "bypass verification" option.'),
    ('Brownbook', 'Directory', 'https://www.brownbook.net/add-business', 'Free ("1 FREE Listing")', 'Not stated', CHECKED, 'Add, then claim the listing.'),
    ('MerchantCircle', 'Directory', 'https://www.merchantcircle.com/signup', 'Free ("Set up your free listing")', 'Not stated', CHECKED, ''),
    ('ChamberofCommerce.com', 'Directory', 'https://www.chamberofcommerce.com/members/add-business', 'Free basic listing; Premium is paid', 'Not stated', CHECKED, 'Category: Contractors > Roofs. Decline Premium.'),
    ('Find-Us-Here', 'Directory', 'https://www.find-us-here.com/listing.php', 'Free ("It\'s totally free")', 'None described; listing appears immediately', CHECKED, 'Decline Premium.'),
    ('Zipleaf', 'Directory', 'https://www.zipleaf.us/Add-Your-Business', 'Free ("no credit card required")', 'Login by emailed link or code; listings reviewed before publishing', CHECKED, ''),
    ('Bizhwy', 'Directory', 'https://www.bizhwy.com/addlisting.php', 'Free ("List Your Business For Free")', 'None described', CHECKED, 'Decline paid press releases and banners.'),
    ('US-Business.info', 'Directory', 'https://us-business.info/join/', 'Free ("Listing a company is free")', 'Email confirmation plus moderator review', CHECKED, 'Leave the "no public street address" box unticked (we show the address).'),
    ('CityLocalPro', 'Directory', 'https://citylocalpro.com/add-your-business', 'Free ("100% free")', 'Account by email; no verification described', CHECKED, 'Category: Home Improvement & Contractors > Roofers.'),
    ('Place123', 'Directory', 'https://www.place123.net/add', 'Free basic listing (website link disabled on free tier)', 'Owner email and passcode', CHECKED, 'Decline "Verified Listing" upgrade. Max 3 listings a day.'),
    ('Alignable', 'Business network', 'https://www.alignable.com/', 'Free ("Joining is free")', 'Not stated', CHECKED, 'Decline Alignable 360.'),
    ('Trustpilot', 'Review site', 'https://business.trustpilot.com/', 'Free plan ("Create free account")', 'Not stated', 'Partly checked', 'Free plan only. Do not invite or post reviews.'),
    ('ProvenExpert', 'Review profile', 'https://www.provenexpert.com/en-us/register/', 'Free account', 'Not stated', 'Partly checked', 'Free plan only. Do not add reviews or ratings.'),
    ('Thumbtack', 'Home services marketplace', 'https://www.thumbtack.com/pro', 'Profile free; leads are paid ("Pay as you go")', 'Not stated', 'Partly checked', 'Build the profile only. If it requires a card or a lead budget to publish, mark "Skipped - paid".'),
    ('2FindLocal', 'Directory', 'https://www.2findlocal.com/Modules/Biz/bizPhoneLookup.php', 'Add or claim offered; cost not stated', 'Starts with a phone-number lookup', 'Partly checked', ''),
    ('Hotfrog', 'Directory', 'https://www.hotfrog.com/admin/add', 'Not stated on the add page', 'Not stated', 'Partly checked', 'Account needed. Skip if paid.'),
    ('Houzz (pro profile)', 'Home services marketplace', 'https://www.houzz.com/pro', 'Not confirmed (Houzz Pro software is paid)', 'Not stated', 'Partly checked', 'Free profile only. Skip if it needs a subscription or card.'),
    ('Porch Pro', 'Home services marketplace', 'https://pro.porch.com/', 'Not confirmed', 'Not stated', NOTCONF, 'Free profile only.'),
    ('Bark', 'Home services marketplace', 'https://www.bark.com/en/us/', 'Not confirmed (leads bought with credits)', 'Not stated', NOTCONF, 'Profile only; buy no credits.'),
    ('Roofing-Directory', 'Roofing directory', 'https://www.roofing-directory.com/register', 'Basic listings exist; cost not confirmed', 'Not stated', 'Partly checked', 'Roofing-only directory. Basic (free) listing only.'),
    ('Yellow Pages (YP.com)', 'Directory', 'https://www.yellowpages.com/', 'Not confirmed', 'Not stated', NOTCONF, 'Look for the free basic listing; decline Thryv packages.'),
    ('Superpages', 'Directory', 'https://www.superpages.com/', 'Not confirmed', 'Not stated', NOTCONF, 'Same owner as YP; the YP listing may cover it.'),
    ('CitySquares', 'Directory', 'https://www.citysquares.com/', 'Not confirmed', 'Not stated', NOTCONF, ''),
    ('ShowMeLocal', 'Directory', 'https://www.showmelocal.com/', 'Not confirmed', 'Not stated', NOTCONF, ''),
    ('Tuugo', 'Directory', 'https://www.tuugo.us/', 'Not confirmed', 'Not stated', NOTCONF, ''),
    ('Storeboard', 'Directory', 'https://www.storeboard.com/', 'Not confirmed', 'Not stated', NOTCONF, ''),
    ('Cybo', 'Directory', 'https://www.cybo.com/', 'Not confirmed', 'Not stated', NOTCONF, ''),
    ('Hub.biz', 'Directory', 'https://www.hub.biz/', 'Not confirmed', 'Not stated', NOTCONF, ''),
    ('GoLocal247', 'Directory', 'https://www.golocal247.com/', 'Not confirmed', 'Not stated', NOTCONF, ''),
    ('Lacartes', 'Directory', 'https://www.lacartes.com/', 'Not confirmed', 'Not stated', NOTCONF, ''),
    ('Yalwa', 'Directory', 'https://www.yalwa.com/', 'Not confirmed', 'Not stated', NOTCONF, ''),
    ('iGlobal', 'Directory', 'https://www.iglobal.co/', 'Not confirmed', 'Not stated', NOTCONF, ''),
    ('Data Axle (local listings)', 'Data aggregator', 'https://local-listings.data-axle.com/search', 'Not confirmed', 'Not stated', NOTCONF, 'Feeds other directories, so worth doing. Skip if paid or postcard-only.'),
    ('Home8', 'Home services directory', 'https://www.home8.org/', 'Not confirmed', 'Not stated', NOTCONF, ''),
]

LEFT = [
    ['Left out', 'Why'],
    ['Google Business Profile', 'Owner decision: no Google Business Profile. Google lists lead-generation businesses as ineligible (support.google.com/business/answer/13762416).'],
    ['Apple Business (Apple Maps)', 'New locations are verified by document review, such as a business license or utility bill showing the name and address (Apple support and third-party guides).'],
    ['Foursquare', 'The free route is a mailed postcard; otherwise a fee (third-party guides; the official page gives no free alternative).'],
    ['Angi / HomeAdvisor', 'Paid listings and leads.'],
    ['BuildZoom', 'Profiles are tied to contractor license records; none for this business.'],
    ['eLocal, HomeYou', 'Pay-per-call / pay-per-lead only.'],
    ["Judy's Book", 'Paid plans only (free trial needs a setup fee).'],
    ['n49', 'Canada-focused.'],
    ['Opendi', 'No US directory any more.'],
    ['Roofer911', 'A roofing company\'s own site, not a directory.'],
    ['RoofersCoffeeShop', 'No free contractor listing found; membership is paid.'],
    ['CallUpContact, Yelu', 'Domains parked or for sale.'],
    ['AmericanTowns', 'Site winding down.'],
    ['MapQuest', 'No free way to add a business found (fed by partners).'],
    ['Directory-Free, Crunchbase', 'Not local business directories (no NAP).'],
    ['Insider Pages', 'No add-business page found.'],
    ['Fixr', 'No free pro profile found.'],
]

def col(n):
    s = ''
    while n: n, r = divmod(n - 1, 26); s = chr(65 + r) + s
    return s

def sheet_xml(rows, widths, header_style=True, link_cols=(), freeze=True):
    out = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
           '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">']
    if freeze:
        out.append('<sheetViews><sheetView workbookViewId="0"><pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/></sheetView></sheetViews>')
    out.append('<cols>' + ''.join(f'<col min="{i}" max="{i}" width="{w}" customWidth="1"/>' for i, w in enumerate(widths, 1)) + '</cols><sheetData>')
    for r, row in enumerate(rows, 1):
        out.append(f'<row r="{r}">')
        for c, v in enumerate(row, 1):
            ref = f'{col(c)}{r}'; st = 1 if (r == 1 and header_style) else 2
            if isinstance(v, int):
                out.append(f'<c r="{ref}" s="{st}"><v>{v}</v></c>')
            elif r > 1 and (c in link_cols) and str(v).startswith('http'):
                f = 'HYPERLINK("%s","%s")' % (v.replace('"', '""'), v.replace('"', '""'))
                out.append(f'<c r="{ref}" s="3" t="str"><f>{escape(f)}</f><v>{escape(v)}</v></c>')
            else:
                out.append(f'<c r="{ref}" s="{st}" t="inlineStr"><is><t xml:space="preserve">{escape(str(v))}</t></is></c>')
        out.append('</row>')
    out.append('</sheetData>')
    if freeze:
        out.append(f'<autoFilter ref="A1:{col(len(rows[0]))}{len(rows)}"/>' if len(rows[0]) > 3 else '')
    out.append('</worksheet>')
    return ''.join(out)

STYLES = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
 '<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">'
 '<fonts count="3"><font><sz val="11"/><name val="Calibri"/></font><font><b/><sz val="11"/><color rgb="FFFFFFFF"/><name val="Calibri"/></font>'
 '<font><u/><sz val="11"/><color rgb="FF0563C1"/><name val="Calibri"/></font></fonts>'
 '<fills count="3"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill>'
 '<fill><patternFill patternType="solid"><fgColor rgb="FF08213E"/><bgColor indexed="64"/></patternFill></fill></fills>'
 '<borders count="1"><border><left/><right/><top/><bottom/><diagonal/></border></borders>'
 '<cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>'
 '<cellXfs count="4"><xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/>'
 '<xf numFmtId="0" fontId="1" fillId="2" borderId="0" xfId="0" applyFont="1" applyFill="1" applyAlignment="1"><alignment vertical="top" wrapText="1"/></xf>'
 '<xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0" applyAlignment="1"><alignment vertical="top" wrapText="1"/></xf>'
 '<xf numFmtId="0" fontId="2" fillId="0" borderId="0" xfId="0" applyFont="1" applyAlignment="1"><alignment vertical="top" wrapText="1"/></xf></cellXfs>'
 '<cellStyles count="1"><cellStyle name="Normal" xfId="0" builtinId="0"/></cellStyles></styleSheet>')

def build():
    dirs = [H] + [[i] + list(r[:3]) + list(r[3:7]) + ['', '', '', '', ''] for i, r in enumerate(D, 1)]
    sheets = [
        ('Start here', sheet_xml(START, [30, 120], link_cols=())),
        ('NAP and canonical', sheet_xml(NAP, [30, 70, 60], link_cols=(2,))),
        ('Directories', sheet_xml(dirs, [5, 26, 18, 45, 30, 40, 20, 50, 16, 14, 26, 40, 30], link_cols=(4,))),
        ('Left out', sheet_xml(LEFT, [30, 110], link_cols=())),
    ]
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>' + ''.join(f'<Override PartName="/xl/worksheets/sheet{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>' for i in range(1, len(sheets) + 1)) + '</Types>')
        z.writestr('_rels/.rels', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>')
        z.writestr('xl/workbook.xml', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets>' + ''.join(f'<sheet name="{escape(n)}" sheetId="{i}" r:id="rId{i}"/>' for i, (n, _) in enumerate(sheets, 1)) + '</sheets>' + f'<definedNames><definedName name="_xlnm._FilterDatabase" localSheetId="2" hidden="1">\'Directories\'!$A$1:$M${len(dirs)}</definedName></definedNames></workbook>')
        z.writestr('xl/_rels/workbook.xml.rels', '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">' + ''.join(f'<Relationship Id="rId{i}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet{i}.xml"/>' for i in range(1, len(sheets) + 1)) + f'<Relationship Id="rId{len(sheets)+1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>')
        z.writestr('xl/styles.xml', STYLES)
        for i, (_, x) in enumerate(sheets, 1):
            z.writestr(f'xl/worksheets/sheet{i}.xml', x)
    return len(D)

if __name__ == '__main__':
    n = build()
    print(f'wrote {os.path.relpath(OUT, ROOT)}: {n} directories')
