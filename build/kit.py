"""Conlee HVAC concept site: shared layout, navigation and components.

Links inside page markup start with "~/" and are rewritten to the page's relative root at render time.
"""
import html, json, os, re
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, 'src')
IMG = os.path.join(SRC, 'assets', 'img')

# ---------------------------------------------------------------- company facts (fictional)
CO = 'Conlee HVAC'
LIC = 'TACLA00555019C'
TEL_RES = ('(214) 555-0167', '+12145550167')
TEL_COM = ('(214) 555-0182', '+12145550182')
TEL_OFF = ('(214) 555-0110', '+12145550110')
YEAR0 = 1987


def esc(s):
    return html.escape(s, quote=True)


def ico(name, cls='ico'):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'


def tel(t=TEL_RES, cls='tel', label=None):
    return f'<a class="{cls}" href="tel:{t[1]}">{label or t[0]}</a>'


# ---------------------------------------------------------------- images
_dims = {}


def dims(name):
    if name not in _dims:
        with Image.open(os.path.join(IMG, name + '.webp')) as im:
            _dims[name] = im.size
    return _dims[name]


def img(name, alt, sizes='(max-width: 900px) 100vw, 50vw', eager=False, cls='', extra=''):
    w, h = dims(name)
    srcs = [f'~/assets/img/{name}-800.webp 800w']
    if os.path.exists(os.path.join(IMG, name + '-1280.webp')):
        srcs.append(f'~/assets/img/{name}-1280.webp 1280w')
    srcs.append(f'~/assets/img/{name}.webp {w}w')
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ''
    return (f'<img src="~/assets/img/{name}.webp" srcset="{", ".join(srcs)}" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{esc(alt)}" {load} decoding="async"{c}{extra}>')


def photo(name, alt, ratio='ar-43', sizes='(max-width: 900px) 100vw, 50vw', plate=None, cls='', eager=False):
    p = ''
    if plate:
        p = '<div class="plate">' + ''.join(f'<span>{esc(x)}</span>' for x in plate) + '</div>'
    return f'<figure class="ph-img {ratio} {cls}" style="margin:0">{img(name, alt, sizes, eager)}{p}</figure>'


# ---------------------------------------------------------------- navigation data
RES_SERVICES = [
    ('residential/cooling.html', 'snowflake', 'Air conditioning', 'Repair, tune-ups and refrigerant leaks'),
    ('residential/heating.html', 'flame', 'Heating', 'Gas furnaces, heat strips and safety checks'),
    ('residential/heat-pumps.html', 'fan', 'Heat pumps', 'Variable-speed and dual-fuel systems'),
    ('residential/ductless.html', 'air-vent', 'Ductless mini-splits', 'Garages, additions and bonus rooms'),
    ('residential/air-quality.html', 'wind', 'Indoor air quality', 'Filtration, dehumidifiers, UV and fresh air'),
    ('residential/ductwork.html', 'route', 'Ducts, zoning & thermostats', 'Attic duct repair, sealing and controls'),
    ('residential/emergency.html', 'siren', '24/7 emergency service', 'Nights, weekends and holidays'),
]
RES_NEW = [
    ('residential/replacement.html', 'calculator', 'New system estimator', 'Good, better and best installed prices'),
    ('residential/financing.html', 'credit-card', 'Financing & rebates', 'Monthly payments and Oncor incentives'),
    ('residential/pricing.html', 'receipt', 'Price guide', 'Published prices for common repairs'),
    ('residential/comfort-club.html', 'badge-check', 'Comfort Club', 'Two tune-ups a year and priority service'),
]
RES_ABOUT = [
    ('residential/reviews.html', 'star', 'Reviews', '4.9 from 6,800 DFW homeowners'),
    ('residential/service-area.html', 'map-pin', 'Service area', 'Dallas, Tarrant, Collin, Denton and Rockwall'),
    ('residential/property-managers.html', 'key', 'Property managers', 'Rental portfolios, HOAs and builders'),
    ('about.html', 'users', 'About Conlee', 'Family-run in Garland since 1987'),
]
COM_SERVICES = [
    ('commercial/service.html', 'siren', '24/7 service & repair', '2-hour emergency response, all makes'),
    ('commercial/maintenance.html', 'clipboard-check', 'Planned maintenance', 'ASHRAE 180 agreements and pricing tool'),
    ('commercial/rooftop-units.html', 'fan', 'Rooftop units', 'Service, replacement and fleet planning'),
    ('commercial/central-plants.html', 'factory', 'Chillers, boilers & towers', 'Central plant service and repair'),
    ('commercial/vrf.html', 'network', 'VRF systems', 'Service, retrofits and commissioning'),
    ('commercial/refrigeration.html', 'refrigerator', 'Commercial refrigeration', 'Walk-ins, ice machines and racks'),
    ('commercial/critical-cooling.html', 'server', 'Critical cooling', 'Data rooms, labs and healthcare spaces'),
]
COM_SYSTEMS = [
    ('commercial/controls.html', 'cpu', 'Controls & building automation', 'Open BACnet and Niagara 4 systems'),
    ('commercial/energy-iaq.html', 'leaf', 'Energy & indoor air', 'Retro-commissioning, ASHRAE 62.1 and 241'),
    ('commercial/design-build.html', 'pencil-ruler', 'Design-build & replacement', 'Tenant finish-out and system replacement'),
]
COM_CO = [
    ('commercial/safety.html', 'hard-hat', 'Safety & quality', 'EMR 0.71, prequalification documents'),
    ('commercial/capability-statement.html', 'file-text', 'Capability statement', 'One page, ready to print'),
    ('commercial/portal.html', 'monitor', 'Conlee Connect portal', 'Work orders, equipment and invoices'),
    ('about.html', 'users', 'About Conlee', 'Garland, Fort Worth and Frisco'),
    ('careers.html', 'graduation-cap', 'Careers', 'Technicians, controls and apprentices'),
]


