from kit import *
from data import REVIEWS, COM_QUOTES
import diagrams as D

PAGES = []


def add(path, title, desc, body, div='co', cls=''):
    PAGES.append(dict(path=path, title=title, desc=desc, body=body, div=div, cls=cls))


# ------------------------------------------------------------------ request card (shared by the three home pages)
def req_card(mode='home', switch=True):
    top = ''
    if switch:
        top = (f'<div class="req-top" role="group" aria-label="Who needs service?">'
               f'<button type="button" class="seg" data-mode="home" aria-pressed="true">{ico("house")}For my home</button>'
               f'<button type="button" class="seg" data-mode="biz" aria-pressed="false">{ico("building-2")}For my business</button></div>')
    return f'''<div class="req" data-req="{mode}">{top}
<form class="req-b" action="#" novalidate>
<h2 data-req-title>Book a technician</h2>
<fieldset class="req-step"><legend><i>1</i>What’s going on?</legend><div class="chips" data-issues></div></fieldset>
<div class="req-step"><label class="req-l" for="req-zip-{mode}"><i>2</i>Your ZIP code</label><input class="inp" id="req-zip-{mode}" name="zip" inputmode="numeric" autocomplete="postal-code" maxlength="5" placeholder="e.g. 75040"><p class="zip-msg" aria-live="polite"></p></div>
<fieldset class="req-step"><legend><i>3</i><span data-when-l>Pick an arrival window</span></legend><div class="chips" data-when></div></fieldset>
<button class="btn req-go" type="submit" data-req-go>See times &amp; finish booking {ico("arrow-right")}</button>
<p class="req-foot" data-req-foot="home">$89 diagnostic, waived with any repair. Or call <a href="tel:{TEL_RES[1]}">{TEL_RES[0]}</a></p>
<p class="req-foot" data-req-foot="biz" hidden>Service desk 24/7: <a href="tel:{TEL_COM[1]}">{TEL_COM[0]}</a>. Priority 1 on site in 2 hours.</p>
</form></div>'''


