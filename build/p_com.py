from kit import *
from data import COM_QUOTES, PROJECTS
import diagrams as D
from p_company import req_card

PAGES = []


def add(path, title, desc, body):
    PAGES.append(dict(path=path, title=title, desc=desc, body=body, div='com'))


def C(*more):
    return [('index.html', 'Conlee HVAC'), ('commercial/index.html', 'Commercial')] + list(more)


SLA = [
    (('P1', 'p'), 'Emergency: equipment down affecting life safety, a data room, refrigeration product, a surgery suite or the whole building', ('2 hours, 24/7', 'p'), '1 h 38 m'),
    (('P2', 'p'), 'Urgent: a unit down, a zone out of temperature, alarms you can’t clear', ('Same day (8 hours)', 'p'), '4 h 52 m'),
    (('P3', 'p'), 'Routine: performance problems, noises, minor leaks', ('Next business day', 'p'), '21 h'),
    (('P4', 'p'), 'Planned: quotes, surveys, scheduled repairs and PM', ('Scheduled with you', 'p'), '—'),
]


def proj_card(p):
    cat, title, place, scope, specs, image, value = p
    tagname = {'office': 'Office', 'education': 'Education', 'healthcare': 'Healthcare', 'retail': 'Retail and grocery', 'data': 'Data and critical', 'industrial': 'Industrial', 'hospitality': 'Hospitality'}[cat]
    sp = ''.join(f'<span>{s}</span>' for s in specs)
    return (f'<article class="pcard" data-cat="{cat}"><div class="ph-img">{img(image, title, "(max-width: 720px) 100vw, (max-width: 1060px) 50vw, 33vw")}</div>'
            f'<div class="pcard-b"><span class="tag">{tagname}</span><h3>{title}</h3><p class="small muted">{place} · {value}</p><p>{scope}</p><div class="specs">{sp}</div></div></article>')


# ------------------------------------------------------------------ commercial home
def index():
    hero = f'''<section class="hero">
<div class="hero-bg">{img("roof-aerial", "Aerial view of rooftop units on a commercial roof", "100vw", eager=True, cls="is-on")}</div>
<div class="wrap hero-in"><div class="hero-t">
<p class="kick">{ico("siren")}Service desk answers 24/7: {TEL_COM[0]}</p>
<h1>Commercial HVAC service, maintenance and design-build in Dallas–Fort Worth</h1>
<p class="lead">Rooftop units, chillers, boilers, VRF, refrigeration and building controls, maintained to ASHRAE 180 and documented with readings, photos and prices. Priority 1 calls get a technician on site within two hours.</p>
<div class="proof"><span>{ico("building-2")}640 sites under agreement</span><span>{ico("gauge")}38,000 tons maintained</span><span>{ico("hard-hat")}EMR 0.71</span></div>
<div class="hero-alt">Budgeting next year? <a href="~/commercial/maintenance.html">Price a maintenance agreement</a></div>
</div>{req_card('biz', switch=False)}</div></section>'''
    svc = ''.join(card(ic, t, d, h) for h, ic, t, d in COM_SERVICES + COM_SYSTEMS)
    sla = table(['Priority', 'Definition', 'Response target', '2026 average'], SLA, caption='Response priorities')
    quotes = ''.join(f'<figure class="rev" style="margin:0"><blockquote class="quote" style="font-size:19px">{q}</blockquote><footer><span class="av" aria-hidden="true">{ico("building-2")}</span><span><b>{t}</b>{o}</span></footer></figure>' for q, t, o in COM_QUOTES)
    projs = ''.join(proj_card(p) for p in PROJECTS[:3])
    body = hero + f'''<section class="band"><div class="wrap">
{sh("Response", "Written response times, and how we actually did this year", "Every call is logged with the time it came in and the time a technician arrived. Agreement clients see their own numbers in Conlee Connect.")}
{sla}</div></section>
<section class="band band-mist"><div class="wrap">
<div class="sh-row">{sh("Capabilities", "One contractor for every system on the roof and in the plant room")}<a class="btn btn-ghost" href="~/commercial/request.html">{ico("siren")}Request service</a></div>
<div class="g5">{svc}</div></div></section>
<section class="band"><div class="wrap split">
<div>{sh("Planned maintenance", "ASHRAE 180 agreements, priced in the open", "Every agreement starts with a full equipment inventory and a task schedule built to ASHRAE/ACCA Standard 180, then reports each visit’s readings, deficiencies and prices.")}
{ticks(["Equipment inventory with tag, model, serial, age and condition", "Tasks and frequencies per Standard 180, adjusted to run-hours", "Deficiencies ranked by priority with a firm price for each", "Capital replacement plan updated every year"])}
<div class="actions mt"><a class="btn" href="~/commercial/maintenance.html">{ico("calculator")}Build an agreement estimate</a></div></div>
{photo("engineer-tablet", "Technician in a hard hat reviewing data on a tablet in a plant", "ar-43")}
</div></section>
<section class="band band-night on-dark"><div class="wrap">
{sh("Equipment", "What we service, by the numbers")}
{spec([("Packaged rooftop units", "3–150 tons, gas/electric and heat pump"), ("Air-cooled chillers", "Scroll and screw to 500 tons"), ("Water-cooled chillers", "Screw, centrifugal and magnetic-bearing to 1,500 tons"), ("Cooling towers", "Induced and forced draft, VFD fan drives"), ("Boilers", "Hydronic and low-pressure steam to 6,000 MBH"), ("VRF / VRV", "Heat pump and heat recovery, all major makers"), ("Air handlers and DOAS", "Constant and variable volume, energy recovery"), ("Critical cooling", "CRAC, CRAH, in-row, rear-door"), ("Refrigeration", "Walk-ins, reach-ins, ice machines, parallel racks"), ("Controls", "Niagara 4, BACnet IP and MS/TP, Modbus, legacy LonWorks")])}
<p class="mt" style="color:#C6D3E6">All major manufacturers, including Trane, Carrier, Daikin, York, Lennox, AAON, Mitsubishi Electric, LG and Copeland-based refrigeration systems.</p>
</div></section>
<section class="band"><div class="wrap">
<div class="sh-row">{sh("Projects", "Recent work")}<a class="btn btn-ghost" href="~/commercial/projects.html">All projects {ico("arrow-right")}</a></div>
<div class="g3">{projs}</div></div></section>
<section class="band band-mist"><div class="wrap">{sh("Clients", "From the facility teams we work for")}<div class="g3">{quotes}</div></div></section>
<section class="band"><div class="wrap split">
<div>{sh("Conlee Connect", "Every work order, reading and invoice in one place", "Agreement clients get a portal with live work-order status, technician tracking, equipment history, PM schedules, quotes to approve and invoices to pay.")}
<div class="actions"><a class="btn btn-navy" href="~/commercial/portal.html">{ico("monitor")}See the portal</a></div></div>
<div class="app" style="grid-template-columns:minmax(0,1fr)"><div class="app-main" style="min-height:0">
<div class="kpis k2"><div class="kpi"><span>Open work orders</span><b>3</b><small>1 in progress</small></div><div class="kpi"><span>PM completion</span><b>98%</b><small>Year to date</small></div><div class="kpi"><span>Avg P1 response</span><b>1:41</b><small>Target 2:00</small></div><div class="kpi"><span>Open quotes</span><b>2</b><small class="dn">$18,420</small></div></div>
<div class="kpi"><span>WO-48213 · RTU-07 high head pressure</span><b style="font-size:17px">Technician on site · Keisha B.</b><div class="track" aria-hidden="true"><i class="on"></i><i class="on"></i><i class="on"></i><i class="now"></i><i></i></div></div>
</div></div>
</div></section>
<section class="band band-mist"><div class="wrap">
{sh("Safety", "A safety record general contractors and owners check first")}
{stats([("0.71", "Experience modification rate (EMR)"), ("0.94", "Total recordable incident rate"), ("0", "Lost-time incidents, 2025"), ("100%", "Field leads with OSHA 30")])}
<p class="mt"><a class="link" href="~/commercial/safety.html">Safety program and prequalification documents {ico("arrow-right")}</a></p>
</div></section>''' + cta_com()
    add('commercial/index.html', 'Commercial HVAC service and maintenance', 'Commercial HVAC service, ASHRAE 180 maintenance agreements, 24/7 two-hour emergency response, controls and design-build for Dallas–Fort Worth buildings.', body)


index()