def _mega_links(items, here):
    out = []
    for href, ic, t, d in items:
        cur = ' aria-current="page"' if href == here else ''
        out.append(f'<li><a class="mega-a" href="~/{href}"{cur}>{ico(ic)}<span><strong>{esc(t)}</strong><small>{esc(d)}</small></span></a></li>')
    return '<ul>' + ''.join(out) + '</ul>'


def _mega(mid, cols, side):
    c = ''.join(f'<div><h3>{esc(h)}</h3>{body}</div>' for h, body in cols)
    while c.count('<h3>') < 3:
        c += '<div></div>'
    return f'<div class="mega" id="{mid}"><div class="wrap mega-in">{c}{side}</div></div>'


def _side(h, p, t, btn_href, btn_label):
    return (f'<aside class="mega-side"><h4>{esc(h)}</h4><p>{esc(p)}</p>'
            f'<a class="big" href="tel:{t[1]}">{t[0]}</a>'
            f'<a class="btn btn-sm" href="~/{btn_href}">{esc(btn_label)}</a></aside>')


def nav_for(div, here):
    """Return (desktop nav html, megas html, mobile nav sections)."""
    def plain(href, label):
        cur = ' aria-current="page"' if href == here else ''
        return f'<li><a class="nav-a" href="~/{href}"{cur}>{esc(label)}</a></li>'

    def btn(mid, label, items):
        tops = {'residential/replacement.html', 'residential/pricing.html', 'residential/comfort-club.html', 'commercial/maintenance.html', 'commercial/markets.html', 'commercial/projects.html'}
        on = ' is-here' if any(h == here for h, *_ in items) and not (div != 'co' and here in tops) else ''
        return f'<li><button type="button" class="nav-a{on}" aria-expanded="false" aria-controls="{mid}">{esc(label)}{ico("chevron-down")}</button></li>'

    if div == 'res':
        side = _side('No cooling tonight?', 'A dispatcher answers around the clock. Evening windows run until 8 pm, seven days a week.', TEL_RES, 'residential/book.html', 'Book online')
        megas = _mega('mega-svc', [('Repair and service', _mega_links(RES_SERVICES[:4], here)), ('More services', _mega_links(RES_SERVICES[4:], here)), ('New systems & plans', _mega_links(RES_NEW, here))], side)
        megas += _mega('mega-about', [('Homeowners', _mega_links(RES_ABOUT[:2], here)), ('Partners', _mega_links(RES_ABOUT[2:3], here)), ('Company', _mega_links(RES_ABOUT[3:], here))], side)
        nav = (btn('mega-svc', 'Services', RES_SERVICES + RES_NEW) + plain('residential/replacement.html', 'New systems')
               + plain('residential/pricing.html', 'Pricing') + plain('residential/comfort-club.html', 'Comfort Club')
               + btn('mega-about', 'About', RES_ABOUT))
        mob = [('Services', RES_SERVICES), ('New systems & plans', RES_NEW), ('About', RES_ABOUT)]
    elif div == 'com':
        side = _side('Equipment down?', 'The service desk answers 24/7. Priority 1 calls get a technician on site within 2 hours.', TEL_COM, 'commercial/request.html', 'Request service')
        megas = _mega('mega-svc', [('Service and repair', _mega_links(COM_SERVICES[:4], here)), ('Specialty systems', _mega_links(COM_SERVICES[4:], here)), ('Building systems', _mega_links(COM_SYSTEMS, here))], side)
        megas += _mega('mega-co', [('Working with us', _mega_links(COM_CO[:2], here)), ('Clients', _mega_links(COM_CO[2:3], here)), ('Company', _mega_links(COM_CO[3:], here))], side)
        nav = (btn('mega-svc', 'Services', COM_SERVICES + COM_SYSTEMS) + plain('commercial/maintenance.html', 'Maintenance')
               + plain('commercial/markets.html', 'Markets') + plain('commercial/projects.html', 'Projects')
               + btn('mega-co', 'Company', COM_CO))
        mob = [('Service and repair', COM_SERVICES), ('Building systems', COM_SYSTEMS + [('commercial/markets.html', 'building-2', 'Markets', ''), ('commercial/projects.html', 'layers', 'Projects', '')]), ('Company', COM_CO)]
    else:
        side = _side('Need service today?', 'Homeowners and facility teams reach a live dispatcher at any hour.', TEL_RES, 'residential/book.html', 'Book home service')
        megas = _mega('mega-home', [('Repair and service', _mega_links(RES_SERVICES[:4], here)), ('More services', _mega_links(RES_SERVICES[4:], here)), ('New systems & plans', _mega_links(RES_NEW, here))], side)
        side2 = _side('Facility emergency?', 'Priority 1 calls get a technician on site within 2 hours, 24/7.', TEL_COM, 'commercial/request.html', 'Request service')
        megas += _mega('mega-biz', [('Service and repair', _mega_links(COM_SERVICES[:4], here)), ('Specialty systems', _mega_links(COM_SERVICES[4:], here)), ('Building systems', _mega_links(COM_SYSTEMS, here))], side2)
        nav = (btn('mega-home', 'Home services', RES_SERVICES + RES_NEW) + btn('mega-biz', 'Commercial', COM_SERVICES + COM_SYSTEMS)
               + plain('about.html', 'About') + plain('careers.html', 'Careers') + plain('contact.html', 'Contact'))
        mob = [('Home services', RES_SERVICES + RES_NEW), ('Commercial', COM_SERVICES + COM_SYSTEMS),
               ('Company', [('about.html', 'users', 'About Conlee', ''), ('residential/reviews.html', 'star', 'Reviews', ''), ('careers.html', 'graduation-cap', 'Careers', ''), ('contact.html', 'message-square', 'Contact', ''), ('brand.html', 'layers', 'Brand guide', '')])]
    return nav, megas, mob