# ------------------------------------------------------------------ home page
def home():
    hero = f'''<section class="hero" data-hero="switch">
<div class="hero-bg">{img("home-brick", "Two-story red-brick house with a green lawn on a sunny North Texas afternoon", "100vw", eager=True, cls="is-on", extra=' data-bg="home"')}{img("roof-aerial", "Aerial view of rooftop air-conditioning units on a commercial building", "100vw", extra=' data-bg="biz"').replace('loading="lazy"', 'loading="eager"')}</div>
<div class="wrap hero-in">
<div class="hero-t">
<p class="kick" data-for="home">{ico("clock")}Openings today across Dallas, Tarrant and Collin counties</p>
<p class="kick" data-for="biz" hidden>{ico("siren")}24/7 commercial service desk: {TEL_COM[0]}</p>
<h1 data-for="home">Heating and air repair for North Texas homes</h1>
<h1 data-for="biz" hidden>HVAC service and maintenance for Dallas–Fort Worth buildings</h1>
<p class="lead" data-for="home">Tell us what’s wrong, enter your ZIP and pick an arrival window. A Conlee technician arrives with a stocked truck and gives you a written price before any work starts.</p>
<p class="lead" data-for="biz" hidden>Rooftop units, chillers, VRF and refrigeration, kept running under written service agreements. Priority 1 calls get a technician on site within 2 hours, 24/7, from three DFW service centers.</p>
<div class="proof"><span><span class="stars" aria-hidden="true">★★★★★</span>4.9 from 6,800 reviews</span><span>{ico("shield-check")}TDLR licensed since {YEAR0}</span><span>{ico("truck")}96 trucks, 3 service centers</span></div>
<div class="hero-alt" data-for="home">Replacing a system? <a href="~/residential/replacement.html">See installed prices in 30 seconds</a></div>
<div class="hero-alt" data-for="biz" hidden>Budgeting maintenance? <a href="~/commercial/maintenance.html">Price a PM agreement</a></div>
</div>
{req_card()}
</div></section>'''

    divs = f'''<section class="band"><div class="wrap">
{sh("Two divisions, one standard", "For your home, or for the buildings you run", "Residential service is our engine: 112 technicians on the road every day. Our commercial division keeps 640 buildings running under written agreements and builds replacements to engineered design.")}
<div class="divs">
<article class="dv">{photo("family-sofa", "Family relaxing on a sofa in a cool living room", "ar-169", "(max-width: 860px) 100vw, 50vw")}<span class="tag">{ico("house")}Home services</span>
<div class="dv-b"><h3>Repairs today, new systems priced in the open</h3><p class="lead">Air conditioning, heating, heat pumps and indoor air for houses across DFW. Evening and Saturday windows, a published price guide, and a replacement estimator that shows real installed ranges.</p>
{ticks(["$89 diagnostic, waived with any repair", "Arrival windows until 8 pm, seven days a week", "Good, better and best installed prices before anyone visits", "Comfort Club: two tune-ups a year and 15% off repairs"])}
<div class="actions"><a class="btn" href="~/residential/book.html">{ico("calendar-check")}Book service</a><a class="btn btn-ghost" href="~/residential/index.html">Home services</a></div></div></article>
<article class="dv">{photo("roof-equipment", "Long row of rooftop HVAC equipment on a commercial building under a blue sky", "ar-169", "(max-width: 860px) 100vw, 50vw")}<span class="tag">{ico("building-2")}Commercial</span>
<div class="dv-b"><h3>Service agreements, 24/7 response and design-build</h3><p class="lead">Rooftop units, chillers, boilers, VRF, refrigeration and controls for facility teams. ASHRAE 180 maintenance, reports with readings and photos, and engineered replacements with our in-house PEs.</p>
{ticks(["Priority 1 on site within 2 hours, 24/7", "38,000 tons of equipment under agreement", "Open BACnet and Niagara 4 controls", "Tenant finish-out and replacements to $4M"])}
<div class="actions"><a class="btn btn-navy" href="~/commercial/request.html">{ico("siren")}Request service</a><a class="btn btn-ghost" href="~/commercial/index.html">Commercial services</a></div></div></article>
</div></div></section>'''

    prom = f'''<section class="band band-navy on-dark"><div class="wrap">
{sh("Written into every visit", "Four promises we put in writing", "They’re printed on every invoice and every agreement. If we miss one, you don’t have to ask.")}
{promises()}
</div></section>'''

    climate = f'''<section class="band"><div class="wrap split">
<div>{sh("Built for North Texas", "Systems here work harder than almost anywhere in the country", "Dallas–Fort Worth gets about 100 days a year at 90°F or hotter, with attics that pass 140°F. Then a winter storm can drop it into the teens. Equipment sized by the square-foot rule of thumb fails both ways.")}
<div class="g2 mt" style="gap:12px">
<div class="card"><h3>We size by the room, not the rule</h3><p>ACCA Manual J load calculations for every replacement, using the 100°F DFW cooling design day and a 23°F heating design low.</p></div>
<div class="card"><h3>We fix the attic, too</h3><p>Duct leakage and insulation in a 140°F attic can cost a ton of capacity. We test, seal and insulate to R-8.</p></div>
</div></div>
<div class="clim"><div class="climate">
<div><b class="r">100°F</b><span>Cooling design day at DFW Airport (0.4% design)</span></div>
<div><b class="f">23°F</b><span>Heating design low (99.6% design)</span></div>
<div><b>140°F</b><span>Typical July attic, where most DFW ducts run</span></div>
<div><b>~100</b><span>Days a year at 90°F or hotter</span></div>
</div>{photo("dallas-sunset", "Dallas skyline at sunset in summer haze", "ar-169", "(max-width: 900px) 100vw, 45vw", cls="flush")}</div>
</div></section>'''

    svc_cards = ''.join(card(ic, t, d, h) for h, ic, t, d in RES_SERVICES[:6])
    services = f'''<section class="band band-mist"><div class="wrap">
<div class="sh-row">{sh("Home services", "Everything that heats, cools and cleans the air in your house")}<a class="btn btn-ghost" href="~/residential/index.html">All home services {ico("arrow-right")}</a></div>
<div class="g3">{svc_cards}</div></div></section>'''

    com_items = ''.join(f'<a class="card card-a" href="~/{h}"><span class="ico-b">{ico(ic)}</span><h3>{t}</h3><p>{d}</p><span class="link">Learn more{ico("arrow-right")}</span></a>' for h, ic, t, d in (COM_SERVICES[:3] + COM_SYSTEMS[:2] + COM_SERVICES[5:6]))
    commercial = f'''<section class="band band-night on-dark"><div class="wrap">
<div class="sh-row">{sh("Commercial", "For facility teams who need readings, not reassurances", "Every visit ends with a report: equipment tag, readings, photos, deficiencies ranked by priority, and a price for each fix.")}<a class="btn btn-white" href="~/commercial/index.html">Commercial services {ico("arrow-right")}</a></div>
{stats([("640", "Commercial sites under agreement"), ("38,000", "Tons of cooling maintained"), ("2 hr", "Priority 1 response, 24/7"), ("0.71", "Experience modification rate (EMR)")])}
<div class="g3 mt-l">{com_items}</div></div></section>'''

    est = f'''<section class="band"><div class="wrap split">
{photo("home-lawn", "Brick two-story home with a wide front lawn", "ar-43", "(max-width: 900px) 100vw, 50vw")}
<div>{sh("Replacing a system?", "See what a new system costs before anyone comes out", "Our estimator uses your home’s size, age and the system you want to give installed DFW prices for good, better and best equipment, with monthly payments. Then we confirm it with a free in-home visit and a room-by-room load calculation.")}
{table(["Tier", "Typical 3-ton system", "Efficiency"], [("Good", ("$8,400–$9,800", "p"), "14.3–15.2 SEER2"), ("Better", ("$10,900–$12,700", "p"), "16–17.5 SEER2"), ("Best", ("$14,600–$17,200", "p"), "19–22 SEER2")], caption="Typical installed prices")}
<p class="small muted mt-s">Air conditioner with gas furnace, installed with permit, new pad, line-set flush and thermostat. Sample prices for a concept site.</p>
<div class="actions mt"><a class="btn" href="~/residential/replacement.html">{ico("calculator")}Open the estimator</a><a class="btn btn-ghost" href="~/residential/financing.html">Financing from $105/mo</a></div></div>
</div></section>'''

    revs = ''.join(review(*r[:4]) for r in (REVIEWS[0], REVIEWS[2], REVIEWS[1]))
    reviews = f'''<section class="band band-mist"><div class="wrap">
<div class="sh-row"><div class="rating"><b>4.9</b><div><div class="stars" style="color:#E8A200;font-size:20px;letter-spacing:2px">★★★★★</div><p class="muted">6,800 reviews from Google and our follow-up surveys</p></div></div><a class="btn btn-ghost" href="~/residential/reviews.html">Read the reviews {ico("arrow-right")}</a></div>
<div class="g3">{revs}</div></div></section>'''

    nums = f'''<section class="band"><div class="wrap">
{sh("Since 1987", "A Garland family business that grew one truck at a time", "Ray Conlee started with one van and a phone in his garage. Today his son Marcus runs a company of 180 people, and the phone is still answered by a person, at any hour.")}
{stats([("1987", "Founded in Garland"), ("180", "People on payroll, no subcontracted techs"), ("112", "Field technicians"), ("14,200", "Comfort Club members"), ("94%", "Repairs finished on the first visit")])}
</div></section>'''

    area = f'''<section class="band band-mist"><div class="wrap split">
<div>{sh("Service area", "Three service centers, so the closest truck is the one that comes", "Garland covers Dallas and the east side, Fort Worth covers Tarrant County, and Frisco covers Collin and Denton. Check your ZIP.")}
<form class="zipr" data-zipcheck action="#" novalidate><label class="sr" for="zc">ZIP code</label><input class="inp" id="zc" name="zip" inputmode="numeric" maxlength="5" placeholder="Enter your ZIP" autocomplete="postal-code"><button class="btn btn-navy" type="submit">Check</button></form>
<p class="zip-msg" aria-live="polite" style="margin-top:10px"></p>
<p class="mt"><a class="link" href="~/residential/service-area.html">See every city we cover {ico("arrow-right")}</a></p></div>
{D.map_fig()}
</div></section>'''

    careers = f'''<section class="band"><div class="wrap split flip">
{photo("worker-helmet", "Smiling technician in a hard hat on a job site", "ar-43", "(max-width: 900px) 100vw, 50vw")}
<div>{sh("Careers", "Technicians stay here for decades. Ask them why.", "Take-home trucks, paid training through Conlee Academy, real overtime pay and a dispatch board that sends you home at a reasonable hour. Average tenure on our service team is 9 years.")}
<div class="actions"><a class="btn btn-navy" href="~/careers.html">See open roles</a><a class="link" href="~/careers.html#academy">Conlee Academy for apprentices {ico("arrow-right")}</a></div></div>
</div></section>'''

    body = hero + divs + prom + climate + services + commercial + est + reviews + nums + area + careers + cta_res('Need a technician today, or a partner for your buildings?', 'Homeowners can book online in two minutes. Facility teams can reach the commercial service desk at any hour.')
    add('index.html', 'Conlee HVAC | Heating, air conditioning and refrigeration in Dallas–Fort Worth',
        'Conlee HVAC repairs, maintains and installs heating and air conditioning for homes and commercial buildings across Dallas–Fort Worth. Book online, see published prices, 24/7 service.', body, cls='home')


