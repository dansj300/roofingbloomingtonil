#!/usr/bin/env python3
"""Build and validate the JSON-LD schema file for every page.

Adapted from the Metairie build (itself from Harrisburg). Reads the name, phone, titles and meta
descriptions from the theme's functions.php and the headings and FAQ text
from pages/*.html, then writes one JSON file per page into the theme's
schema/ folder. The theme prints the matching file in the page head.

Run it before every deploy that changes a title, a description, the phone
number, an H1 or the FAQ page. Pages whose markup is not written yet are
skipped (the theme prints its plain fallback schema for them). It exits
with an error if any check fails.

The phone comes from functions.php. While it is still the [TRACKING NUMBER]
placeholder, no telephone is written. The address also comes from functions.php
(owner, 2026-12-19) and is required on every page, as are the opening hours
(owner, 2026-12-19). No ratings or prices: none exist (aeo-rules.md).
"""
import html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
THEME = os.path.join(ROOT, 'wp-content', 'themes', 'blocksy-child')
OUT = os.path.join(THEME, 'schema')
PLACEHOLDER = '[TRACKING NUMBER]'

php = open(os.path.join(THEME, 'functions.php')).read()
NAME = re.search(r"define\( 'BR_NAME', '([^']+)' \);", php).group(1)
PHONE = re.search(r"define\( 'BR_PHONE', '([^']+)' \);", php).group(1)
PHONE_REAL = PHONE != PLACEHOLDER
OPENS = re.search(r"define\( 'BR_OPENS', '(\d\d:\d\d)' \);", php).group(1)
CLOSES = re.search(r"define\( 'BR_CLOSES', '(\d\d:\d\d)' \);", php).group(1)
DAYS = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
ADDR = {k: re.search(r"define\( 'BR_%s', '([^']+)' \);" % k, php).group(1) for k in ('STREET', 'CITY', 'REGION', 'ZIP')}
SEO = {m.group(1): (m.group(2).replace("\\'", "'"), m.group(3).replace("\\'", "'"))
       for m in re.finditer(r"^\s*'([^']*)'\s*=> array\( '((?:[^'\\]|\\.)*)', '((?:[^'\\]|\\.)*)' \),\s*$", php, re.M)}

PAGES = {  # path key -> (saved markup file, page type, breadcrumb parent key)
    '': ('01-home', 'WebPage', None),
    'services': ('02-services', 'CollectionPage', ''),
    'services/roof-replacement': ('03-roof-replacement', 'WebPage', 'services'),
    'services/roof-repair': ('04-roof-repair', 'WebPage', 'services'),
    'services/hail-damage': ('05-hail-damage', 'WebPage', 'services'),
    'service-areas': ('06-service-areas', 'CollectionPage', ''),
    'service-areas/normal-il': ('07-normal-il', 'WebPage', 'service-areas'),
    'service-areas/hudson-il': ('08-hudson-il', 'WebPage', 'service-areas'),
    'service-areas/clinton-il': ('09-clinton-il', 'WebPage', 'service-areas'),
    'service-areas/pontiac-il': ('10-pontiac-il', 'WebPage', 'service-areas'),
    'roof-permits-licenses': ('11-roof-permits-licenses', 'WebPage', ''),
    'about': ('12-about', 'AboutPage', ''),
    'contact': ('13-contact', 'ContactPage', ''),
    'faq': ('14-faq', 'FAQPage', ''),
    'privacy-policy': ('15-privacy-policy', 'WebPage', ''),
}
SERVICES = {  # service pages: the service type, worded as on the site
    'services/roof-replacement': 'Roof replacement',
    'services/roof-repair': 'Roof repair',
    'services/hail-damage': 'Hail damage roof repair',
}
TOWN_PAGES = {  # town page -> (town, county)
    'service-areas/normal-il': ('Normal, IL', 'McLean County, IL'),
    'service-areas/hudson-il': ('Hudson, IL', 'McLean County, IL'),
    'service-areas/clinton-il': ('Clinton, IL', 'DeWitt County, IL'),
    'service-areas/pontiac-il': ('Pontiac, IL', 'Livingston County, IL'),
}
BIZ = '{{HOME}}/#business'
SITE = '{{HOME}}/#website'


def place(name, county='McLean County, IL'):
    return {'@type': 'Place', 'name': name, 'containedInPlace': {'@type': 'AdministrativeArea', 'name': county}}