# ---------------------------------------------------------------- sprite
LOGO = json.load(open(os.path.join(HERE, 'logo.json')))
ALWAYS = ['snowflake', 'flame', 'droplets', 'triangle-alert', 'wrench', 'house-plus', 'power', 'thermometer', 'refrigerator',
          'cpu', 'clipboard-check', 'hard-hat', 'calendar-check', 'phone', 'x', 'menu', 'chevron-down']


def icon_symbol(name):
    s = open(os.path.join(HERE, 'icons', name + '.svg')).read()
    inner = re.search(r'<svg[^>]*>(.*)</svg>', s, re.S).group(1)
    inner = re.sub(r'\s*\n\s*', '', inner).replace(' />', '/>')
    return f'<symbol id="i-{name}" viewBox="0 0 24 24">{inner}</symbol>'


def sprite(markup):
    used = sorted(set(re.findall(r'#i-([a-z0-9-]+)', markup)) | set(ALWAYS))
    syms = ''.join(icon_symbol(n) for n in used)
    return (f'<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">'
            f'<!-- Icons: Lucide, ISC License, (c) Lucide Icons and Contributors -->{LOGO["symbol"]}{LOGO["mark"]}{syms}</svg>')


# ---------------------------------------------------------------- page chrome
def logo_svg(cls='logo', label=None):
    lab = f' role="img" aria-label="{esc(label)}"' if label else ' aria-hidden="true"'
    return f'<svg class="{cls}" viewBox="{LOGO["vb"]}"{lab}><use href="#logo"/></svg>'