home()


# ------------------------------------------------------------------ about
def about():
    people = [
        ('MC', 'Marcus Conlee', 'President and CEO', 'Joined his father’s company as an installer’s helper in 1996. Still rides along with a technician every Friday.'),
        ('TV', 'Teresa Vasquez', 'Vice President, Residential', 'Runs service, installation and the Comfort Club. Former dispatcher who rebuilt our scheduling around arrival windows.'),
        ('GH', 'Grant Holloway, PE', 'Vice President, Commercial', 'Mechanical engineer licensed in Texas. Leads design-build, central plants and the commercial service desk.'),
        ('KB', 'Keisha Brandt', 'Director of Commercial Service', 'Twenty years on chillers and rooftop units. Owns response times and the quarterly reports clients see.'),
        ('SO', 'Samuel Okafor', 'Controls and Energy Manager', 'Niagara 4 certified. Leads controls migrations, analytics and retro-commissioning.'),
        ('LT', 'Linda Tran, CPA', 'Chief Financial Officer', 'Keeps pricing published and honest, and runs the financing and rebate programs.'),
        ('JW', 'Jake Whitley', 'Director of Safety and Training', 'Runs Conlee Academy and the safety program behind our 0.71 EMR.'),
        ('PR', 'Priya Raman', 'Director of Customer Care', 'Leads the 24/7 call center and dispatch team of 26.'),
    ]
    ppl = ''.join(f'<div class="person"><span class="av" aria-hidden="true">{a}</span><div><b>{n}</b><span>{t}</span><p>{d}</p></div></div>' for a, n, t, d in people)
    tl = [
        ('1987', 'Ray Conlee opens Conlee Heating & Air in his Garland garage with one van and a pager.'),
        ('1994', 'First commercial maintenance agreement, for a Richardson office park. They are still a client.'),
        ('2003', 'Moves into the current Garland headquarters, warehouse and training lab.'),
        ('2011', 'Commercial division formed with chiller and controls service. Comfort Club passes 3,000 members.'),
        ('2016', 'Fort Worth service center opens to serve Tarrant County.'),
        ('2021', 'Winter Storm Uri: 1,900 no-heat calls answered in nine days, with every technician on the board.'),
        ('2022', 'Frisco service center opens. Conlee Academy launches with its first 14 apprentices.'),
        ('2025', 'Every technician trained and certified on A2L refrigerants ahead of the equipment transition.'),
        ('2026', '180 people, 14,200 Comfort Club members and 640 commercial sites under agreement.'),
    ]
    tll = ''.join(f'<li><b>{y}</b><p>{t}</p></li>' for y, t in tl)
    locs = [('Garland', 'Headquarters, training lab and main warehouse. Serves Dallas County, Rockwall and the east side.'),
            ('Fort Worth', 'Serves Tarrant, Parker and Johnson counties. Commercial refrigeration shop.'),
            ('Frisco', 'Serves Collin and Denton counties, the fastest-growing part of our area.')]
    loc = ''.join(f'<div class="loc">{ico("map-pin")}<b>{c}, Texas</b><span>{d}</span></div>' for c, d in locs)
    body = page_hero([('index.html', 'Home'), (None, 'About')], 'About Conlee HVAC', 'A family company that answers the phone at 2 am', 'Founded in Garland in 1987, Conlee HVAC now has 180 people, three service centers and two divisions. We still publish our prices, still put them in writing, and still send our own technicians on every call.',
                     media=img('crew-truck', 'Smiling Conlee technician standing beside a work truck', '(max-width: 900px) 100vw, 45vw', eager=True))
    body += f'''<section class="band"><div class="wrap">{stats([("1987", "Founded in Garland, Texas"), ("180", "Employees, no subcontracted technicians"), ("96", "Service vehicles"), ("6,800", "Reviews, averaging 4.9"), ("38,000", "Commercial tons under agreement")])}</div></section>
<section class="band band-mist"><div class="wrap split top">
<div>{sh("What we believe", "Plain prices, real readings, and the same technician next time")}
<div class="stack"><p>Most of our customers found us because a neighbor was surprised by an honest answer: a capacitor instead of a new system, a smaller unit instead of a bigger one, a duct repair instead of a second system.</p><p>That’s policy, not luck. Our technicians are paid hourly with quality bonuses, not commissions on repairs. Our replacement prices are published. Every tune-up and commercial visit ends with recorded readings, so you can see the system’s condition for yourself.</p><p>We are one of the few DFW contractors that still employs every technician directly. No subcontracted installers, no day labor on your roof.</p></div></div>
<div class="g2" style="gap:14px">
{card("receipt", "Published prices", "Our repair price guide and replacement ranges are online, and every job is quoted in writing before work starts.")}
{card("gauge", "Readings, not opinions", "Superheat, subcooling, static pressure and temperature split are recorded on every visit and shared with you.")}
{card("user-check", "Our own people", "Background-checked, drug-tested employees in marked trucks, with a photo sent before they arrive.")}
{card("graduation-cap", "Trained in-house", "Conlee Academy runs 120 hours of paid training a year for every technician.")}
</div></div></section>
<section class="band"><div class="wrap split top">
<div>{sh("Our story", "From one van to three service centers")}{photo("fleet-night", "Row of white service vans with red graphics parked at night", "ar-43", "(max-width: 900px) 100vw, 45vw")}</div>
<ol class="tl">{tll}</ol></div></section>
<section class="band band-mist"><div class="wrap">{sh("Leadership", "The people accountable for every visit")}<div class="people">{ppl}</div></div></section>
<section class="band"><div class="wrap">{sh("Where we work", "Three service centers across the Metroplex")}<div class="g3">{loc}</div>
<div class="note mt">{ico("info")}<p><strong>Community:</strong> every summer our Beat the Heat program repairs or replaces cooling for seniors and families referred by local nonprofits, at no cost to them. Last year that was 63 homes.</p></div></div></section>
<section class="band band-navy on-dark"><div class="wrap">{sh("Credentials", "Licensed, certified and insured")}
<div class="creds" style="background:transparent;border-color:rgba(255,255,255,.16)">
<div style="border-color:rgba(255,255,255,.1)"><b style="color:#fff">TDLR ACR contractor</b><span style="color:#C6D3E6">License {LIC}, Class A, unlimited tonnage</span></div>
<div style="border-color:rgba(255,255,255,.1)"><b style="color:#fff">EPA Section 608</b><span style="color:#C6D3E6">Universal certification for every technician</span></div>
<div style="border-color:rgba(255,255,255,.1)"><b style="color:#fff">Texas PEs on staff</b><span style="color:#C6D3E6">Two licensed mechanical engineers for design-build</span></div>
<div style="border-color:rgba(255,255,255,.1)"><b style="color:#fff">Insurance</b><span style="color:#C6D3E6">$2M general liability, $10M umbrella, workers’ compensation</span></div>
</div></div></section>''' + cta_res()
    add('about.html', 'About us', 'Conlee HVAC is a family-owned heating and air company founded in Garland, Texas in 1987, with 180 employees and service centers in Garland, Fort Worth and Frisco.', body)