AREAS = [place('Bloomington, IL')] + [place(t, c) for t, c in TOWN_PAGES.values()]


def text(s):
    s = html.unescape(re.sub(r'<[^>]+>', '', s))
    if PHONE_REAL:
        s = s.replace(PLACEHOLDER, PHONE)
    return re.sub(r'\s+', ' ', s).strip()


def url(key):
    return '{{HOME}}/' + (key + '/' if key else '')


def path(key):
    return os.path.join(ROOT, 'pages', PAGES[key][0] + '.html')


def markup(key):
    return open(path(key)).read()


def h1(key):
    return text(re.search(r'<h1[^>]*>(.*?)</h1>', markup(key), re.S).group(1))


def written(key):
    return os.path.exists(path(key))


def business(full):
    b = {
        '@type': 'RoofingContractor',
        '@id': BIZ,
        'name': NAME,
        'url': url(''),
        'address': {'@type': 'PostalAddress', 'streetAddress': ADDR['STREET'], 'addressLocality': ADDR['CITY'],
                    'addressRegion': ADDR['REGION'], 'postalCode': ADDR['ZIP'], 'addressCountry': 'US'},
        'description': NAME + ' is a residential roofing contractor based in Bloomington, IL, serving homes there and in nearby towns, including Normal, Hudson, Clinton and Pontiac.',
        'areaServed': AREAS,
        'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification', 'dayOfWeek': DAYS, 'opens': OPENS, 'closes': CLOSES}],
    }
    if PHONE_REAL:
        b['telephone'] = '+1-' + PHONE
    if full:
        b['logo'] = '{{THEME}}/assets/img/bloomington-roofing-logo.jpg'
        b['image'] = '{{THEME}}/assets/img/bloomington-roofing-logo.jpg'
        b['slogan'] = 'Residential roofing contractor serving Bloomington, IL'
        if PHONE_REAL:
            b['contactPoint'] = {'@type': 'ContactPoint', 'telephone': '+1-' + PHONE, 'contactType': 'customer service',
                                 'areaServed': 'US-IL', 'availableLanguage': 'English'}
        live = [k for k in SERVICES if written(k)]
        if live:
            b['hasOfferCatalog'] = {
                '@type': 'OfferCatalog',
                'name': 'Residential roofing services in Bloomington, IL',
                'itemListElement': [
                    {'@type': 'Offer', 'itemOffered': {'@type': 'Service', '@id': url(k) + '#service', 'name': h1(k), 'serviceType': SERVICES[k], 'url': url(k)}}
                    for k in live
                ],
            }
    return b


def faq_entities(key):
    """Question H2s (or H3s under an FAQ H2) with the paragraphs that follow them."""
    src = markup(key)
    level = 'h2' if PAGES[key][1] == 'FAQPage' else 'h3'
    out = []
    for m in re.finditer(r'<%s[^>]*>(.*?)</%s>(.*?)(?=<h[23]|\Z)' % (level, level), src, re.S):
        q = text(m.group(1))
        if not q.endswith('?'):
            continue
        answer = ' '.join(text(body) for attrs, body in re.findall(r'<p([^>]*)>(.*?)</p>', m.group(2), re.S) if 'br-source' not in attrs)
        out.append({'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': answer}})
    return out


def build(key):
    title, desc = SEO[key]
    kind, parent = PAGES[key][1], PAGES[key][2]
    page = {
        '@type': kind, '@id': url(key) + '#webpage', 'url': url(key), 'name': title, 'headline': h1(key),
        'description': desc, 'inLanguage': 'en-US', 'isPartOf': {'@id': SITE}, 'about': {'@id': BIZ},
    }
    graph = [
        business(full=(key == '')),
        {'@type': 'WebSite', '@id': SITE, 'url': url(''), 'name': NAME, 'inLanguage': 'en-US', 'publisher': {'@id': BIZ}},
        page,
    ]
    if kind == 'FAQPage':
        page['mainEntity'] = faq_entities(key)
    if key in SERVICES:
        graph.append({'@type': 'Service', '@id': url(key) + '#service', 'name': h1(key), 'serviceType': SERVICES[key],
                      'url': url(key), 'provider': {'@id': BIZ}, 'areaServed': AREAS})
    if key in TOWN_PAGES:
        graph.append({'@type': 'Service', '@id': url(key) + '#service', 'name': h1(key), 'serviceType': 'Residential roofing',
                      'url': url(key), 'provider': {'@id': BIZ}, 'areaServed': [place(*TOWN_PAGES[key])]})
    if key:
        trail, k = [], key
        while k is not None:
            trail.insert(0, k)
            k = PAGES[k][2]
        crumbs = [{'@type': 'ListItem', 'position': i + 1, 'name': 'Home' if k == '' else h1(k), 'item': url(k)} for i, k in enumerate(trail) if k == '' or written(k)]
        for i, c in enumerate(crumbs):
            c['position'] = i + 1
        graph.append({'@type': 'BreadcrumbList', '@id': url(key) + '#breadcrumb', 'itemListElement': crumbs})
        page['breadcrumb'] = {'@id': url(key) + '#breadcrumb'}
    return {'@context': 'https://schema.org', '@graph': graph}