def head(p, r, css_v, js_v):
    title = p['title'] if p['path'] == 'index.html' else f"{p['title']} | {CO}"
    desc = esc(p['desc'])
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="claude:search" content="{desc}">
<meta name="description" content="{desc}">
<meta name="robots" content="noindex, nofollow, noarchive, nosnippet, noimageindex">
<meta name="theme-color" content="#0B2545">
<meta name="color-scheme" content="light">
<meta name="format-detection" content="telephone=no">
<link rel="icon" href="{r}assets/brand/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{r}assets/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/css/site.css?v={css_v}">
<script src="{r}assets/js/site.js?v={js_v}" defer></script>
</head>'''


def chrome_top(p):
    div, here = p['div'], p['path']
    nav, megas, mob = nav_for(div, here)
    res_cur = ' aria-current="true"' if div == 'res' else ''
    com_cur = ' aria-current="true"' if div == 'com' else ''
    t = TEL_COM if div == 'com' else TEL_RES
    em_label = '24/7 facility service' if div == 'com' else '24/7 emergency'
    brand_label = {'res': 'Conlee HVAC home services', 'com': 'Conlee HVAC commercial', 'co': 'Conlee HVAC home'}[div]
    brand_href = {'res': 'residential/index.html', 'com': 'commercial/index.html', 'co': 'index.html'}[div]
    if div == 'com':
        cta = f'<a class="btn btn-sm" href="~/commercial/request.html">{ico("siren")}Request service</a>'
        tel_block = f'<a class="hdr-tel" href="tel:{t[1]}"><small>Service desk, 24/7</small><b>{t[0]}</b></a>'
    else:
        cta = f'<a class="btn btn-sm" href="~/residential/book.html">{ico("calendar-check")}Book service</a>'
        if div == 'co':
            cta = f'<a class="btn btn-ghost btn-sm" href="~/commercial/request.html">Commercial service</a>' + cta
        tel_block = f'<a class="hdr-tel" href="tel:{t[1]}"><small>Call or text, 24/7</small><b>{t[0]}</b></a>'
    mob_secs = ''
    for i, (h, items) in enumerate(mob):
        lis = ''.join(f'<li><a href="~/{hr}">{ico(ic)}{esc(tl)}</a></li>' for hr, ic, tl, _ in items)
        op = ' open' if i == 0 else ''
        mob_secs += f'<details{op}><summary>{esc(h)}{ico("chevron-down")}</summary><ul>{lis}</ul></details>'
    if div != 'co':
        mob_secs += '<a class="mn" href="~/careers.html">Careers</a><a class="mn" href="~/contact.html">Contact</a>'
    if div == 'com':
        mfoot = f'<a class="btn btn-block" href="~/commercial/request.html">Request service</a><a class="btn btn-navy btn-block" href="tel:{TEL_COM[1]}">{ico("phone")}Service desk {TEL_COM[0]}</a><p>Priority 1 response within 2 hours, 24/7</p>'
        mbar = f'<a class="btn btn-navy" href="tel:{TEL_COM[1]}">{ico("phone")}Call desk</a><a class="btn" href="~/commercial/request.html">{ico("siren")}Request</a>'
    else:
        mfoot = f'<a class="btn btn-block" href="~/residential/book.html">{ico("calendar-check")}Book service online</a><a class="btn btn-navy btn-block" href="tel:{TEL_RES[1]}">{ico("phone")}Call {TEL_RES[0]}</a><p>Phones answered 24/7 · $89 diagnostic, waived with repair</p>'
        mbar = f'<a class="btn btn-navy" href="tel:{TEL_RES[1]}">{ico("phone")}Call 24/7</a><a class="btn" href="~/residential/book.html">{ico("calendar-check")}Book online</a>'
    portal = f'<a href="~/commercial/portal.html" class="hide-m">{ico("monitor")}Client portal</a>' if div == 'com' else ''
    div_tag = {'res': 'Home services', 'com': 'Commercial', 'co': ''}[div]
    tag_html = f'<span class="brand-tag">{div_tag}</span>' if div_tag else ''
    return f'''<a class="skip" href="#main">Skip to content</a>