about()


# ------------------------------------------------------------------ careers
def careers():
    roles = [
        ('res', 'Residential Service Technician', 'Garland · Fort Worth · Frisco', '$28–$42 an hour', '3+ years diagnosing residential split systems and furnaces. TDLR technician registration; we pay for certification.'),
        ('res', 'Installation Lead', 'Garland · Frisco', '$27–$38 an hour', 'Lead a two-person crew on change-outs: brazing, nitrogen purge, evacuation to 500 microns, startup and commissioning.'),
        ('com', 'Commercial Service Technician, RTU and VRF', 'Garland · Fort Worth', '$34–$48 an hour', 'Packaged units to 50 tons and VRF systems. Comfortable on roofs, reading schematics and writing clear reports.'),
        ('com', 'Chiller Technician', 'Garland', '$42–$56 an hour', 'Centrifugal, screw and scroll chillers: teardown inspections, tube cleaning, oil analysis and controls.'),
        ('com', 'Controls Technician', 'Garland', '$36–$52 an hour', 'Niagara 4 and BACnet: programming, graphics, commissioning and troubleshooting MS/TP networks.'),
        ('com', 'Refrigeration Technician', 'Fort Worth', '$33–$46 an hour', 'Walk-ins, reach-ins, ice machines and small racks for restaurants and grocery.'),
        ('office', 'Customer Care and Dispatch', 'Garland', '$20–$25 an hour', 'Answer calls, book arrival windows and route technicians. Evening and weekend shifts available.'),
        ('office', 'Comfort Advisor', 'Garland · Frisco', '$85K–$160K a year with commission', 'Meet homeowners about replacements. Leads come to you; no cold calls, and we publish our prices.'),
        ('academy', 'Apprentice, Conlee Academy', 'All service centers', '$19–$23 an hour, paid training', 'No experience needed. Twelve weeks of paid classroom and lab training, then a mentor technician.'),
    ]
    tag = {'res': 'Home services', 'com': 'Commercial', 'office': 'Office', 'academy': 'Apprentice'}
    rows = ''.join(f'<article class="card" data-cat="{c}"><span class="tag">{tag[c]}</span><h3>{t}</h3><p class="job-m"><span>{ico("map-pin")}{l}</span><strong>{p}</strong></p><p>{d}</p><a class="link" href="#apply" data-role="{esc(t)}">Apply for this role {ico("arrow-right")}</a></article>' for c, t, l, p, d in roles)
    opts = [(t, t) for _, t, *_ in roles]
    body = page_hero([('index.html', 'Home'), (None, 'Careers')], 'Careers at Conlee', 'Do the best work of your career, and get home for dinner', 'We hire technicians, controls specialists, dispatchers and apprentices across Dallas–Fort Worth. Every one is an employee with full benefits, a take-home truck where the job needs one, and paid training every year.',
                     actions=f'<a class="btn btn-lg" href="#roles">See open roles</a><a class="btn btn-ghost btn-lg" href="#academy">Start as an apprentice</a>',
                     media=img('crew-smile', 'Smiling technician in work overalls with an ID badge', '(max-width: 900px) 100vw, 45vw', eager=True))
    body += f'''<section class="band"><div class="wrap">{sh("Why technicians stay", "The things people ask about in interviews")}
<div class="g4">
{card("truck", "Take-home trucks", "Stocked, clean, under five years old, with a gas card. Field roles go straight from home to the first call.")}
{card("badge-dollar-sign", "Real pay, posted", "Hourly pay with overtime after 40, on-call pay, and quality bonuses. No commission on repairs.")}
{card("heart-pulse", "Benefits from day one", "We pay 85% of health premiums for you and 60% for family. Dental, vision, and a 4% 401(k) match.")}
{card("graduation-cap", "120 hours of training a year", "Paid, in our Garland lab. We cover EPA, TDLR, manufacturer and Niagara certifications.")}
{card("clock", "Sane schedules", "On-call is rotated and paid. The dispatch board is built to get you home, not to squeeze one more call.")}
{card("wrench", "Tools and gear", "$600 a year for tools, plus company-provided meters, recovery machines and safety gear.")}
{card("trending-up", "A path up", "Apprentice to technician to lead to trainer or supervisor. 70% of our supervisors started in the field here.")}
{card("smile", "People who answer", "Average service tenure is nine years. You will know your dispatcher by name.")}
</div></div></section>
<section class="band band-mist" id="roles"><div class="wrap">
<div class="sh-row">{sh("Open roles", "Positions open now")}<div class="filters" data-filter="#roles .card" role="group" aria-label="Filter roles"><button type="button" data-v="all">All</button><button type="button" data-v="res">Home services</button><button type="button" data-v="com">Commercial</button><button type="button" data-v="office">Office</button><button type="button" data-v="academy">Apprentice</button></div></div>
<div class="g3">{rows}</div></div></section>
<section class="band band-navy on-dark" id="academy"><div class="wrap split">
<div>{sh("Conlee Academy", "Get paid to learn the trade", "Twelve weeks of classroom and hands-on lab training in Garland, then a year riding with a mentor technician. No experience required, just reliability and a good driving record.")}
{ticks(["Paid from your first day: $19–$23 an hour", "EPA 608 Universal and TDLR registration, paid for", "Tools, uniforms and boots provided", "A raise at every certification milestone", "Classes start in January, May and September"])}</div>
{flow([("Weeks 1–4", "Electrical and safety", "Meters, circuits, capacitors and motors, plus OSHA 10."), ("Weeks 5–8", "Refrigeration", "The refrigeration cycle, brazing, recovery and evacuation."), ("Weeks 9–12", "Airflow and heating", "Gas furnaces, heat pumps, static pressure and customer care."), ("Year one", "Mentor ride-along", "Paired with a senior technician, then your own truck.")])}
</div></section>
<section class="band" id="apply"><div class="wrap split top">
<div>{sh("Apply", "Tell us about yourself", "It takes about three minutes. A recruiter calls within two business days, and you can talk to a technician in the role before you decide.")}
<div class="note">{ico("info")}<p><strong>No résumé?</strong> No problem. Tell us about your experience in the box, or call our recruiting line at <a href="tel:{TEL_OFF[1]}">{TEL_OFF[0]}</a>.</p></div></div>
<div class="panel"><form class="form" data-form action="~/forms/submit.php" method="post" enctype="multipart/form-data" novalidate data-ok-head="Thanks. Your application is in." data-ok="A recruiter will call you within two business days.">
{hidden_bits("careers")}
<div class="fgrid">
{select("role", "Role", opts, full=True)}
{field("name", "Full name", auto="name")}
{field("phone", "Mobile phone", "tel", auto="tel")}
{field("email", "Email", "email", auto="email", full=True)}
{select("experience", "HVAC experience", [("none", "None yet"), ("1-3", "1–3 years"), ("3-7", "3–7 years"), ("7+", "7 years or more")])}
{select("location", "Preferred service center", [("garland", "Garland"), ("fortworth", "Fort Worth"), ("frisco", "Frisco"), ("any", "Any")])}
{field("about", "Tell us about your experience", "textarea", opt=True, full=True, ph="Certifications, equipment you’ve worked on, what you’re looking for")}
{drop("resume", "Résumé", "PDF or Word, up to 8 MB.")}
{consent("I agree to be contacted about my application by phone, text or email.")}
</div>
<button class="btn btn-lg" type="submit">Send application {ico("send")}</button>
<div class="form-msg" role="status" aria-live="polite"></div>
</form></div></div></section>''' + cta('Questions about a role?', 'Call our recruiting line and talk to a person, or visit any service center on a weekday morning.', f'<a class="btn btn-white btn-lg" href="tel:{TEL_OFF[1]}">{ico("phone")}{TEL_OFF[0]}</a>', navy=True)
    add('careers.html', 'Careers', 'HVAC technician, controls, refrigeration, dispatch and apprentice jobs at Conlee HVAC in Dallas–Fort Worth. Posted pay, full benefits, take-home trucks and paid training.', body)