# ------------------------------------------------------------------ 24/7 service
def service():
    body = page_hero(C((None, '24/7 service')), '24/7 service and repair', 'A technician on site within two hours, any hour', 'One number, answered live, around the clock. We triage the call, dispatch the nearest qualified technician, and send you a report with the cause, the readings and the fix.',
                     actions=f'<a class="btn btn-lg" href="~/commercial/request.html">{ico("siren")}Request service</a><a class="btn btn-ghost btn-lg" href="tel:{TEL_COM[1]}">{ico("phone")}{TEL_COM[0]}</a>',
                     media=img('roof-worker', 'Technician working on rooftop equipment in sun', '(max-width: 900px) 100vw, 45vw', eager=True))
    body += f'''<section class="band"><div class="wrap">
{sh("Priorities", "How we triage every call")}
{table(["Priority", "Definition", "Response target", "2026 average"], SLA, caption="Priorities")}
</div></section>
<section class="band band-mist"><div class="wrap">
{sh("The call", "From phone call to service report")}
{flow([("0 min", "Live answer", "A dispatcher answers, average 22 seconds, and opens a work order against your site and equipment."), ("15 min", "Dispatch", "Nearest qualified technician assigned; you get their name, ETA and live tracking."), ("≤ 2 hours", "On site", "Check-in with your engineer or front desk; the technician reviews history before starting."), ("On site", "Diagnose and approve", "Cause, readings and a written price. Work above your NTE waits for your approval."), ("Within 24 h", "Report", "Cause, work done, readings, photos and any follow-up quotes, in your portal.")])}
</div></section>
<section class="band"><div class="wrap split top">
<div>{sh("Rates", "Published labor rates", "Agreement clients get 15% off labor and locked rates for the term. Every call is quoted in writing before repair work starts.")}</div>
{table(["Labor or charge", "Rate"], [("Standard, Mon–Fri 7 am–5 pm", ("$165 / hr", "p")), ("Overtime, evenings and Saturday", ("$235 / hr", "p")), ("Sunday and holidays", ("$295 / hr", "p")), ("Trip charge, per visit", ("$95", "p")), ("Refrigerant (R-410A), per lb", ("$110", "p")), ("Crane, lift and rental equipment", ("Cost + 10%", "p"))], caption="Labor rates")}
</div></section>
<section class="band band-navy on-dark"><div class="wrap split">
<div>{sh("On the truck", "Fixed on the first visit, 82% of the time", "Commercial service trucks carry about $28,000 of stock, restocked nightly from our Garland and Fort Worth warehouses.")}</div>
<div class="g2" style="gap:14px">
<div class="card"><h3>Parts</h3><p>Motors, capacitors, contactors, belts, filters, igniters, flame sensors, economizer actuators, BACnet controllers.</p></div>
<div class="card"><h3>Tools</h3><p>Digital manifolds, recovery machines, combustion and refrigerant analyzers, megohmmeters, thermal cameras.</p></div>
<div class="card"><h3>Refrigerants</h3><p>R-410A, R-454B, R-32, R-134a, R-404A and R-448A, tracked by cylinder for EPA records.</p></div>
<div class="card"><h3>Access</h3><p>Fall-protection kits, ladder systems and hot-work permits on every truck.</p></div>
</div></div></section>
<section class="band"><div class="wrap">{faq([
        ("Do you service equipment we don’t have an agreement for?", "Yes. Any commercial customer can call the desk. Agreement clients get priority dispatch and discounted rates."),
        ("How do you handle our NTE and PO?", "We record your NTE on the work order and get written approval before going over it. POs go on every invoice, and we can invoice through most facility platforms."),
        ("What do you need from us on an emergency call?", "Site address, the equipment affected if you know it, an on-site contact and access instructions: roof hatch, keys, badge or escort."),
        ("Do you work on chillers after hours?", "Yes. Chiller technicians are on call 24/7, and we can have temporary cooling on site the same day for critical loads."),
    ], h="Service desk questions")}</div></section>''' + cta_com()
    add('commercial/service.html', '24/7 commercial HVAC service', '24/7 commercial HVAC service and repair in Dallas–Fort Worth: two-hour Priority 1 response, published labor rates, live dispatch and a service report on every call.', body)


service()


# ------------------------------------------------------------------ planned maintenance
def maintenance():
    eq = [('rtu', 'Packaged rooftop unit'), ('split', 'Split system'), ('vrf', 'VRF outdoor unit'), ('ahu', 'Air handler'), ('chill_a', 'Air-cooled chiller'), ('chill_w', 'Water-cooled chiller'), ('tower', 'Cooling tower'), ('boiler', 'Boiler'), ('walkin', 'Walk-in cooler or freezer'), ('ice', 'Ice machine'), ('crac', 'CRAC / CRAH unit'), ('mau', 'Kitchen make-up air or exhaust fan')]
    eo = ''.join(f'<option value="{v}">{t}</option>' for v, t in eq)
    tpl = f'''<template><div class="pm-line">
<div class="field"><label data-for="t">Equipment</label><select data-id="t" name="type">{eo}</select></div>
<div class="field"><label data-for="q">Quantity</label><input data-id="q" name="qty" type="number" min="1" max="500" inputmode="numeric"></div>
<div class="field"><label data-for="s" data-unit>Size (tons)</label><input data-id="s" name="size" type="number" min="1" inputmode="decimal"></div>
<button type="button" class="x" aria-label="Remove this line">{ico("x")}</button></div></template>'''
    cover = ''.join(f'<label class="opt"><input type="radio" name="cover" value="{v}" data-label="{t}"{" checked" if v == "priority" else ""}><span><span><b>{t}</b><small>{s}</small></span></span></label>' for v, t, s in [('inspect', 'Inspect', 'PM visits, repairs at standard rates'), ('priority', 'Priority', 'PM plus 2-hour response and 15% off'), ('full', 'Full coverage', 'PM plus parts and labor covered')])
    builder = f'''<div class="est" data-pm id="builder">
<div class="est-in">
<div><p class="flabel">Equipment at your site</p><p class="hint">Add a line for each kind of equipment. Sizes in tons unless shown otherwise.</p></div>
<div data-lines style="display:grid;gap:10px"></div>{tpl}
<button type="button" class="btn btn-ghost btn-sm" data-add style="justify-self:start">{ico("plus")}Add equipment</button>
<div class="field"><label for="pm-sites">Number of similar sites</label><input id="pm-sites" name="sites" type="number" min="1" max="200" value="1" inputmode="numeric"></div>
<fieldset class="field" style="border:0;padding:0;margin:0"><legend class="flabel">Coverage</legend><div class="opts" style="grid-template-columns:repeat(auto-fill,minmax(170px,1fr));margin-top:8px">{cover}</div></fieldset>
</div>
<div class="est-out" aria-live="polite">
<h3>Budget estimate, per site</h3>
<div><div class="est-big" data-o="yr">$0</div><p class="est-sub">per year · <span data-o="mo">$0</span> a month</p></div>
<dl class="kv">
<div><span>Visits</span><b data-o="visits">4 per year</b></div>
<div><span>Equipment</span><b data-o="units">0</b></div>
<div><span>Response</span><b data-o="resp">2 hours, 24/7</b></div>
<div><span>Repairs</span><b data-o="repairs">15% off labor and parts</b></div>
</dl>
<div><h3 style="margin-bottom:8px">Typical tasks</h3><ul class="dash" data-o="tasks" style="font-size:14.5px;color:#D2DDEC"></ul></div>
<a class="btn btn-white btn-lg" href="~/commercial/request.html#pm" data-pm-send>{ico("send")}Get a firm proposal</a>
<p class="fine">Budgetary pricing for a concept site. A firm price follows a site survey and equipment inventory. Multi-site discounts apply from the second site.</p>
</div></div>'''
    tasks = [
        'Packaged rooftop units',
        ('Filters', 'Quarterly or by pressure drop', 'Belts and bearings', 'Quarterly'),
        ('Economizer operation and sensors', 'Semiannual', 'Condenser and evaporator coils', 'Annual clean, quarterly inspect'),
        ('Refrigerant circuit (superheat, subcooling)', 'Semiannual', 'Gas heat: combustion and safeties', 'Annual, before heating season'),
        'Chillers',
        ('Operating log review', 'Monthly', 'Oil and refrigerant analysis', 'Annual'),
        ('Condenser tube cleaning', 'Annual', 'Eddy-current tube testing', 'Every 3–5 years'),
        'Cooling towers',
        ('Basin, fill and drift eliminators', 'Quarterly', 'Fan drive, gearbox oil', 'Quarterly'),
        'Boilers',
        ('Combustion analysis and safeties', 'Semiannual', 'Low-water cutoff test', 'Per manufacturer, at least annual'),
    ]
    trows = []
    for t in tasks:
        if isinstance(t, str):
            trows.append(t)
        else:
            trows.append((t[0], t[1]))
            trows.append((t[2], t[3]))
    body = page_hero(C((None, 'Planned maintenance')), 'Planned maintenance', 'Maintenance agreements built to ASHRAE 180, priced before you call', 'Build a budget estimate for your equipment below. Every agreement includes a full inventory, a Standard 180 task schedule, and reports with readings, photos and priced deficiencies.',
                     meta=[('clipboard-check', 'ASHRAE/ACCA Standard 180'), ('gauge', 'Readings on every visit'), ('file-text', 'Annual capital plan')])
    body += f'''{subnav([("builder", "Agreement builder"), ("tiers", "Coverage"), ("std180", "Standard 180"), ("tasks", "Task schedule"), ("faq", "Questions")])}
<section class="band"><div class="wrap">{sh("Agreement builder", "Estimate an agreement for your site")}{builder}</div></section>
<section class="band band-mist" id="tiers"><div class="wrap">
{sh("Coverage", "Three levels of coverage")}
{table(["", "Inspect", "Priority", "Full coverage"], [
        ("Standard 180 PM visits", "✓", "✓", "✓"),
        ("Equipment inventory and condition report", "✓", "✓", "✓"),
        ("Filters and belts", "Billed or included", "Included", "Included"),
        ("Emergency response", "4 hours", "2 hours, 24/7", "2 hours, 24/7"),
        ("Repair labor", "Standard rates", "15% off, rates locked", "Included"),
        ("Repair parts", "Standard pricing", "15% off", "Included (excl. compressors over 15 yrs)"),
        ("Conlee Connect portal", "✓", "✓", "✓"),
        ("Typical budget", "1–1.5% of equipment value / yr", "1.5–2% / yr", "2.5–3.5% / yr")], caption="Coverage levels")}
</div></section>
<section class="band" id="std180"><div class="wrap split top">
<div>{sh("Standard 180", "What ASHRAE/ACCA Standard 180 actually requires", "Standard 180 sets the minimum for inspection and maintenance of HVAC in commercial buildings. It’s what we build every agreement on, and what your auditor or insurer may ask about.")}</div>
<div class="g2" style="gap:14px">
<div class="card"><h3>An inventory</h3><p>Every piece of equipment listed with its location, make, model, serial and the tasks that apply to it.</p></div>
<div class="card"><h3>Performance objectives</h3><p>What each system must do, such as hold space conditions or ventilation rates, so tasks have a purpose.</p></div>
<div class="card"><h3>Condition indicators</h3><p>Measurable signs of trouble, like pressure drop or approach temperature, that trigger action between visits.</p></div>
<div class="card"><h3>Documentation</h3><p>A record of each task, its findings and corrective actions. Ours is in the portal for the life of the agreement.</p></div>
</div></div></section>
<section class="band band-mist" id="tasks"><div class="wrap">
{sh("Task schedule", "Typical task frequencies", "Adjusted to run-hours, manufacturer requirements and the conditions on your roof.")}
{table(["Task", "Frequency"], trows, caption="Task frequencies")}
</div></section>
<section class="band" id="faq"><div class="wrap">{faq([
        ("Do you take over existing agreements mid-term?", "Yes. We start with a baseline inspection of every unit and price the deficiencies separately, so you start with a clean slate and a clear capital plan."),
        ("What is in a visit report?", "Unit tag, readings (superheat, subcooling, amps, static pressure, temperatures), filter and belt status, photos, deficiencies ranked P1 to P4 with a firm price, and the technician’s notes."),
        ("Can we schedule visits around our operations?", "Yes. Retail before open, schools in breaks, healthcare and data rooms with change control. Night and weekend PM is common."),
        ("Is refrigerant leak tracking included?", "Yes. For appliances that require it, we keep leak-rate calculations and repair records to meet EPA Section 608 rules."),
    ], h="Agreement questions")}</div></section>''' + cta_com('Want a firm proposal?', 'We’ll survey your site, inventory the equipment and send a proposal with three coverage options within ten business days.')
    add('commercial/maintenance.html', 'Commercial HVAC maintenance agreements', 'ASHRAE 180 commercial HVAC maintenance agreements in Dallas–Fort Worth. Build a budget estimate, compare coverage levels and see task frequencies.', body)