def check(key, raw):
    errs = []
    data = json.loads(raw)  # raises if the JSON is not valid
    title, desc = SEO[key]
    if len(title) >= 60: errs.append('title is %d characters' % len(title))
    if len(desc) >= 160: errs.append('description is %d characters' % len(desc))
    if not re.search(r'(Bloomington|Normal|Hudson|Clinton|Pontiac), IL', desc): errs.append('description lacks a town with ", IL"')
    if re.search(r'Bloomington(?!,? (IL|Illinois|Roofing))', title): errs.append('bare "Bloomington" in title')
    if PLACEHOLDER in raw: errs.append('phone placeholder left in schema')
    biz = [n for n in data['@graph'] if n['@type'] == 'RoofingContractor']
    if len(biz) != 1: errs.append('expected one business node')
    else:
        b = biz[0]
        for f in ('name', 'url', 'description', 'areaServed', 'address', 'openingHoursSpecification'):
            if not b.get(f): errs.append('business is missing ' + f)
        if PHONE_REAL and not b.get('telephone'): errs.append('business is missing telephone')
        if PHONE_REAL and not b.get('telephone', '').endswith(PHONE): errs.append('phone does not match the visible number')
        if b.get('name') != NAME: errs.append('business name drift')
        if 'residential roofing contractor' not in b.get('description', ''): errs.append('service wording drift')
        if 'based in Bloomington, IL' not in b.get('description', ''): errs.append('description lost "based in Bloomington, IL" (owner, 2026-12-19)')
        if b.get('address', {}).get('streetAddress') != ADDR['STREET']: errs.append('address drift')
        if not any(a['name'] == 'Bloomington, IL' for a in b.get('areaServed', [])): errs.append('town wording drift')
        for banned in ('geo', 'aggregateRating', 'review', 'priceRange', 'foundingDate'):
            if banned in b: errs.append('unconfirmed fact in schema: ' + banned)
    if '</' in raw: errs.append('contains a closing tag sequence')
    ids = [n.get('@id') for n in data['@graph'] if n.get('@id')]
    if len(ids) != len(set(ids)): errs.append('duplicate @id')
    if PAGES[key][1] == 'FAQPage':
        q = [n for n in data['@graph'] if n['@type'] == 'FAQPage'][0]['mainEntity']
        if len(q) < 5 or any(len(x['acceptedAnswer']['text']) < 20 for x in q): errs.append('FAQ entries look wrong')
    return errs


def main():
    missing = [k for k in PAGES if k not in SEO]
    if missing or len(SEO) != len(PAGES):
        sys.exit('Title map and page list do not match: %s' % missing)
    os.makedirs(OUT, exist_ok=True)
    bad = done = 0
    for key in PAGES:
        name = (key.replace('/', '--') or 'home') + '.json'
        if not written(key):
            print('skip %-36s markup not written yet' % name)
            continue
        raw = json.dumps(build(key), indent=1, ensure_ascii=True).replace('</', '<\\/')
        errs = check(key, raw)
        if errs:
            bad += 1
            print('FAIL %-36s %s' % (name, '; '.join(errs)))
            continue
        open(os.path.join(OUT, name), 'w').write(raw + '\n')
        done += 1
        print('ok   %-36s %d nodes, %d bytes' % (name, len(json.loads(raw)['@graph']), len(raw)))
    if bad:
        sys.exit('%d page(s) failed validation. Do not deploy.' % bad)
    print('%d schema file(s) valid; titles and descriptions checked for all %d pages.' % (done, len(PAGES)))


if __name__ == '__main__':
    main()