careers()


# ------------------------------------------------------------------ contact
def contact():
    body = page_hero([('index.html', 'Home'), (None, 'Contact')], 'Contact', 'A person answers, day or night', 'For anything urgent, call. For everything else, send a note and the right team gets back to you the same business day.')
    body += f'''<section class="band"><div class="wrap">
<div class="g3">
<div class="card"><span class="ico-b">{ico("house")}</span><h3>Home service, 24/7</h3><p>Repairs, tune-ups, replacement estimates and Comfort Club.</p><p><a class="tel" style="font-size:24px;color:var(--navy)" href="tel:{TEL_RES[1]}">{TEL_RES[0]}</a></p><a class="btn btn-sm" href="~/residential/book.html">Book online</a></div>
<div class="card"><span class="ico-b">{ico("building-2")}</span><h3>Commercial service desk, 24/7</h3><p>Service calls, maintenance agreements, proposals and bids.</p><p><a class="tel" style="font-size:24px;color:var(--navy)" href="tel:{TEL_COM[1]}">{TEL_COM[0]}</a></p><a class="btn btn-navy btn-sm" href="~/commercial/request.html">Request service</a></div>
<div class="card"><span class="ico-b">{ico("briefcase")}</span><h3>Office, billing and careers</h3><p>Weekdays 7 am–6 pm. Billing questions, vendor setup and recruiting.</p><p><a class="tel" style="font-size:24px;color:var(--navy)" href="tel:{TEL_OFF[1]}">{TEL_OFF[0]}</a></p><a class="btn btn-ghost btn-sm" href="~/careers.html">Careers</a></div>
</div></div></section>
<section class="band band-mist"><div class="wrap split top">
<div>{sh("Send a message", "We reply the same business day")}
<div class="stack">
<div class="loc">{ico("map-pin")}<b>Garland, Texas</b><span>Headquarters, training lab and warehouse</span></div>
<div class="loc">{ico("map-pin")}<b>Fort Worth, Texas</b><span>Tarrant County service center and refrigeration shop</span></div>
<div class="loc">{ico("map-pin")}<b>Frisco, Texas</b><span>Collin and Denton county service center</span></div>
<p class="small muted">Service centers are dispatch and warehouse sites. Showroom visits by appointment.</p>
</div></div>
<div class="panel"><form class="form" data-form action="~/forms/submit.php" method="post" novalidate data-ok-head="Thanks. Your message is in." data-ok="The right team will reply the same business day.">
{hidden_bits("contact")}
<div class="fgrid">
{select("topic", "What is this about?", [("home", "Home service question"), ("estimate", "New system estimate"), ("club", "Comfort Club membership"), ("commercial", "Commercial service or proposal"), ("billing", "Billing"), ("vendor", "Vendor or partnership"), ("other", "Something else")], full=True)}
{field("name", "Name", auto="name")}
{field("phone", "Phone", "tel", auto="tel")}
{field("email", "Email", "email", auto="email", full=True)}
{field("zip", "ZIP code", attrs='inputmode="numeric" maxlength="5" pattern="[0-9]{5}" title="Enter a 5-digit ZIP code." data-zip="cz-out"', opt=True)}
<p class="zip-msg" id="cz-out" aria-live="polite" style="align-self:end"></p>
{field("message", "Message", "textarea", full=True, attrs='minlength="10"')}
{consent()}
</div>
<button class="btn btn-lg" type="submit">Send message {ico("send")}</button>
<div class="form-msg" role="status" aria-live="polite"></div>
</form></div></div></section>
<section class="band"><div class="wrap">{faq([
        ("Do you charge extra for nights and weekends?", "Standard windows run 7 days a week until 8 pm at no extra charge. Calls after 8 pm, on Sundays before 11 am and on holidays carry a $189 after-hours visit fee instead of the $89 diagnostic. Comfort Club members pay $89 at any hour."),
        ("Which areas do you serve?", "Dallas, Tarrant, Collin, Denton and Rockwall counties in full, plus parts of Ellis, Johnson, Kaufman and Parker counties. <a href='~/residential/service-area.html'>Check your ZIP</a>."),
        ("Can I text you?", f"Yes. Text {TEL_RES[0]} and a customer care specialist answers from 7 am to 10 pm. For emergencies after that, call."),
        ("How do I pay?", "Card, check, ACH or financing, on site when the work is done. Commercial clients are invoiced against a PO with net-30 terms."),
    ], h="Common questions")}</div></section>'''
    add('contact.html', 'Contact', 'Contact Conlee HVAC: 24/7 home service, the 24/7 commercial service desk, and our office in Garland, Texas.', body)