maintenance()


# ------------------------------------------------------------------ rooftop units
def rtu():
    fleet = f'''<div class="est" data-fleet>
<div class="est-in">
<div class="field"><div class="rowv"><label for="fl-u">Rooftop units</label><output data-o="units" for="fl-u">24</output></div><input class="range" id="fl-u" type="range" name="units" min="2" max="200" value="24"></div>
<div class="field"><div class="rowv"><label for="fl-a">Average age</label><output data-o="age" for="fl-a">14 yrs</output></div><input class="range" id="fl-a" type="range" name="age" min="2" max="28" value="14"></div>
<div class="field"><div class="rowv"><label for="fl-t">Average size</label><output data-o="tons" for="fl-t">10 tons</output></div><input class="range" id="fl-t" type="range" name="tons" min="3" max="50" value="10"></div>
<div class="field"><label for="fl-e">Efficiency of existing units</label><select id="fl-e" name="eer"><option value="8.5">About 8.5 EER (before 2005)</option><option value="10" selected>About 10 EER (2005–2012)</option><option value="11.2">About 11.2 EER (2012–2022)</option></select></div>
</div>
<div class="est-out" aria-live="polite">
<h3>Five-year replacement outlook</h3>
<div class="fl-bars" data-o="bars"></div>
<dl class="kv">
<div><span>Units at or near end of life</span><b data-o="past">—</b></div>
<div><span>Five-year capital budget</span><b data-o="capex">—</b></div>
<div><span>Energy saved by replacing all</span><b data-o="kwh">—</b></div>
<div><span>At about 11¢ per kWh</span><b data-o="usd">—</b></div>
</dl>
<p class="fine">Planning model for a concept site, using a 15-year median service life and typical DFW run-hours. Replacement costs include crane, curb adapter and controls. Our survey replaces averages with each unit’s actual condition.</p>
</div></div>'''
    body = page_hero(C((None, 'Rooftop units')), 'Rooftop units', 'Rooftop unit service, replacement and fleet planning', 'Packaged units from 3 to 150 tons are the backbone of DFW commercial buildings. We maintain them to Standard 180, repair them around the clock, and replace them on weekends with curb adapters built in our shop.',
                     media=img('rtu-fans', 'Rooftop condensing unit fans on a white cabinet', '(max-width: 900px) 100vw, 45vw', eager=True))
    body += f'''<section class="band"><div class="wrap">{sh("Inside the unit", "What we check, section by section", "A rooftop unit is a building’s whole HVAC system in one box. Tap the drawing to see what our technicians test in each section.")}
{D.rtu_fig()}
</div></section>
<section class="band band-mist"><div class="wrap">{sh("Fleet planner", "Plan the next five years of replacements", "Move the sliders to match your portfolio. The bars show how many units reach end of life each year and the capital to plan for.")}{fleet}</div></section>
<section class="band"><div class="wrap">
{sh("Replacement", "A weekend replacement, step by step")}
{flow([("Weeks before", "Survey and design", "Load check, curb and structural review, electrical, gas and controls points, crane plan."), ("Our shop", "Curb adapters", "Built and test-fit in Garland to match the old curb to the new unit."), ("Saturday 5 am", "Crane pick", "Street closure and permits handled; old unit out, new unit set before tenants arrive."), ("Saturday", "Connect", "Gas, power, condensate, duct transitions and BACnet controller."), ("Sunday", "Start and verify", "Startup, airflow, charge and economizer checks; controls tied into your BAS.")])}
</div></section>
<section class="band band-navy on-dark"><div class="wrap split">
<div>{sh("Regulations", "What changed for rooftop units", "Two federal changes affect what you buy now.")}</div>
<div class="g2" style="gap:14px">
<div class="card"><h3>2023 DOE efficiency</h3><p>Commercial unitary equipment is now rated by IEER, a part-load metric, with higher minimums. New units commonly beat old ones by 25–40% in seasonal energy use.</p></div>
<div class="card"><h3>A2L refrigerants</h3><p>New rooftop units are moving to lower-impact A2L refrigerants such as R-454B and R-32, with updated installation and leak-detection requirements. Our technicians are certified on both.</p></div>
</div></div></section>
<section class="band"><div class="wrap">{faq([
        ("Repair or replace a 16-year-old unit?", "We compare the repair cost with the unit’s remaining life, its efficiency against a new unit, and parts availability, and show you both numbers. Compressor failures on units past 15 years usually point to replacement."),
        ("Can a new unit sit on the old curb?", "Often with an adapter. We measure on site and build adapters in our shop, which avoids roof work and cuts the crane time to a few hours."),
        ("Do you handle the crane and street permits?", "Yes, including city right-of-way permits, traffic control and the lift plan."),
    ], h="Rooftop unit questions")}</div></section>''' + cta_com()
    add('commercial/rooftop-units.html', 'Rooftop unit service and replacement', 'Commercial rooftop unit (RTU) service, replacement and five-year fleet planning in Dallas–Fort Worth, with weekend crane picks and shop-built curb adapters.', body)


rtu()