<div class="demo" role="note"><div class="wrap"><span><span class="demo-l">Concept site. Conlee HVAC is a fictional company; prices, figures, projects and reviews are sample content. Photography: Pexels.</span><span class="demo-s">Concept site: fictional company, sample content.</span></span><button type="button" aria-label="Hide this notice">{ico("x")}</button></div></div>
<div class="util"><div class="wrap">
<nav class="div-sw" aria-label="Divisions"><a href="~/residential/index.html"{res_cur}>{ico("house")}<span class="ln">For your home</span><span class="sn">Home</span></a><a href="~/commercial/index.html"{com_cur}>{ico("building-2")}<span class="ln">For your business</span><span class="sn">Business</span></a></nav>
<div class="util-r"><span class="lic">TDLR {LIC}</span>{portal}<a href="~/careers.html" class="hide-s">Careers</a><a class="em" href="tel:{t[1]}"><i class="dot"></i><span>{em_label}</span> {t[0]}</a></div>
</div></div>
<header class="hdr"><div class="wrap hdr-in">
<a class="brand" href="~/{brand_href}" aria-label="{brand_label}">{logo_svg()}{tag_html}</a>
<nav class="nav" aria-label="Main"><ul>{nav}</ul></nav>
<div class="hdr-cta">{tel_block}{cta}</div>
<button type="button" class="burger" aria-expanded="false" aria-controls="mnav" aria-label="Open menu">{ico("menu")}</button>
</div>{megas}</header>
<dialog class="mnav" id="mnav" aria-label="Menu">
<div class="mnav-top">{logo_svg()}<button type="button" class="mnav-x" aria-label="Close menu">{ico("x")}</button></div>
<div class="mnav-sw"><a href="~/residential/index.html"{res_cur}>{ico("house")}Home</a><a href="~/commercial/index.html"{com_cur}>{ico("building-2")}Business</a></div>
<nav aria-label="Mobile">{mob_secs}</nav>
<div class="mnav-foot">{mfoot}</div>
</dialog>
<div class="mbar" aria-label="Quick actions">{mbar}</div>'''


def footer(p):
    col = lambda h, items: f'<div><h4>{h}</h4><ul>' + ''.join(f'<li><a href="~/{hr}">{esc(t)}</a></li>' for hr, t in items) + '</ul></div>'
    home = col('Home services', [('residential/cooling.html', 'Air conditioning'), ('residential/heating.html', 'Heating'), ('residential/heat-pumps.html', 'Heat pumps'), ('residential/replacement.html', 'New system estimator'), ('residential/pricing.html', 'Price guide'), ('residential/comfort-club.html', 'Comfort Club'), ('residential/financing.html', 'Financing & rebates'), ('residential/book.html', 'Book online')])
    biz = col('Commercial', [('commercial/service.html', '24/7 service'), ('commercial/maintenance.html', 'Planned maintenance'), ('commercial/rooftop-units.html', 'Rooftop units'), ('commercial/central-plants.html', 'Central plants'), ('commercial/controls.html', 'Controls & BAS'), ('commercial/design-build.html', 'Design-build'), ('commercial/projects.html', 'Projects'), ('commercial/request.html', 'Request service')])
    co = col('Company', [('about.html', 'About Conlee'), ('residential/reviews.html', 'Reviews'), ('residential/service-area.html', 'Service area'), ('careers.html', 'Careers'), ('commercial/safety.html', 'Safety'), ('contact.html', 'Contact'), ('brand.html', 'Brand guide')])
    ft, fl = (TEL_COM, 'Commercial service desk, answered 24/7') if p['div'] == 'com' else (TEL_RES, 'Phones answered 24 hours a day')
    return f'''<footer class="ftr">