contact()


# ------------------------------------------------------------------ brand guide
def brand():
    sw = [('Navy', '#0B2545', 'Primary brand colour. Headers, footers, dark bands.', '15.0 : 1 on white'),
          ('Deep navy', '#071A33', 'Dark sections, diagrams.', '17.3 : 1 on white'),
          ('Interactive blue', '#1A4C8F', 'Links and focus.', '8.4 : 1 on white'),
          ('Signal red', '#CC1F2D', 'The one key action, heat, emergencies.', '5.5 : 1 on white'),
          ('Hover red', '#A3141F', 'Pressed and hover state of red buttons.', '7.6 : 1 on white'),
          ('Light red', '#FF8A93', 'Small accents on navy only.', '6.9 : 1 on navy'),
          ('Ink', '#0D1B2E', 'Body text.', '17.6 : 1 on white'),
          ('Slate', '#5B6B83', 'Secondary text.', '5.4 : 1 on white'),
          ('Mist', '#F3F6FA', 'Alternating band background.', ''),
          ('Frost', '#3D8FD9', 'Supply air in diagrams only.', '')]
    swh = ''.join(f'<div><i style="background:{h}{";border-bottom:1px solid var(--line)" if h in ("#F3F6FA",) else ""}"></i><p><b>{n}</b><code>{h}</code><br>{u}{"<br><code>" + c + "</code>" if c else ""}</p></div>' for n, h, u, c in sw)
    body = page_hero([('index.html', 'Home'), (None, 'Brand guide')], 'Brand guide', 'The Conlee HVAC identity, and how to use it', 'Logo, colour, type and voice for everyone who makes something with our name on it: trucks, uniforms, proposals, web pages and the side of a rooftop unit.')
    body += f'''{subnav([("logo", "Logo"), ("colour", "Colour"), ("type", "Type"), ("ui", "Components"), ("voice", "Voice"), ("photo", "Photography")])}
<section class="band" id="logo"><div class="wrap">{sh("Logo", "A gauge needle inside a C", "The mark is a pressure-gauge dial drawn as a C, with the needle in signal red. The wordmark is Archivo set wide and heavy, with HVAC on a red data-plate tag.")}
<div class="g2">
<div class="card" style="align-items:center;justify-content:center;min-height:220px">{logo_svg("logo", "Conlee HVAC logo")}</div>
<div class="card" style="background:var(--navy);align-items:center;justify-content:center;min-height:220px">{logo_svg("logo inv", "Conlee HVAC logo, reversed")}</div>
<div class="card" style="align-items:center;justify-content:center;min-height:180px;flex-direction:row;gap:28px"><svg viewBox="0 0 44 44" style="width:88px;height:88px;--l1:#0B2545;--l2:#CC1F2D;--l5:#fff" role="img" aria-label="Conlee mark"><use href="#mark"/></svg><img src="~/assets/brand/favicon.svg" width="64" height="64" alt="Conlee favicon"><img src="~/assets/brand/favicon.svg" width="32" height="32" alt="" ><img src="~/assets/brand/favicon.svg" width="16" height="16" alt=""></div>
<div class="card"><h3>Rules</h3>{ticks(["Clear space on all sides equal to the height of the H in HVAC.", "Minimum width 120 px on screen, 30 mm in print. Below that, use the mark alone.", "Navy on white or white on navy. On photos, place it on a solid navy panel.", "Never recolour the needle, stretch the wordmark or set HVAC without its tag."])}
<div class="actions"><a class="btn btn-sm btn-ghost" href="~/assets/brand/logo.svg" download>{ico("download")}Logo SVG</a><a class="btn btn-sm btn-ghost" href="~/assets/brand/logo-reverse.svg" download>{ico("download")}Reverse SVG</a><a class="btn btn-sm btn-ghost" href="~/assets/brand/mark.svg" download>{ico("download")}Mark SVG</a></div></div>
</div></div></section>
<section class="band band-mist" id="colour"><div class="wrap">{sh("Colour", "Navy enamel and signal red", "White and navy do the work. Red is reserved for the single most important action on a screen, for heat, and for emergencies, so it keeps its meaning.")}
<div class="sw">{swh}</div></div></section>
<section class="band" id="type"><div class="wrap">{sh("Type", "One family, three voices")}
<div class="g3">
<div class="card"><p class="muted small">Headlines: Archivo, 820 weight, 112–115% width</p><p style="font-size:44px;font-weight:820;font-stretch:114%;line-height:1;color:var(--navy);letter-spacing:-.02em">Cool by six</p></div>
<div class="card"><p class="muted small">Reading: Archivo, 400 weight, 17 px / 1.6</p><p>Your technician checks refrigerant charge by superheat and subcooling, not by feel, and writes the readings on your invoice.</p></div>
<div class="card"><p class="muted small">Data: JetBrains Mono, 500</p><p class="mono" style="font-size:16px;color:var(--navy)">SH 11°F · SC 9°F · TESP 0.62 in. w.c.</p></div>
</div></div></section>
<section class="band band-mist" id="ui"><div class="wrap">{sh("Components", "Buttons, tags and notes")}
<div class="card"><div class="actions"><a class="btn" href="#ui">Book service</a><a class="btn btn-navy" href="#ui">Request service</a><a class="btn btn-ghost" href="#ui">Secondary</a><a class="link" href="#ui">Text link {ico("arrow-right")}</a></div>
<div class="chips mt"><span class="tag">Home services</span><span class="tag red">Emergency</span><span class="tag ok">On time</span></div>
<div class="note mt">{ico("info")}<p><strong>Notes</strong> explain something important without alarm. Warnings use amber; red is kept for emergencies.</p></div></div></div></section>
<section class="band" id="voice"><div class="wrap">{sh("Voice", "Warm for homeowners, exact for facility managers", "We sound like a senior technician you trust: plain words, real numbers, no hype.")}
{table(["Instead of", "We write"], [("Our expert techs provide top-notch service!", "Your technician records superheat and subcooling and shows you the numbers."), ("Unbeatable prices!", "A capacitor replacement is $185 to $265, quoted before we start."), ("Industry-leading response times", "Priority 1 calls: technician on site within 2 hours, 24/7."), ("Don’t sweat it, we’ve got you covered!", "If we’re late for your window, we take $75 off.")], caption="Voice examples")}
</div></section>
<section class="band band-mist" id="photo"><div class="wrap split">
<div>{sh("Photography", "Real North Texas, in hard light", "Brick houses, flat roofs full of equipment, wide skies. People at work, not posing. Avoid stock smiles at thermostats, snowflakes, flames and cartoon mascots.")}
{ticks(["Homes: brick and stone two-stories, live oaks, bright summer light", "Commercial: rooftops, plant rooms and technicians mid-task", "Diagrams: navy field, white line, red for heat and frost blue for supply air"])}</div>
<div class="g2" style="gap:12px">{photo("home-brick-2", "Brick two-story house", "ar-43", "25vw")}{photo("roof-sky", "Rooftop equipment against a dark sky", "ar-43", "25vw")}{photo("tech-meter", "Technician reading a meter", "ar-43", "25vw")}{photo("reunion", "Reunion Tower in Dallas", "ar-43", "25vw")}</div>
</div></section>'''
    add('brand.html', 'Brand guide', 'The Conlee HVAC brand guide: logo, colour palette, typography, components, voice and photography direction.', body)