# ------------------------------------------------------------------ central plants
def plants():
    body = page_hero(C((None, 'Chillers, boilers and towers')), 'Central plants', 'Chiller, boiler and cooling tower service by plant specialists', 'Annual inspections, tube cleaning, eddy-current testing, oil analysis and 24/7 repair on air- and water-cooled chillers to 1,500 tons, cooling towers and hydronic boilers.',
                     media=img('pipes-blue', 'Insulated blue chilled-water piping in a mechanical room', '(max-width: 900px) 100vw, 45vw', eager=True))
    body += f'''<section class="band"><div class="wrap">{sh("The plant", "Where we look, and what we measure", "Tap the drawing to see the inspections and tests at each point in a chilled-water plant.")}{D.plant_fig()}</div></section>
<section class="band band-mist"><div class="wrap split top">
<div>{sh("Services", "Plant services")}</div>
<div class="g2" style="gap:14px">
{card("search", "Annual inspections", "Chiller teardown inspection, motor and starter checks, safeties, and controls calibration.")}
{card("microscope", "Testing", "Eddy-current tube testing, oil and refrigerant analysis, vibration and infrared surveys.")}
{card("wrench", "Repair", "Compressor and motor repairs, tube plugging, refrigerant leak repair and VFD service.")}
{card("thermometer-snowflake", "Temporary cooling", "Rental chillers and cooling towers staged on site for failures and planned replacements.")}
{card("gauge", "Plant optimization", "Sequencing, reset strategies and kW/ton trending to cut plant energy.")}
{card("droplets", "Water treatment", "Coordinated with your treatment vendor: conductivity, blowdown and corrosion coupons.")}
</div></div></section>
<section class="band"><div class="wrap split">
<div>{sh("Benchmarks", "How efficient is your plant?", "Total plant efficiency, including chillers, pumps and towers, in kW per ton of cooling at typical DFW conditions.")}</div>
{table(["Plant performance", "kW per ton (all-in)"], [("Excellent: optimized, variable speed throughout", ("Under 0.75", "p")), ("Good: modern chillers, some VFDs", ("0.75–0.90", "p")), ("Fair: older equipment, constant speed", ("0.90–1.10", "p")), ("Needs attention", ("Over 1.10", "p"))], caption="Plant benchmarks")}
</div></section>
<section class="band band-mist"><div class="wrap">{faq([
        ("How often should chiller tubes be cleaned?", "At least once a year for condenser tubes on open cooling-tower systems, more often with poor water treatment. Evaporator tubes on closed loops less often, guided by approach temperature."),
        ("Do you service centrifugal chillers?", "Yes, including magnetic-bearing centrifugals, screw and scroll chillers from all major manufacturers."),
        ("What happens if a chiller fails in August?", "We diagnose the same day. If the repair will take time, we stage a temporary chiller, often within 24 hours, with the hoses, power and permits handled."),
        ("What refrigerant records do you keep?", "Leak-rate calculations, repair and verification records for each appliance as required under EPA Section 608, available in your portal."),
    ], h="Plant questions")}</div></section>''' + cta_com()
    add('commercial/central-plants.html', 'Chiller, boiler and cooling tower service', 'Chiller, cooling tower and boiler service in Dallas–Fort Worth: annual inspections, eddy-current testing, oil analysis, 24/7 repair, temporary cooling and plant optimization.', body)


plants()


# ------------------------------------------------------------------ VRF
def vrf():
    body = page_hero(C((None, 'VRF systems')), 'VRF systems', 'VRF service, retrofits and commissioning', 'Variable refrigerant flow systems heat and cool dozens of zones from one outdoor unit. We commission, maintain and repair heat pump and heat recovery VRF from every major manufacturer.',
                     media=img('outdoor-units', 'VRF outdoor condensing units mounted outside a building', '(max-width: 900px) 100vw, 45vw', eager=True))
    body += f'''<section class="band"><div class="wrap">
{sh("Services", "From commissioning to the tenth year")}
<div class="g3">
{card("circle-check", "Commissioning", "Pressure test, deep evacuation, charge by weight across the full piping run, address and controller setup, and functional testing of every indoor unit.")}
{card("cpu", "Diagnostics", "Manufacturer service software to read error history, sensor values and valve positions, so we fix the cause, not the symptom.")}
{card("network", "Controls integration", "BACnet gateways into your building automation system, with schedules and alarms that make sense to operators.")}
{card("droplets", "Leak detection", "Refrigerant leak checks and, where small occupied rooms require it, fixed leak detection with alarms and shut-off.")}
{card("repeat", "Retrofits", "Replacing failing water-source heat pumps or old splits with VRF, floor by floor, in occupied buildings.")}
{card("wrench", "Maintenance", "Quarterly outdoor unit service and annual indoor unit, filter, drain and branch selector maintenance.")}
</div></div></section>
<section class="band band-navy on-dark"><div class="wrap split">
<div>{sh("Refrigerant safety", "Why VRF needs a refrigerant check per room", "A VRF system can hold well over 100 pounds of refrigerant connected to many small rooms. ASHRAE Standards 15 and 34 limit how much could leak into the smallest occupied space.")}</div>
{spec([("Check", "Refrigerant concentration limit per room"), ("Fix", "Smaller circuits, or detection and ventilation"), ("A2L systems", "Leak sensors and mitigation per the listing"), ("Documented", "Calculation in the closeout package")])}
</div></section>
<section class="band"><div class="wrap">{faq([
        ("Can you service any brand of VRF?", "Yes. Our VRF technicians are trained on the major manufacturers’ systems and carry their service tools."),
        ("How long does a VRF system last?", "Typically 15 to 20 years with good maintenance. Compressor inverters and indoor fan motors are the usual repairs."),
        ("Is VRF a good fit for an older office building?", "Often, especially to replace a failing water-source heat pump loop. You’ll need a dedicated outdoor air system for ventilation, which we design with it."),
    ], h="VRF questions")}</div></section>''' + cta_com()
    add('commercial/vrf.html', 'VRF service and retrofits', 'VRF and VRV service, commissioning, controls integration and retrofits in Dallas–Fort Worth, including refrigerant concentration checks to ASHRAE 15 and 34.', body)


vrf()


# ------------------------------------------------------------------ refrigeration
def refrigeration():
    body = page_hero(C((None, 'Commercial refrigeration')), 'Commercial refrigeration', 'Walk-ins, reach-ins and ice machines, kept cold around the clock', 'Restaurants, grocery and convenience stores, schools and hospitals rely on us for refrigeration service, planned maintenance and temperature monitoring with alerts to your phone and our desk.',
                     media=img('kitchen', 'Commercial kitchen with stainless steel equipment', '(max-width: 900px) 100vw, 45vw', eager=True))
    body += f'''<section class="band"><div class="wrap">
{stats([("180", "Walk-ins and reach-ins monitored"), ("2 hr", "Response when product is at risk"), ("41°F", "Food Code cold-holding limit we alarm on"), ("24/7", "Refrigeration technicians on call")])}</div></section>
<section class="band band-mist"><div class="wrap">
{sh("What we service", "Refrigeration equipment")}
<div class="g4">
{card("refrigerator", "Walk-in coolers and freezers", "Condensing units, evaporators, defrost, door heaters and gaskets.")}
{card("store", "Reach-ins and display cases", "Self-contained and remote cases, including open multi-deck.")}
{card("snowflake", "Ice machines", "Quarterly cleaning and sanitizing, descaling and water filtration.")}
{card("factory", "Parallel rack systems", "Compressor racks, condensers, controllers and leak detection for grocery.")}
</div></div></section>
<section class="band"><div class="wrap split">
<div>{sh("Monitoring", "Know before the product does", "Wireless sensors in each box report every few minutes. A box drifting toward 41°F, or a freezer toward 10°F, alerts your manager and our desk at the same time.")}
{ticks(["Alarms by text and phone, with escalation", "Automatic temperature logs for health inspections", "Door-left-open and defrost-failure alerts", "Monthly report of every alarm and response"])}</div>
{photo("tech-coil", "Technician working on a refrigeration coil", "ar-43")}
</div></section>
<section class="band band-navy on-dark"><div class="wrap split">
<div>{sh("Compliance", "Refrigerant records, kept for you", "Systems above the federal threshold need leak-rate calculations, timely repairs and records. We maintain them per EPA Section 608 for every appliance we service.")}</div>
{spec([("Leak-rate threshold", "Commercial refrigeration: 20% per year"), ("Repair window", "Within 30 days of discovery"), ("Verification", "Initial and follow-up tests recorded"), ("Records", "Kept and available in your portal")])}
</div></section>''' + cta_com('Box warming up right now?', 'Call the desk. If product is at risk, it’s Priority 1: a technician within two hours.')
    add('commercial/refrigeration.html', 'Commercial refrigeration service', 'Commercial refrigeration service in Dallas–Fort Worth: walk-ins, reach-ins, ice machines and racks, with 24/7 response, temperature monitoring and EPA refrigerant records.', body)


refrigeration()