<div class="wrap ftr-top">
<div class="ftr-brand">{logo_svg('logo inv', 'Conlee HVAC')}<p>Heating, air conditioning and refrigeration for North Texas homes and buildings, from three service centers since {YEAR0}.</p><a class="big" href="tel:{ft[1]}">{ft[0]}</a><span>{fl}</span></div>
{home}{biz}{co}
<div class="ftr-talk"><h4>Talk to us</h4><ul>
<li>Homes, 24/7<br><a href="tel:{TEL_RES[1]}">{TEL_RES[0]}</a></li>
<li>Commercial service desk, 24/7<br><a href="tel:{TEL_COM[1]}">{TEL_COM[0]}</a></li>
<li>Office and careers<br><a href="tel:{TEL_OFF[1]}">{TEL_OFF[0]}</a></li>
</ul></div>
</div>
<div class="wrap ftr-lic">
<div><b>Service centers</b>Garland (headquarters) · Fort Worth · Frisco, Texas</div>
<div><b>Licensed</b>TDLR air conditioning and refrigeration contractor {LIC}, Class A</div>
<div><b>Certified</b>EPA Section 608 Universal technicians · ACCA Manual J, S and D design</div>
<div><b>Hours</b>Phones 24/7 · Dispatch 7 am–8 pm daily · Office Mon–Fri 7–6</div>
</div>
<div class="wrap ftr-tdlr">Regulated by The Texas Department of Licensing and Regulation, P.O. Box 12157, Austin, Texas 78711, 1-800-803-9202, 512-539-5669; www.tdlr.texas.gov. The license number on this concept site is a sample.</div>
<div class="wrap ftr-bot"><span>© <span data-year>2026</span> Conlee HVAC, Inc. A concept site by Big Blue Web Services.</span><nav aria-label="Legal"><a href="~/privacy.html">Privacy</a><a href="~/brand.html">Brand guide</a><a href="~/contact.html">Contact</a></nav></div>
</footer>'''


# ---------------------------------------------------------------- components
def sh(kick, h2, lead='', center=False, kick_icon=None, h='h2'):
    k = f'<p class="kick">{ico(kick_icon) if kick_icon else ""}{kick}</p>' if kick else ''
    l = f'<p class="lead">{lead}</p>' if lead else ''
    return f'<div class="sh{" center" if center else ""}"><div>{k}<{h}>{h2}</{h}></div>{l}</div>'


def crumbs(items):
    lis = ''.join(f'<li><a href="~/{h}">{esc(t)}</a></li>' if h else f'<li aria-current="page">{esc(t)}</li>' for h, t in items)
    return f'<nav aria-label="Breadcrumb"><ol class="crumbs">{lis}</ol></nav>'


def page_hero(cr, kick, h1, lead, actions='', media='', meta=None, bg=None, kick_icon=None, extra=''):
    k = f'<p class="kick">{ico(kick_icon) if kick_icon else ""}{kick}</p>' if kick else ''
    m = ''
    if meta:
        m = '<div class="ph-meta">' + ''.join(f'<span>{ico(i)}{t}</span>' for i, t in meta) + '</div>'
    a = f'<div class="actions">{actions}</div>' if actions else ''
    body = f'<div class="ph-t">{crumbs(cr)}{k}<h1>{h1}</h1><p class="lead">{lead}</p>{a}{m}{extra}</div>'
    if bg:
        return (f'<section class="ph ph-photo on-dark"><div class="ph-bg">{img(bg[0], bg[1], "100vw", eager=True)}</div>'
                f'<div class="wrap ph-in solo">{body}</div></section>')
    grid = '<div class="ph-grid" aria-hidden="true"></div>'
    if media:
        return f'<section class="ph on-dark">{grid}<div class="wrap ph-in">{body}<div class="ph-media">{media}</div></div></section>'
    return f'<section class="ph on-dark">{grid}<div class="wrap ph-in solo">{body}</div></section>'


def subnav(items):
    return '<nav class="subnav" aria-label="On this page"><div class="wrap">' + ''.join(f'<a href="#{i}">{esc(t)}</a>' for i, t in items) + '</div></nav>'


def card(icon, title, text, href=None, link='Learn more', extra=''):
    ib = f'<span class="ico-b">{ico(icon)}</span>' if icon else ''
    if href:
        return (f'<a class="card card-a" href="~/{href}">{ib}<h3>{title}</h3><p>{text}</p>{extra}'
                f'<span class="link">{link}{ico("arrow-right")}</span></a>')
    return f'<div class="card">{ib}<h3>{title}</h3><p>{text}</p>{extra}</div>'


def pcard(name, alt, title, text, href, tag=None, link='Learn more'):
    t = f'<span class="tag">{tag}</span>' if tag else ''
    return (f'<a class="pcard" href="~/{href}"><div class="ph-img">{img(name, alt, "(max-width: 720px) 100vw, (max-width: 1060px) 50vw, 33vw")}</div>'
            f'<div class="pcard-b">{t}<h3>{title}</h3><p>{text}</p><span class="link">{link}{ico("arrow-right")}</span></div></a>')


def ticks(items, cls='ticks'):
    return f'<ul class="{cls}">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


def faq(items, h='Questions homeowners ask', kick='FAQ', lead=''):
    det = ''.join(f'<details><summary>{q}{ico("plus")}</summary><div class="a">{a if a.startswith("<") else "<p>" + a + "</p>"}</div></details>' for q, a in items)
    return f'<div class="split top"><div>{sh(kick, h, lead)}</div><div class="faq">{det}</div></div>'


def cta(h, p, btns, navy=False):
    return f'<section class="cta{" navy" if navy else ""}"><div class="wrap cta-in"><div><h2>{h}</h2><p>{p}</p></div><div class="actions">{btns}</div></div></section>'


def cta_res(h='Need a technician today?', p='Book online in two minutes or call a dispatcher at any hour. You get a written price before any work starts.'):
    return cta(h, p, f'<a class="btn btn-white btn-lg" href="~/residential/book.html">{ico("calendar-check")}Book online</a><a class="btn btn-ghost btn-lg" href="tel:{TEL_RES[1]}">{ico("phone")}{TEL_RES[0]}</a>')


def cta_com(h='Talk to the service desk', p='Priority 1 calls get a technician on site within 2 hours, 24/7. For planned work, we answer a request the same business day.'):
    return cta(h, p, f'<a class="btn btn-white btn-lg" href="~/commercial/request.html">{ico("siren")}Request service</a><a class="btn btn-ghost btn-lg" href="tel:{TEL_COM[1]}">{ico("phone")}{TEL_COM[0]}</a>', navy=True)


def stars(n=5):
    return '★' * n + '☆' * (5 - n)


def review(q, name, where, tag='', n=5, cat=''):
    parts = [w for w in name.replace('.', '').split() if w[0].isupper()]
    ini = (parts[0][0] + parts[-1][0]) if len(parts) > 1 else parts[0][:2]
    t = f'<span class="tag">{tag}</span>' if tag else ''
    c = f' data-cat="{cat}"' if cat else ''
    return (f'<figure class="rev"{c} style="margin:0"><div class="stars" aria-label="{n} out of 5 stars">{stars(n)}</div>'
            f'<blockquote>{q}</blockquote><footer><span class="av" aria-hidden="true">{ini}</span><span><b>{esc(name)}</b>{esc(where)}</span>{t}</footer></figure>')


def promises(dark=True):
    items = [
        ('file-check', 'A written price first', 'You approve the exact price before any work starts. No hourly meter, no surprises on the invoice.'),
        ('clock', 'On time, or $75 off', 'We text a photo of your technician and a live ETA. Late for your window, and we take $75 off the bill.'),
        ('shield-check', '2-year repair warranty', 'Parts and labor on every repair for two years. If the same part fails, we come back free.'),
        ('award', '10-year installs', 'New systems carry 10 years of parts and labor, registered for you, with a 1-year satisfaction promise.'),
    ]
    return '<div class="prom">' + ''.join(f'<div>{ico(i)}<h3>{t}</h3><p>{d}</p></div>' for i, t, d in items) + '</div>'


def field(name, label, typ='text', req=True, opt=False, ph='', auto='', full=False, attrs='', hint=''):
    o = ' <span class="opt">(optional)</span>' if opt else ''
    r = ' required' if req and not opt else ''
    a = f' autocomplete="{auto}"' if auto else ''
    p = f' placeholder="{esc(ph)}"' if ph else ''
    h = f'<p class="hint" id="{name}-hint">{hint}</p>' if hint else ''
    d = f' aria-describedby="{name}-hint"' if hint else ''
    cls = ' full' if full else ''
    if typ == 'textarea':
        inp = f'<textarea id="f-{name}" name="{name}"{r}{p}{d} {attrs}></textarea>'
    else:
        inp = f'<input id="f-{name}" name="{name}" type="{typ}"{r}{a}{p}{d} {attrs}>'
    return f'<div class="field{cls}"><label for="f-{name}">{label}{o}</label>{inp}{h}<p class="err"></p></div>'


def select(name, label, options, req=True, opt=False, full=False, first='Choose one'):
    o = ' <span class="opt">(optional)</span>' if opt else ''
    r = ' required' if req and not opt else ''
    ops = f'<option value="">{first}</option>' + ''.join(
        f'<option value="{esc(v)}">{esc(t)}</option>' if isinstance(v, str) else '' for v, t in options)
    return f'<div class="field{" full" if full else ""}"><label for="f-{name}">{label}{o}</label><select id="f-{name}" name="{name}"{r}>{ops}</select><p class="err"></p></div>'


def hidden_bits(form_id):
    return (f'<input type="hidden" name="form" value="{form_id}"><input type="hidden" name="_t" value="0">'
            '<div class="hp" aria-hidden="true"><label>Leave this empty<input type="text" name="website" tabindex="-1" autocomplete="off"></label></div>')


def consent(text='I agree to be contacted about this request by phone, text or email. Message and data rates may apply; reply STOP to opt out of texts.'):
    return f'<label class="check full"><input type="checkbox" name="consent" value="yes" required><span>{text}</span></label>'


def drop(name='files', label='Photos or documents', hint='Photos of the unit and its nameplate help us bring the right parts. JPG, PNG, HEIC or PDF, up to 8 MB each.'):
    return (f'<div class="field full"><span class="flabel">{label} <span class="opt">(optional)</span></span>'
            f'<div class="drop">{ico("upload")}<p><strong>Choose files</strong> or drag them here</p><p class="small">{hint}</p>'
            f'<input type="file" name="{name}[]" multiple accept=".jpg,.jpeg,.png,.heic,.heif,.webp,.pdf,.doc,.docx" aria-label="{label}"><ul class="files"></ul></div><p class="err"></p></div>')


def opt(name, value, title, sub='', icon=None, req=False, label=None, checked=False, typ='radio'):
    i = ico(icon) if icon else ''
    s = f'<small>{sub}</small>' if sub else ''
    r = ' required' if req else ''
    c = ' checked' if checked else ''
    dl = f' data-label="{esc(label or title)}"'
    return f'<label class="opt"><input type="{typ}" name="{name}" value="{esc(value)}"{r}{c}{dl}><span>{i}<span><b>{title}</b>{s}</span></span></label>'


def spec(items, cls='spec'):
    return f'<dl class="{cls}">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in items) + '</dl>'


def table(head_cells, rows, cls='tbl stack', caption=''):
    cap = f'<caption class="sr">{caption}</caption>' if caption else ''
    th = ''.join(f'<th scope="col">{h}</th>' for h in head_cells)
    body = ''
    for r in rows:
        if isinstance(r, str):
            body += f'<tr class="grp"><td colspan="{len(head_cells)}">{r}</td></tr>'
            continue
        tds = ''
        for i, c in enumerate(r):
            cl = ''
            if isinstance(c, tuple):
                c, cl = c
                cl = f' class="{cl}"'
            tds += f'<td data-l="{esc(re.sub("<[^>]+>", "", head_cells[i]))}"{cl}>{c}</td>'
        body += f'<tr>{tds}</tr>'
    return f'<div class="tbl-wrap"><table class="{cls}">{cap}<thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'


def stats(items):
    return '<div class="stats">' + ''.join(f'<div class="stat"><b>{a}</b><span>{b}</span></div>' for a, b in items) + '</div>'


def flow(items):
    return '<ol class="flow">' + ''.join(f'<li><span class="t">{t}</span><h3>{h}</h3><p>{p}</p></li>' for t, h, p in items) + '</ol>'