brand()


# ------------------------------------------------------------------ privacy
def privacy():
    secs = [
        ('What we collect', 'When you book, request service, apply for a job or send a message, we collect what you type: your name, phone, email, service address, and details about your system. If you attach photos or documents, we receive those too. We do not use advertising trackers or sell personal information.'),
        ('How we use it', 'To schedule and perform service, send arrival texts and invoices, answer questions, process job applications, and keep records the law requires, such as refrigerant handling logs and warranty registrations.'),
        ('Texts and calls', 'If you agree, we text appointment reminders, technician photos and arrival times. Reply STOP to opt out at any time; message and data rates may apply. We never share your number for marketing.'),
        ('Who we share it with', 'Only the companies that help us do the work: our scheduling and payment processors, equipment manufacturers for warranty registration, financing partners if you apply, and utilities when you ask us to file a rebate.'),
        ('How long we keep it', 'Service records for as long as you are a customer and seven years after, so warranty and equipment history stays available. Job applications for two years.'),
        ('Your choices', f'Ask us for a copy of your information, to correct it or to delete it by calling {TEL_OFF[0]}. Some records, such as invoices and refrigerant logs, we have to keep.'),
        ('Cookies', 'This site sets no tracking cookies. If you dismiss the concept-site notice, your browser remembers that for the session only.'),
    ]
    s = ''.join(f'<h2 style="font-size:24px;margin:36px 0 10px">{h}</h2><p>{t}</p>' for h, t in secs)
    body = page_hero([('index.html', 'Home'), (None, 'Privacy')], 'Privacy', 'How we handle your information', 'Plain-language privacy notice. Last updated December 2026.')
    body += f'<section class="band"><div class="wrap" style="max-width:780px">{s}<p class="note mt-l">{ico("info")}<span>This is sample policy text for a concept site and is not legal advice.</span></p></div></section>'
    add('privacy.html', 'Privacy', 'Conlee HVAC privacy notice: what we collect when you book or contact us, how we use it, and your choices.', body)