# ------------------------------------------------------------------ critical cooling
def critical():
    body = page_hero(C((None, 'Critical cooling')), 'Critical cooling', 'Cooling for data rooms, labs and healthcare spaces', 'Where downtime isn’t an option, we design, maintain and monitor cooling with redundancy, change control and response measured in minutes.',
                     media=img('servers-red', 'Server racks with red cabling in a data room', '(max-width: 900px) 100vw, 45vw', eager=True))
    body += f'''<section class="band"><div class="wrap split top">
<div>{sh("Data rooms", "Cooling to the ASHRAE TC 9.9 envelope", "Most IT equipment is happiest with inlet air inside ASHRAE’s recommended range. We design to it, then monitor it, rack by rack.")}</div>
{spec([("Inlet temperature", "18–27°C (64–81°F) recommended"), ("Humidity", "Dew point −9 to 15°C, max 70% RH"), ("Redundancy", "N+1 or 2N by criticality"), ("Containment", "Hot- or cold-aisle, blanking panels"), ("Equipment", "CRAC, CRAH, in-row, rear-door"), ("Monitoring", "Rack inlet sensors, leak detection")])}
</div></section>
<section class="band band-mist"><div class="wrap split top">
<div>{sh("Healthcare", "Pressure, humidity and air changes that pass inspection", "Operating rooms, isolation rooms and pharmacies have specific requirements under ASHRAE 170. We work in occupied hospitals under infection control risk assessment (ICRA) procedures.")}</div>
{spec([("Operating rooms", "68–75°F, 20–60% RH, positive pressure"), ("Air changes (OR)", "20 total, 4 outdoor per hour"), ("Airborne isolation", "Negative pressure, 12 ACH"), ("ICRA", "Class III and IV work in occupied areas")])}
</div></section>
<section class="band"><div class="wrap">
{sh("How we work", "Change control and redundancy, every time")}
<div class="g3">{card("clipboard-list", "Method of procedure", "Every task in a critical space is scripted, approved and timed, with a rollback plan.")}{card("thermometer-snowflake", "Temporary cooling", "Portable and rental cooling staged before any planned shutdown of a primary unit.")}{card("activity", "Monitoring", "Alerts to our desk as well as yours, with Priority 1 response when temperatures move.")}</div>
</div></section>''' + cta_com()
    add('commercial/critical-cooling.html', 'Critical cooling for data rooms and healthcare', 'Critical cooling in Dallas–Fort Worth for data rooms, labs and healthcare: ASHRAE TC 9.9 and ASHRAE 170 conditions, N+1 redundancy, monitoring and change control.', body)


critical()


# ------------------------------------------------------------------ controls
def controls():
    body = page_hero(C((None, 'Controls and building automation')), 'Controls and building automation', 'Open, secure building automation you own', 'We install, migrate and service Niagara 4 and BACnet systems with open licensing, owner-held passwords and graphics operators actually use.',
                     media=img('engineer-tablet-2', 'Engineer holding a tablet in an industrial building', '(max-width: 900px) 100vw, 45vw', eager=True))
    body += f'''<section class="band"><div class="wrap">{sh("Architecture", "How we build a system", "Tap the drawing for the design and security choices at each layer.")}{D.controls_fig()}</div></section>
<section class="band band-mist"><div class="wrap">
{sh("Services", "Controls services")}
<div class="g3">
{card("repeat", "Migrations", "Move from proprietary or end-of-life systems to Niagara 4, building by building, without losing control of the building in between.")}
{card("pencil-ruler", "New installations", "Sequences of operation, panels, wiring and programming for new construction and replacements.")}
{card("monitor", "Graphics and alarms", "Floor plans, equipment pages and alarm priorities designed with your operators.")}
{card("chart-line", "Analytics", "Fault detection and diagnostics that turn trend data into a ranked list of problems and their cost.")}
{card("lock", "Cybersecurity", "VLAN separation, VPN-only remote access, named accounts and patching on a schedule.")}
{card("wrench", "Service agreements", "Backups, software maintenance, sensor calibration and point-to-point checks.")}
</div></div></section>
<section class="band"><div class="wrap split top">
<div>{sh("Open by default", "What you get at turnover")}</div>
{ticks(["Every password and license in the owner’s name", "Programming files and backups delivered", "Points list, sequences and network riser", "As-built drawings and panel schedules", "Operator training, recorded", "No proprietary lock-in to us or anyone else"], "ticks two")}
</div></section>''' + cta_com('Locked out of your own system?', 'We migrate proprietary and legacy controls to open Niagara 4 and BACnet, one building at a time.')
    add('commercial/controls.html', 'Controls and building automation', 'Building automation in Dallas–Fort Worth: Niagara 4 and BACnet installations, migrations, analytics and cybersecurity, with open licensing and owner-held passwords.', body)


controls()


# ------------------------------------------------------------------ energy & IAQ
def energy():
    body = page_hero(C((None, 'Energy and indoor air')), 'Energy and indoor air', 'Lower energy use and healthier air, measured', 'Retro-commissioning, benchmarking, utility incentives and ventilation upgrades that show up in the meter data and in CO2 readings.',
                     media=img('office-glass', 'Glass office building reflecting a blue sky', '(max-width: 900px) 100vw, 45vw', eager=True))
    body += f'''<section class="band"><div class="wrap">
{sh("Energy", "Where the savings usually are")}
<div class="g3">
{card("search", "Retro-commissioning", "We test what the building actually does against what it should do. Typical findings: schedules that never turn off, simultaneous heating and cooling, and stuck economizers. Savings of 5–15% with little capital.")}
{card("chart-column", "Benchmarking", "ENERGY STAR Portfolio Manager set up and kept current, so you can compare buildings and track progress.")}
{card("zap", "Peak demand", "Load-shedding sequences for summer peaks. For larger accounts, ERCOT’s four coincident peaks in June to September set transmission charges for the year.")}
{card("badge-dollar-sign", "Incentives", "We identify and file Oncor commercial energy efficiency incentives for qualifying equipment and controls projects.")}
{card("gauge", "Measurement", "Before-and-after trend data and meter comparisons, so the savings are verified rather than promised.")}
{card("leaf", "Electrification", "Heat pump and heat-recovery options when boilers or rooftop units reach end of life.")}
</div></div></section>
<section class="band band-mist"><div class="wrap split top">
<div>{sh("Indoor air", "Ventilation and filtration to current standards", "ASHRAE 62.1 sets minimum ventilation. ASHRAE 241, published in 2023, adds targets for clean air during periods of higher infection risk. We assess both and design the upgrade.")}</div>
{spec([("Ventilation", "ASHRAE 62.1 outdoor air rates"), ("Infection control", "ASHRAE 241 equivalent clean airflow"), ("Filtration", "MERV 13 where fans allow"), ("Monitoring", "CO2, PM2.5 and humidity sensors"), ("Control", "Demand-controlled ventilation"), ("Humidity", "Dedicated outdoor air for muggy springs")])}
</div></section>
<section class="band"><div class="wrap split">
{photo("classroom", "Empty classroom with desks and large windows", "ar-43")}
<div>{sh("Schools", "Classroom air, tested", "For school districts we measure CO2, temperature and humidity in every classroom for two weeks, then rank rooms by need and price the fixes, from damper repairs to new DOAS units.")}
<a class="btn btn-navy" href="~/commercial/markets.html#education">Education market</a></div>
</div></section>''' + cta_com('Want to know where your building wastes energy?', 'Start with a two-week trend study. We’ll report the findings and the cost of each fix.')
    add('commercial/energy-iaq.html', 'Energy and indoor air quality', 'Commercial energy and indoor air services in Dallas–Fort Worth: retro-commissioning, ENERGY STAR benchmarking, peak demand, Oncor incentives, and ASHRAE 62.1 and 241 ventilation.', body)


energy()


# ------------------------------------------------------------------ design-build
def design_build():
    body = page_hero(C((None, 'Design-build and replacement')), 'Design-build and replacement', 'Engineered replacements and tenant finish-out, from survey to closeout', 'Two Texas-licensed mechanical engineers, an in-house CAD and estimating team, and our own field crews. One contract, one schedule, one point of accountability.',
                     media=img('engineer-woman', 'Engineer in a hard hat and safety vest reviewing plans on a tablet', '(max-width: 900px) 100vw, 45vw', eager=True),
                     meta=[('pencil-ruler', 'In-house PEs'), ('layers', 'Revit and BIM coordination'), ('badge-dollar-sign', '$25K to $4M projects')])
    body += f'''<section class="band"><div class="wrap">
{sh("Process", "Design-build, phase by phase")}
{flow([("Weeks 1–2", "Survey", "Existing conditions, equipment inventory, loads, structure, power and controls."), ("Weeks 2–6", "Design", "Load calculations, equipment selection, drawings and sequences sealed by our PE."), ("Weeks 4–8", "Price and permit", "Guaranteed maximum or lump-sum price; city permits and utility coordination."), ("Construction", "Build", "Our crews, phased around occupants, with weekly schedule and cost reports."), ("Closeout", "Commission", "Functional testing, test and balance, training, as-builts and warranty.")])}
</div></section>
<section class="band band-mist"><div class="wrap">
{sh("Work types", "What we design and build")}
<div class="g3">
{card("repeat", "Equipment replacement", "Rooftop units, chillers, boilers and VRF, engineered to current code and efficiency, often in occupied buildings.")}
{card("building", "Tenant finish-out", "Office, medical and retail suites: ductwork, VAV boxes, controls and test and balance for general contractors and owners.")}
{card("factory", "Central plant upgrades", "Chiller and boiler plants re-piped for variable flow, with new controls and sequences.")}
{card("wind", "Ventilation and IAQ", "Dedicated outdoor air systems and energy recovery to meet ASHRAE 62.1 and 241.")}
{card("server", "Critical spaces", "Data rooms, labs and healthcare spaces with redundancy and monitoring.")}
{card("leaf", "Electrification", "Heat pump and heat-recovery conversions when fossil-fuel equipment reaches end of life.")}
</div></div></section>
<section class="band"><div class="wrap split">
<div>{sh("Delivery", "Contract the way your project needs", "Design-build is our strength, but we also work design-assist with your engineer and bid plan-and-spec work for general contractors.")}
{table(["Method", "Best for"], [("Design-build", "Replacements, owner-direct projects, tight schedules"), ("Design-assist", "Complex projects with an engineer of record"), ("Plan and spec", "Competitive bids from general contractors")], caption="Delivery methods")}
<div class="actions mt"><a class="btn" href="~/commercial/request.html#project">Invite us to bid</a><a class="btn btn-ghost" href="~/commercial/projects.html">See projects</a></div></div>
{photo("ducts-spiral", "Spiral ductwork installed overhead in a commercial building", "ar-43")}
</div></section>''' + cta_com('Planning a replacement or finish-out?', 'Send us the drawings or a site address. We’ll respond with a scope and schedule within five business days.')
    add('commercial/design-build.html', 'Design-build and replacement', 'Commercial HVAC design-build, equipment replacement and tenant finish-out in Dallas–Fort Worth, with in-house Texas PEs, BIM coordination and our own crews.', body)


design_build()


# ------------------------------------------------------------------ markets
def markets():
    mk = [
        ('healthcare', 'Healthcare', 'hospital', 'Hospitals, surgery centers and medical offices.', ['ASHRAE 170 pressure and humidity', 'ICRA Class III and IV work in occupied areas', 'Life-safety and Joint Commission documentation']),
        ('education', 'Education', 'classroom', 'K-12 districts, colleges and private schools.', ['Summer and break replacements on fixed deadlines', 'Classroom CO2 and ventilation studies', 'Cooperative purchasing for public agencies']),
        ('office', 'Office', 'tower-blue', 'Class A towers, suburban campuses and medical office buildings.', ['Weekend and after-hours work in occupied buildings', 'Tenant finish-out for general contractors', 'Energy benchmarking and retro-commissioning']),
        ('retail', 'Retail, grocery and restaurants', 'kitchen', 'Multi-site retail, grocery, convenience and restaurant groups.', ['One agreement and invoice format across every site', 'Refrigeration monitoring and 2-hour response', 'Kitchen make-up air and hood balancing']),
        ('industrial', 'Industrial and distribution', 'warehouse-red', 'Warehouses, manufacturing and distribution centers.', ['Evaporative cooling and HVLS fans for large spaces', 'Process cooling and compressed-air heat recovery', 'Heat-illness prevention support']),
        ('data', 'Data and telecom', 'servers-red', 'Enterprise data rooms, colocation suites and telecom sites.', ['N+1 and 2N cooling design', 'Change-controlled maintenance', 'Rack-level monitoring']),
    ]
    sec = ''
    for i, (id_, t, im, d, pts) in enumerate(mk):
        rev = ' flip' if i % 2 else ''
        band = ' band-mist' if i % 2 else ''
        sec += f'<section class="band{band}" id="{id_}"><div class="wrap split{rev}">{photo(im, t, "ar-32")}<div>{sh("Market", t, d, h="h2")}{ticks(pts)}</div></div></section>'
    others = ['Hospitality and entertainment', 'Multifamily and senior living', 'Public and municipal', 'Houses of worship', 'Fitness and recreation', 'Laboratories']
    body = page_hero(C((None, 'Markets')), 'Markets', 'Built around the way each kind of building runs', 'A hospital, a school and a grocery store need different things from their HVAC contractor. Our teams specialize by market, so the technician on your roof knows your rules.')
    body += subnav([(m[0], m[1].split(',')[0]) for m in mk]) + sec + f'<section class="band band-navy on-dark"><div class="wrap">{sh("Also", "Other buildings we serve")}<div class="chips">{"".join(f"<span class=tag>{o}</span>" for o in others)}</div></div></section>' + cta_com()
    add('commercial/markets.html', 'Markets we serve', 'Commercial HVAC for healthcare, education, office, retail and grocery, industrial and data facilities across Dallas–Fort Worth.', body)


markets()


# ------------------------------------------------------------------ projects
def projects():
    f = [('all', 'All'), ('office', 'Office'), ('education', 'Education'), ('healthcare', 'Healthcare'), ('retail', 'Retail and grocery'), ('data', 'Data'), ('industrial', 'Industrial'), ('hospitality', 'Hospitality')]
    fb = ''.join(f'<button type="button" data-v="{v}">{t}</button>' for v, t in f)
    items = ''.join(proj_card(p) for p in PROJECTS)
    body = page_hero(C((None, 'Projects')), 'Projects', 'Recent projects across the Metroplex', 'Replacements, plant upgrades, controls migrations and service programs. Each one finished on schedule in an occupied building.')
    body += f'''<section class="band"><div class="wrap">
<div class="filters" data-filter="#projs .pcard" data-count="pcount" role="group" aria-label="Filter projects">{fb}</div><p class="sr" id="pcount" aria-live="polite"></p>
<div class="g3" id="projs">{items}</div></div></section>''' + cta_com('Have a project coming up?', 'Send drawings or a site address and we’ll respond with a scope and schedule within five business days.')
    add('commercial/projects.html', 'Projects', 'Commercial HVAC projects by Conlee HVAC in Dallas–Fort Worth: rooftop replacements, chiller plants, healthcare, data rooms, controls migrations and refrigeration programs.', body)


projects()