privacy()


def misc():
    body = f'''<section class="ph on-dark"><div class="ph-grid" aria-hidden="true"></div><div class="wrap ph-in solo"><div class="ph-t"><p class="kick">Error 404</p><h1>That page has gone missing</h1><p class="lead">The link may be old, or the page may have moved. Here are the places most people are looking for.</p>
<div class="actions"><a class="btn btn-lg" href="~/residential/book.html">{ico("calendar-check")}Book service</a><a class="btn btn-ghost btn-lg" href="~/index.html">Go to the home page</a></div></div></div></section>
<section class="band"><div class="wrap g3">{card("house", "Home services", "Repair, tune-ups and new systems.", "residential/index.html")}{card("building-2", "Commercial", "Service agreements and 24/7 response.", "commercial/index.html")}{card("receipt", "Price guide", "Published prices for common repairs.", "residential/pricing.html")}</div></section>'''
    add('404.html', 'Page not found', 'The page you were looking for could not be found.', body)
    body = f'''<section class="ph on-dark"><div class="ph-grid" aria-hidden="true"></div><div class="wrap ph-in solo"><div class="ph-t"><p class="kick">{ico("circle-check")}Request received</p><h1>Thank you. We’re on it.</h1><p class="lead">You’ll get a confirmation text in a few minutes, and a photo of your technician with a live ETA when they’re on the way.</p>
<div class="actions"><a class="btn btn-lg" href="~/index.html">Back to the home page</a><a class="btn btn-ghost btn-lg" href="tel:{TEL_RES[1]}">{ico("phone")}{TEL_RES[0]}</a></div></div></div></section>'''
    add('thank-you.html', 'Thank you', 'Your request has been received.', body)


misc()