# ------------------------------------------------------------------ request service / proposal / PM
def request():
    pri = ''.join(f'<label class="opt"><input type="radio" name="priority" value="{v}"{" required" if v == "p1" else ""} data-label="{t}"><span><span><b>{t}</b><small>{s}</small></span></span></label>' for v, t, s in [('p1', 'Priority 1: emergency', 'On site within 2 hours, 24/7'), ('p2', 'Priority 2: urgent', 'Same day'), ('p3', 'Priority 3: routine', 'Next business day'), ('plan', 'Planned or quote', 'Scheduled with you')])
    calls = [('down', 'Equipment down'), ('temp', 'Space too hot or cold'), ('refrig', 'Walk-in or refrigeration'), ('bas', 'Controls or BAS alarm'), ('leak', 'Water or refrigerant leak'), ('noise', 'Noise, vibration or odor'), ('pm', 'Maintenance agreement'), ('project', 'Replacement or project'), ('other', 'Something else')]
    svc_form = f'''<form class="form" data-form data-creq action="~/forms/submit.php" method="post" enctype="multipart/form-data" novalidate data-ok-head="Work order opened." data-ok="The service desk will call you within 15 minutes with a technician and ETA. For Priority 1, call the desk as well.">
{hidden_bits("commercial-service")}
<p class="prefill" data-prefilled hidden>{ico("circle-check")}We carried over your answers from the home page.</p>
<fieldset class="field" style="border:0;padding:0;margin:0"><legend class="flabel">Priority</legend><div class="opts" style="margin-top:8px">{pri}</div><p class="err"></p></fieldset>
<div class="alert" data-p1 hidden>{ico("siren")}<p><strong>For Priority 1, call the service desk now at <a href="tel:{TEL_COM[1]}">{TEL_COM[0]}</a>.</strong> Submit this form too, so the work order has the details.</p></div>
<div class="fgrid">
<div class="field"><label for="f-calltype">Type of call</label><select id="f-calltype" name="calltype" required><option value="">Choose one</option>{"".join(f'<option value="{v}">{t}</option>' for v, t in calls)}</select><p class="err"></p></div>
{field("company", "Company or building", auto="organization")}
{field("address", "Site address", auto="street-address", full=True)}
<div class="field"><label for="f-czip">ZIP code</label><input id="f-czip" name="zip" type="text" inputmode="numeric" maxlength="5" pattern="[0-9]{{5}}" title="Enter a 5-digit ZIP code." required data-zip="cr-out"><p class="zip-msg" id="cr-out" aria-live="polite"></p><p class="err"></p></div>
{field("equipment", "Equipment and tag", opt=True, ph="e.g. RTU-07, 12.5-ton Trane, roof east")}
{field("problem", "What’s happening?", "textarea", full=True, attrs='minlength="10"', ph="Symptoms, alarms, when it started, anything already tried")}
{field("po", "PO or work order number", opt=True)}
{field("nte", "Not-to-exceed amount", opt=True, ph="$")}
{field("access", "Access instructions", opt=True, full=True, ph="Roof hatch, keys, badge, escort, hours")}
{field("name", "On-site contact", auto="name")}
{field("phone", "Mobile phone", "tel", auto="tel")}
{field("email", "Email", "email", auto="email", full=True)}
{drop()}
{consent("Contact me about this request by phone, text or email.")}
</div>
<button class="btn btn-lg" type="submit">{ico("send")}Open work order</button>
<div class="form-msg" role="status" aria-live="polite"></div></form>'''
    bid_form = f'''<form class="form" data-form action="~/forms/submit.php" method="post" enctype="multipart/form-data" novalidate data-ok-head="Thanks. Your invitation is in." data-ok="An estimator will confirm a bid decision within two business days.">
{hidden_bits("commercial-proposal")}
<div class="fgrid">
{field("project", "Project name", full=True)}
{select("delivery", "Type of work", [("design-build", "Design-build"), ("replacement", "Equipment replacement"), ("finish-out", "Tenant finish-out"), ("plan-spec", "Plan-and-spec bid"), ("study", "Study or assessment")])}
{select("market", "Building type", [("office", "Office"), ("education", "Education"), ("healthcare", "Healthcare"), ("retail", "Retail or restaurant"), ("industrial", "Industrial"), ("data", "Data or critical"), ("other", "Other")])}
{field("location", "City or address")}
{field("biddate", "Bid or decision date", "date", opt=True)}
{field("size", "Size", opt=True, ph="e.g. 42,000 sq ft, 14 RTUs, 400-ton plant")}
{field("budget", "Budget range", opt=True)}
{field("docs", "Plan room or drawings link", "url", opt=True, full=True, ph="https://")}
{drop("drawings", "Drawings or scope documents", "PDF, up to 8 MB each. Send a plan-room link for full sets.")}
{field("company", "Company", auto="organization")}
{field("name", "Your name", auto="name")}
{field("phone", "Phone", "tel", auto="tel")}
{field("email", "Email", "email", auto="email")}
{consent("Contact me about this project by phone or email.")}
</div>
<button class="btn btn-lg" type="submit">{ico("send")}Send invitation</button>
<div class="form-msg" role="status" aria-live="polite"></div></form>'''
    pm_form = f'''<form class="form" data-form action="~/forms/submit.php" method="post" novalidate data-ok-head="Thanks. We’ll schedule your site survey." data-ok="An account manager will call within one business day to schedule the survey.">
{hidden_bits("commercial-pm")}
<div class="fgrid">
{field("estimate", "Your builder estimate", full=True, opt=True, attrs='data-pm-in readonly', hint='Filled in from the agreement builder. <a href="maintenance.html#builder">Build an estimate</a>.')}
{field("company", "Company", auto="organization")}
{field("sites", "Number of sites", "number", attrs='min="1" inputmode="numeric"')}
{field("address", "Main site address", full=True)}
{field("equipment", "Equipment, if you know it", "textarea", opt=True, full=True, ph="Counts and types, or attach an equipment list")}
{select("current", "Current maintenance", [("none", "None"), ("inhouse", "In-house staff"), ("contractor", "Another contractor"), ("expiring", "Agreement expiring soon")])}
{field("name", "Your name", auto="name")}
{field("phone", "Phone", "tel", auto="tel")}
{field("email", "Email", "email", auto="email")}
{consent("Contact me about a maintenance proposal by phone or email.")}
</div>
<button class="btn btn-lg" type="submit">{ico("send")}Request a site survey</button>
<div class="form-msg" role="status" aria-live="polite"></div></form>'''
    body = page_hero(C((None, 'Request service')), 'Request service', 'Service calls, proposals and maintenance quotes', f'For a Priority 1 emergency, call the desk at {TEL_COM[0]}; it’s faster than any form. For everything else, choose a form below.',
                     actions=f'<a class="btn btn-lg" href="tel:{TEL_COM[1]}">{ico("phone")}{TEL_COM[0]}</a>')
    body += f'''<section class="band"><div class="wrap wiz-wrap">
<div class="panel">
<div class="tabs" role="tablist" aria-label="Request type">
<button type="button" role="tab" id="t-svc" aria-controls="p-svc" aria-selected="true" data-hash="service">{ico("siren")} Service call</button>
<button type="button" role="tab" id="t-bid" aria-controls="p-bid" aria-selected="false" data-hash="project">{ico("file-text")} Proposal or bid</button>
<button type="button" role="tab" id="t-pm" aria-controls="p-pm" aria-selected="false" data-hash="pm">{ico("clipboard-check")} Maintenance quote</button>
</div>
<div role="tabpanel" id="p-svc" aria-labelledby="t-svc">{svc_form}</div>
<div role="tabpanel" id="p-bid" aria-labelledby="t-bid" hidden>{bid_form}</div>
<div role="tabpanel" id="p-pm" aria-labelledby="t-pm" hidden>{pm_form}</div>
</div>
<aside class="wiz-side">
<div class="wiz-sum"><h2>Service desk, 24/7</h2><p style="color:#C6D3E6;margin:6px 0 12px">Live answer, average 22 seconds.</p><a class="tel" style="font-size:26px;color:#fff" href="tel:{TEL_COM[1]}">{TEL_COM[0]}</a></div>
<div class="card"><h3>Response targets</h3><dl class="kv lt"><div><span>Priority 1</span><b>2 hours</b></div><div><span>Priority 2</span><b>Same day</b></div><div><span>Priority 3</span><b>Next business day</b></div><div><span>Proposals</span><b>2 business days</b></div></dl></div>
<div class="card"><h3>Agreement client?</h3><p>Open and track work orders in Conlee Connect.</p><a class="link" href="~/commercial/portal.html">Go to the portal {ico("arrow-right")}</a></div>
</aside></div></section>'''
    add('commercial/request.html', 'Request commercial service', 'Request commercial HVAC service, invite Conlee HVAC to bid, or request a maintenance agreement proposal. 24/7 service desk with two-hour Priority 1 response.', body)


request()


# ------------------------------------------------------------------ portal demo
def portal():
    wos = [('WO-48213', 'RTU-07 high head pressure', 'Las Colinas Tower', 'P2', ('st a', 'In progress')), ('WO-48207', 'Walk-in freezer 3 alarm', 'Store #114, Plano', 'P1', ('st g', 'Completed')), ('WO-48199', 'VAV 3-14 not heating', 'Las Colinas Tower', 'P3', ('st b', 'Scheduled')), ('WO-48188', 'Quarterly PM, 14 RTUs', 'Las Colinas Tower', 'P4', ('st g', 'Completed')), ('WO-48170', 'Chiller 2 low oil pressure', 'Campus Plant A', 'P2', ('st g', 'Completed'))]
    wrows = [(f'<span class="mono">{a}</span>', b, c, d, f'<span class="{e[0]}">{e[1]}</span>') for a, b, c, d, e in wos]
    eq = [('RTU-07', 'Packaged RTU, 12.5 tons', '2011', 'Fair', ('st a', 'Plan 2027')), ('RTU-08', 'Packaged RTU, 15 tons', '2019', 'Good', ('st g', 'OK')), ('CH-2', 'Air-cooled chiller, 220 tons', '2008', 'Fair', ('st a', 'Plan 2028')), ('WIF-3', 'Walk-in freezer', '2016', 'Good', ('st g', 'OK')), ('B-1', 'Hydronic boiler, 2,000 MBH', '2004', 'Poor', ('st r', 'Replace'))]
    erows = [(f'<span class="mono">{a}</span>', b, c, d, f'<span class="{e[0]}">{e[1]}</span>') for a, b, c, d, e in eq]
    pm = [('Dec 16', 'Quarterly PM, RTU-01 to RTU-14', 'Las Colinas Tower'), ('Dec 18', 'Monthly chiller log', 'Campus Plant A'), ('Jan 6', 'Refrigeration PM, 12 boxes', 'Stores #101–#112'), ('Jan 13', 'Boiler combustion analysis', 'Campus Plant A')]
    qs = [('Q-2291', 'Replace RTU-07 compressor', '$9,860', ('st a', 'Awaiting approval')), ('Q-2286', 'Re-tube condenser, chiller 2', '$8,560', ('st a', 'Awaiting approval')), ('Q-2270', 'Economizer actuators, 6 RTUs', '$4,120', ('st g', 'Approved'))]
    inv = [('INV-90412', 'Nov 28', '$1,284.00', ('st g', 'Paid')), ('INV-90377', 'Nov 21', '$6,940.00', ('st g', 'Paid')), ('INV-90455', 'Dec 5', '$2,115.50', ('st b', 'Due Jan 4'))]
    tabs = [('dash', 'activity', 'Dashboard', ''), ('wo', 'clipboard-list', 'Work orders', '3'), ('eq', 'boxes', 'Equipment', ''), ('pm', 'calendar-clock', 'Maintenance', ''), ('q', 'file-text', 'Quotes', '2'), ('inv', 'receipt', 'Invoices', '')]
    tb = ''.join(f'<button type="button" role="tab" id="pt-{k}" aria-controls="pp-{k}" aria-selected="{"true" if i == 0 else "false"}">{ico(ic)}{t}{f"<span class=n>{n}</span>" if n else ""}</button>' for i, (k, ic, t, n) in enumerate(tabs))
    panels = {
        'dash': f'''<div class="app-head"><h3>Good morning, Dana</h3><span class="small muted">Demo account · 3 sites</span></div>
<div class="kpis"><div class="kpi"><span>Open work orders</span><b>3</b><small>1 in progress</small></div><div class="kpi"><span>PM completion</span><b>98%</b><small>Year to date</small></div><div class="kpi"><span>Avg P1 response</span><b>1:41</b><small>Target 2:00</small></div><div class="kpi"><span>Quotes to approve</span><b>2</b><small class="dn">$18,420</small></div></div>
<div class="kpi"><span>WO-48213 · RTU-07 high head pressure · Las Colinas Tower</span><b style="font-size:17px">Keisha B. is on site · arrived 9:12 am</b><div class="track" aria-hidden="true"><i class="on"></i><i class="on"></i><i class="on"></i><i class="now"></i><i></i></div><small style="color:var(--mute)">Opened · Dispatched · Arrived · <b style="font-size:13px;display:inline;color:var(--red-7)">Diagnosing</b> · Complete</small></div>
{table(["Work order", "Issue", "Site", "Priority", "Status"], wrows[:3], caption="Recent work orders")}''',
        'wo': f'<div class="app-head"><h3>Work orders</h3><a class="btn btn-sm" href="~/commercial/request.html">New work order</a></div>' + table(["Work order", "Issue", "Site", "Priority", "Status"], wrows, caption="Work orders"),
        'eq': '<div class="app-head"><h3>Equipment</h3><span class="small muted">142 assets · 3 sites</span></div>' + table(["Tag", "Equipment", "Installed", "Condition", "Plan"], erows, caption="Equipment"),
        'pm': '<div class="app-head"><h3>Upcoming maintenance</h3></div>' + table(["Date", "Visit", "Site"], pm, caption="Upcoming maintenance"),
        'q': '<div class="app-head"><h3>Quotes</h3></div>' + table(["Quote", "Scope", "Price", "Status"], [(f'<span class="mono">{a}</span>', b, (c, 'p'), f'<span class="{d[0]}">{d[1]}</span>') for a, b, c, d in qs], caption="Quotes"),
        'inv': '<div class="app-head"><h3>Invoices</h3></div>' + table(["Invoice", "Date", "Amount", "Status"], [(f'<span class="mono">{a}</span>', b, (c, 'p'), f'<span class="{d[0]}">{d[1]}</span>') for a, b, c, d in inv], caption="Invoices"),
    }
    pp = ''.join(f'<div class="app-panel" role="tabpanel" id="pp-{k}" aria-labelledby="pt-{k}"{"" if i == 0 else " hidden"}>{panels[k]}</div>' for i, (k, *_) in enumerate(tabs))
    body = page_hero(C((None, 'Conlee Connect')), 'Conlee Connect client portal', 'Every work order, reading and invoice in one place', 'Agreement clients see live work-order status, technician arrival, equipment history and condition, upcoming maintenance, quotes to approve and invoices to pay. Try the demo below.',
                     meta=[('smartphone', 'Works on any phone'), ('lock', 'Single sign-on available'), ('download', 'Exports to your CMMS')])
    body += f'''<section class="band"><div class="wrap">
<div class="app" data-portal><div class="app-side">{logo_svg("logo inv")}<div class="app-tabs" role="tablist" aria-label="Portal sections" aria-orientation="vertical">{tb}</div></div><div class="app-main">{pp}</div></div>
<p class="small muted mt-s">Demo with sample data. Client names and figures are fictional.</p>
</div></section>
<section class="band band-mist"><div class="wrap">
{sh("Features", "What clients use it for")}
<div class="g4">
{card("clipboard-list", "Open and track", "Open work orders, set priorities and NTEs, and watch technicians check in and out.")}
{card("boxes", "Equipment history", "Every unit with its readings, photos, repairs and remaining life.")}
{card("file-check", "Approve quotes", "Approve or decline deficiency quotes with one click and a PO number.")}
{card("download", "Reports and exports", "Quarterly reports, refrigerant records and invoice exports for your CMMS or accounting.")}
</div></div></section>''' + cta_com('Want access for your team?', 'Every agreement includes Conlee Connect accounts for your facility staff at no extra cost.')
    add('commercial/portal.html', 'Conlee Connect client portal', 'Conlee Connect, the client portal for commercial HVAC agreement clients: work orders, technician tracking, equipment history, maintenance schedules, quotes and invoices.', body)


portal()


# ------------------------------------------------------------------ safety
def safety():
    body = page_hero(C((None, 'Safety and quality')), 'Safety and quality', 'Everyone goes home the way they came to work', 'A safety program run by a full-time director, measured monthly and shared openly with general contractors and owners.',
                     media=img('worker-helmet', 'Technician in a hard hat smiling on a job site', '(max-width: 900px) 100vw, 45vw', eager=True))
    body += f'''<section class="band"><div class="wrap">{stats([("0.71", "Experience modification rate (EMR)"), ("0.94", "Total recordable incident rate, 2025"), ("0.31", "DART rate, 2025"), ("0", "Lost-time incidents, 2025"), ("410K", "Hours worked, 2025")])}</div></section>
<section class="band band-mist"><div class="wrap">
{sh("Program", "What the program covers")}
<div class="g3">
{card("hard-hat", "Roof safety", "Fall protection plans for every roof, guardrail or personal fall arrest within 15 feet of an edge, and skylight protection.")}
{card("thermometer-sun", "Heat illness prevention", "Water, rest and shade rules, acclimatization for new hires, and work moved to early mornings in heat advisories.")}
{card("flame", "Hot work", "Written permits, fire watch and extinguishers for every brazing job in an occupied building.")}
{card("lock", "Lockout/tagout", "Individual locks for every technician and written energy-control procedures for complex equipment.")}
{card("box", "Confined spaces", "Permit-required confined space entry for plant rooms, pits and vaults, with trained attendants.")}
{card("droplets", "Refrigerant handling", "EPA 608 certification, recovery records, and A2L handling procedures.")}
</div></div></section>
<section class="band"><div class="wrap split top">
<div>{sh("Prequalification", "Documents we keep ready", "Request any of these and we’ll send them the same business day.")}<a class="btn btn-navy" href="~/commercial/request.html#project">Request documents</a></div>
<div class="card">{ticks(["Certificate of insurance with your additional-insured wording", "EMR letter from our insurance carrier", "OSHA 300A summaries, last three years", "Written safety program and site-specific plans", "W-9, TDLR license and bonding letter", "Drug and alcohol testing policy"], "ticks two")}</div>
</div></section>
<section class="band band-navy on-dark"><div class="wrap split">
<div>{sh("Quality", "How we check our own work")}</div>
{spec([("Install checklists", "Signed by the lead, photo-verified"), ("Startup reports", "Readings recorded for every new unit"), ("Supervisor audits", "10% of service calls re-inspected"), ("Callbacks", "Tracked by technician, under 2%")])}
</div></section>''' + cta_com()
    add('commercial/safety.html', 'Safety and quality', 'Conlee HVAC safety record and program: EMR 0.71, OSHA 30 field leads, roof fall protection, heat illness prevention and prequalification documents.', body)


safety()


# ------------------------------------------------------------------ capability statement
def capability():
    body = f'''<section class="band cap"><div class="wrap" style="max-width:1000px">
<div class="cap-head">{logo_svg("logo", "Conlee HVAC")}<div class="actions no-print"><button type="button" class="btn btn-navy btn-sm" data-print>{ico("printer")}Print or save as PDF</button></div></div>
<h1 style="font-size:clamp(30px,3.6vw,44px);margin-top:28px">Capability statement</h1>
<p class="lead mt-s">Commercial HVAC service, maintenance, controls and design-build across Dallas–Fort Worth since {YEAR0}.</p>
<div class="g2 mt-l">
<div><h2 class="cap-h">Core capabilities</h2>{ticks(["24/7 service with 2-hour Priority 1 response", "ASHRAE 180 planned maintenance", "Chillers to 1,500 tons, towers and boilers", "Rooftop units, VRF and DOAS", "Commercial refrigeration and monitoring", "Niagara 4 and BACnet controls", "Design-build with in-house Texas PEs", "Retro-commissioning and energy services"])}</div>
<div><h2 class="cap-h">Company data</h2>{spec([("Founded", f"{YEAR0}, Garland, Texas"), ("Employees", "180, all direct hire"), ("License", f"TDLR ACR {LIC}, Class A"), ("NAICS", "238220, 811310"), ("Bonding", "Single $5M, aggregate $15M"), ("Insurance", "$2M GL, $10M umbrella"), ("EMR", "0.71"), ("Service centers", "Garland, Fort Worth, Frisco")])}</div>
</div>
<h2 class="cap-h mt-l">Differentiators</h2>
<div class="g3">{card("", "Readings, not opinions", "Every visit documented with readings, photos and priced deficiencies in a client portal.")}{card("", "Our own people", "No subcontracted technicians. 112 direct-hire field staff on three service centers.")}{card("", "Open systems", "Controls delivered with owner-held licenses, passwords and programming files.")}</div>
<h2 class="cap-h mt-l">Past performance</h2>
{table(["Project", "Client type", "Value"], [(p[1], p[2], (p[6], 'p')) for p in PROJECTS[:6]], caption="Past performance")}
<h2 class="cap-h mt-l">Contact</h2>
<p>Commercial service desk, 24/7: <b>{TEL_COM[0]}</b> · Estimating and proposals: <b>{TEL_OFF[0]}</b> · Garland, Texas</p>
<p class="small muted mt-s">Concept site: company data, bonding and projects are sample content.</p>
</div></section>'''
    add('commercial/capability-statement.html', 'Capability statement', 'Conlee HVAC commercial capability statement: core capabilities, company data, NAICS codes, differentiators and past performance. Printable.', body)


capability()
