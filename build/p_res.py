from kit import *
from data import REVIEWS, PRICES
import diagrams as D
from p_company import req_card

PAGES = []


def add(path, title, desc, body):
    PAGES.append(dict(path=path, title=title, desc=desc, body=body, div='res'))


R = ('residential/index.html', 'Home services')


def C(*more):
    return [('index.html', 'Conlee HVAC'), R] + list(more)


def pricelist(rows):
    return table(['Job', 'Typical price', 'Comfort Club'], [(a, (b, 'p'), (c, 'p')) for a, b, c in rows], caption='Typical prices')


# ------------------------------------------------------------------ residential home
def index():
    hero = f'''<section class="hero">
<div class="hero-bg">{img("home-brick-2", "Brick two-story house with a manicured front lawn in North Texas", "100vw", eager=True, cls="is-on")}</div>
<div class="wrap hero-in"><div class="hero-t">
<p class="kick">{ico("clock")}Arrival windows until 8 pm, seven days a week</p>
<h1>Air conditioning and heating repair across Dallas–Fort Worth</h1>
<p class="lead">Book a technician in three taps. They arrive inside your window with a stocked truck, find the problem, and give you a written price before any work starts.</p>
<div class="proof"><span><span class="stars" aria-hidden="true">★★★★★</span>4.9 from 6,800 reviews</span><span>{ico("receipt")}$89 diagnostic, waived with repair</span><span>{ico("shield-check")}2-year repair warranty</span></div>
<div class="hero-alt">Thinking about a new system? <a href="~/residential/replacement.html">See installed prices in 30 seconds</a></div>
</div>{req_card('home', switch=False)}</div></section>'''
    svc = ''.join(card(ic, t, d, h) for h, ic, t, d in RES_SERVICES) + card('calculator', 'New systems', 'Installed prices for good, better and best, with financing.', 'residential/replacement.html', 'Open the estimator')
    body = hero + f'''<section class="band"><div class="wrap">
{sh("What do you need?", "Repair, maintain or replace: we do all of it, in-house")}
<div class="g4 keep2">{svc}</div></div></section>
<section class="band band-navy on-dark"><div class="wrap">{sh("Every visit", "Four promises, in writing on every invoice")}{promises()}</div></section>
<section class="band"><div class="wrap">
<div class="split" style="align-items:end">{sh("Know your system", "The parts of a North Texas home system, and what goes wrong with each", "Most DFW homes have a furnace or air handler in the attic, an outdoor unit beside the house, and ducts running through a very hot attic. Tap the drawing to see what each part does in summer and winter.")}
{ticks(["Most summer breakdowns: capacitors, contactors and clogged drains", "Most winter breakdowns: flame sensors, igniters and heat strips", "Most comfort complaints: ducts and airflow, not equipment"])}</div>
<div class="mt-l">{D.house_fig()}</div>
</div></section>
<section class="band band-mist"><div class="wrap">
{sh("Repair or replace?", "We’ll tell you honestly, and show you the math", "Our technicians are paid hourly, not on commission, so the advice is the same whichever way it goes.")}
<div class="g3">
<div class="card"><span class="ico-b">{ico("wrench")}</span><h3>Usually repair</h3>{ticks(["System is under 10 years old", "One part failed: capacitor, motor, sensor", "The repair is less than 15% of a new system", "Rooms are comfortable when it runs"])}</div>
<div class="card"><span class="ico-b">{ico("scale")}</span><h3>Worth a conversation</h3>{ticks(["Age × repair cost is over $5,000 (12 years × $450)", "A leak in the evaporator coil", "Bills are up 20% with no change in use", "Rooms differ by more than 3°F"])}</div>
<div class="card"><span class="ico-b">{ico("house-plus")}</span><h3>Usually replace</h3>{ticks(["Runs on R-22, phased out in 2020", "Compressor failed out of warranty", "Heat exchanger is cracked", "Over 15 years old with repeated repairs"])}</div>
</div>
<div class="actions mt"><a class="btn" href="~/residential/replacement.html">{ico("calculator")}Estimate a new system</a><a class="btn btn-ghost" href="~/residential/book.html#cool">Book a repair visit</a></div>
</div></section>
<section class="band"><div class="wrap split top">
<div>{sh("Published prices", "Know the price range before we arrive", "We price by the job, not the hour, and you approve it in writing before work starts. Here are a few of the most common; the full guide has more than 30.")}
<a class="btn btn-navy" href="~/residential/pricing.html">{ico("receipt")}See the full price guide</a></div>
{pricelist([("Diagnostic visit", "$89", "Waived"), ("AC or furnace tune-up", "$129", "Included"), ("Run capacitor", "$185–$265", "$157–$225"), ("Clear clogged drain line", "$149–$229", "$127–$195"), ("Flame sensor", "$165–$245", "$140–$208"), ("Condenser fan motor", "$465–$725", "$395–$616")])}
</div></section>
<section class="band band-mist"><div class="wrap split">
{photo("family-bright", "Family relaxing together in a bright, comfortable bedroom", "ar-43")}
<div>{sh("Comfort Club", "Two tune-ups a year, and you go to the front of the line", "14,200 DFW households are members. A spring AC tune-up and a fall heating tune-up, 15% off every repair, no after-hours charges, and priority when everyone else is calling.")}
<p class="big-num">$16.95<span class="muted" style="font-size:18px;font-weight:500;letter-spacing:0"> /month</span></p>
<div class="actions mt"><a class="btn" href="~/residential/comfort-club.html">Compare plans</a><a class="link" href="~/residential/financing.html">Financing and rebates {ico("arrow-right")}</a></div></div>
</div></section>
<section class="band"><div class="wrap">
<div class="sh-row">{sh("Reviews", "What your neighbors say")}<a class="btn btn-ghost" href="~/residential/reviews.html">All reviews {ico("arrow-right")}</a></div>
<div class="g3">{"".join(review(*r[:4]) for r in (REVIEWS[3], REVIEWS[7], REVIEWS[6]))}</div></div></section>
<section class="band band-mist"><div class="wrap">{faq([
        ("How fast can you get here?", "Most days we have openings the same day or the next morning. In a July heat wave, members and households with someone at risk from the heat go first. Book online to see real open windows."),
        ("What does the $89 diagnostic cover?", "A full diagnosis of the system, with readings, and a written price for every option. If you go ahead with the repair, the $89 is waived. Comfort Club members never pay it."),
        ("Do you work on every brand?", "Yes. We repair all major brands of air conditioners, furnaces, heat pumps and mini-splits, and carry common parts for the brands we see most in DFW."),
        ("Are your technicians employees?", "Every one. Background-checked, drug-tested, licensed through TDLR and EPA 608 certified, in a marked Conlee truck. We text a photo before they arrive."),
        ("Do you offer evening or weekend appointments?", "Yes. Windows run 8 am to 8 pm seven days a week at the standard price. After 8 pm and on holidays, there is an after-hours visit fee."),
    ])}</div></section>''' + cta_res()
    add('residential/index.html', 'Home heating and air conditioning service', 'Air conditioning and heating repair, tune-ups and new systems for Dallas–Fort Worth homes. Book online in three taps, published prices, $89 diagnostic waived with repair.', body)


index()


# ------------------------------------------------------------------ booking wizard
def book():
    issues = [('cool', 'AC not cooling', 'Warm air, not running or short-cycling', 'snowflake'),
              ('heat', 'No heat', 'Furnace, heat pump or heat strips', 'flame'),
              ('leak', 'Water leaking', 'Around the unit, from a ceiling or vent', 'droplets'),
              ('noise', 'Noise, smell or odd behavior', 'Banging, buzzing, burning smell', 'triangle-alert'),
              ('tuneup', 'Tune-up', 'Seasonal maintenance and safety check', 'wrench'),
              ('replace', 'New system estimate', 'Free, with a room-by-room load calculation', 'house-plus'),
              ('iaq', 'Air quality or humidity', 'Dust, allergies, sticky air, odors', 'wind'),
              ('other', 'Something else', 'Thermostats, ducts, zoning, mini-splits', 'circle-help')]
    io = ''.join(opt('issue', v, t, s, i, req=(j == 0)) for j, (v, t, s, i) in enumerate(issues))
    body = page_hero(C((None, 'Book online')), 'Book online', 'Book a technician', 'Four short steps, about two minutes. You’ll get a text confirmation, then a photo of your technician and a live ETA on the day.')
    body += f'''<section class="band"><div class="wrap wiz-wrap">
<div class="panel"><form class="form" data-form data-wiz action="~/forms/submit.php" method="post" novalidate data-ok-head="You’re booked. Check your phone." data-ok="We’ve sent a confirmation text. On the day, you’ll get your technician’s photo and a live ETA.">
{hidden_bits("booking")}<input type="hidden" name="estimate" data-est-in>
<ol class="wiz-steps"><li><span>Problem</span></li><li><span>Time</span></li><li><span>Address</span></li><li><span>Confirm</span></li></ol>
<p class="prefill" data-prefilled hidden>{ico("circle-check")}We carried over your answers from the home page. Check them and continue.</p>
<div class="wiz-pane">
<h2>What do you need?</h2>
<fieldset class="field" style="border:0;padding:0;margin:0"><legend class="sr">Service</legend><div class="opts">{io}</div><p class="err"></p></fieldset>
<div class="fgrid">
{select("system", "Type of system", [("AC with gas furnace", "Central AC with gas furnace"), ("Heat pump", "Heat pump"), ("Ductless mini-split", "Ductless mini-split"), ("Not sure", "Not sure")], opt=True)}
{select("age", "About how old is it?", [("Under 5 years", "Under 5 years"), ("5–10 years", "5–10 years"), ("10–15 years", "10–15 years"), ("Over 15 years", "Over 15 years"), ("Not sure", "Not sure")], opt=True)}
</div>
<fieldset class="field" style="border:0;padding:0;margin:0"><legend class="flabel">Is anyone at home at risk from heat or cold? <span class="opt">(an infant, an older adult, a medical condition)</span></legend>
<div class="chips" style="margin-top:8px"><label class="chip"><input type="radio" name="risk" value="yes"><span>Yes</span></label><label class="chip"><input type="radio" name="risk" value="no"><span>No</span></label></div></fieldset>
<div class="alert" data-urgent hidden>{ico("siren")}<p><strong>Call us now at <a href="tel:{TEL_RES[1]}">{TEL_RES[0]}</a>.</strong> We move households with someone at risk to the front of the dispatch board, and a phone call is faster than finishing this form.</p></div>
</div>
<div class="wiz-pane" hidden>
<h2>When should we come?</h2>
<p class="muted">Open windows for the next two weeks. Evening windows run until 8 pm at the standard price.</p>
<fieldset class="field" style="border:0;padding:0;margin:0"><legend class="flabel">Day</legend><div class="days" data-days></div><p class="err"></p></fieldset>
<fieldset class="field" style="border:0;padding:0;margin:0"><legend class="sr">Arrival window</legend><div class="wins" data-wins></div><p class="err"></p></fieldset>
<div class="note">{ico("clock")}<p><strong>On time, or $75 off.</strong> We text when your technician is on the way. If they arrive after your window closes, $75 comes off the bill automatically.</p></div>
</div>
<div class="wiz-pane" hidden>
<h2>Where and who?</h2>
<div class="fgrid">
{field("address", "Street address", auto="street-address", full=True)}
<div class="field"><label for="f-zip">ZIP code</label><input id="f-zip" name="zip" type="text" inputmode="numeric" maxlength="5" pattern="[0-9]{{5}}" title="Enter a 5-digit ZIP code." required autocomplete="postal-code" data-zip="bz-out"><p class="zip-msg" id="bz-out" aria-live="polite"></p><p class="err"></p></div>
{field("access", "Gate code, pets or parking", opt=True, ph="e.g. dog in the backyard, park in the alley")}
{field("name", "Your name", auto="name")}
{field("phone", "Mobile phone", "tel", auto="tel", hint="For the confirmation text and your technician’s ETA.")}
{field("email", "Email", "email", auto="email", opt=True, full=True)}
{field("notes", "Anything else we should know?", "textarea", opt=True, full=True, ph="What’s happening, when it started, any error codes on the thermostat")}
</div>
<fieldset class="field" style="border:0;padding:0;margin:0"><legend class="flabel">Are you a Comfort Club member?</legend>
<div class="chips" style="margin-top:8px"><label class="chip"><input type="radio" name="member" value="yes"><span>Yes</span></label><label class="chip"><input type="radio" name="member" value="no" checked><span>No</span></label></div></fieldset>
</div>
<div class="wiz-pane" hidden>
<h2>Check and confirm</h2>
<dl class="summ" data-review></dl>
<p class="small"><button type="button" class="link" data-goto="0" style="border:0;background:none;padding:0">Change the problem</button> · <button type="button" class="link" data-goto="1" style="border:0;background:none;padding:0">Change the time</button> · <button type="button" class="link" data-goto="2" style="border:0;background:none;padding:0">Change the address</button></p>
{consent("Text me appointment updates and my technician’s photo and ETA. Message and data rates may apply; reply STOP to opt out.")}
</div>
<div class="wiz-nav"><button type="button" class="btn btn-ghost" data-back>Back</button><button type="button" class="btn" data-next>Continue {ico("arrow-right")}</button><button type="submit" class="btn" hidden>{ico("calendar-check")}Confirm booking</button></div>
<div class="form-msg" role="status" aria-live="polite"></div>
</form></div>
<aside class="wiz-side">
<div class="wiz-sum"><h2>Your visit</h2><dl class="kv">
<div><span>Service</span><b data-s="svc">Not chosen yet</b></div>
<div><span>Arrival</span><b data-s="when">Not chosen yet</b></div>
<div><span>Where</span><b data-s="where">Not entered yet</b></div>
<div><span>Visit fee</span><b data-s="fee">$89, waived with any repair</b></div>
</dl></div>
<div class="card"><h3>What happens next</h3>{ticks(["Confirmation text in a few minutes", "Technician’s photo and live ETA on the day", "Diagnosis with readings, and a written price for each option", "Nothing happens until you approve it"])}</div>
<div class="card"><h3>Rather talk to someone?</h3><p>A dispatcher answers 24/7.</p><a class="tel" style="font-size:24px;color:var(--navy)" href="tel:{TEL_RES[1]}">{TEL_RES[0]}</a></div>
</aside>
</div></section>'''
    add('residential/book.html', 'Book online', 'Book a Conlee HVAC technician online: choose the problem, pick a real arrival window and confirm in about two minutes.', body)


book()


# ------------------------------------------------------------------ cooling
def cooling():
    sym = [
        ('Fan runs outside, but the air is warm', 'Failed capacitor or contactor; low refrigerant; dirty condenser coil', '$185–$295 for most electrical parts'),
        ('Nothing runs at all', 'Tripped float switch from a clogged drain; thermostat; blown low-voltage fuse', '$149–$245'),
        ('Ice on the copper line or coil', 'Low airflow from a dirty filter or blower problem; low refrigerant', '$129–$495 depending on cause'),
        ('Runs all afternoon and never reaches the setting', 'Leaky attic ducts; undersized or failing system; dirty coils', 'Diagnosis first; duct repairs from $325'),
        ('Water in the drain pan or a ceiling stain', 'Algae-clogged condensate line; cracked pan', '$149–$229 to clear and treat'),
        ('Short-cycles on and off', 'Oversized system; refrigerant charge; failing thermostat or sensor', 'Diagnosis first'),
        ('Breaker trips when it starts', 'Failing compressor or capacitor; wiring fault', '$185 and up'),
    ]
    tune = ['Superheat and subcooling measured and recorded', 'Temperature split across the coil', 'Total external static pressure (airflow)', 'Capacitor microfarad readings against rating', 'Compressor and fan motor amp draw', 'Contactor points inspected', 'Condenser coil rinsed from the inside out', 'Condensate drain flushed and treated', 'Float switch tested', 'Filter checked or replaced', 'Thermostat calibration and wiring', 'Electrical connections tightened', 'Refrigerant line insulation inspected', 'Blower wheel and motor checked']
    body = page_hero(C((None, 'Air conditioning')), 'Air conditioning', 'AC repair and service, built around a Texas summer', 'From a $185 capacitor to a full system diagnosis, our technicians find the cause, show you the readings and give you a written price before they start.',
                     actions=f'<a class="btn btn-lg" href="~/residential/book.html#cool">{ico("calendar-check")}Book AC repair</a><a class="btn btn-ghost btn-lg" href="tel:{TEL_RES[1]}">{ico("phone")}{TEL_RES[0]}</a>',
                     media=img('tech-condenser', 'Technician servicing an outdoor air conditioning condenser', '(max-width: 900px) 100vw, 45vw', eager=True),
                     meta=[('clock', 'Same-day windows most days'), ('receipt', '$89 diagnostic, waived with repair'), ('shield-check', '2-year repair warranty')])
    body += f'''{subnav([("symptoms", "Symptoms"), ("visit", "The visit"), ("tuneup", "Tune-ups"), ("refrigerant", "Refrigerant"), ("faq", "Questions")])}
<section class="band" id="symptoms"><div class="wrap">
{sh("Symptoms", "What it’s doing, what usually causes it, and what it usually costs", "Typical findings from about 41,000 cooling calls a year. Your technician confirms the cause with readings before quoting.")}
{table(["What you notice", "Common causes", "Typical cost"], [(a, b, (c, "p")) for a, b, c in sym], caption="AC symptoms and causes")}
<div class="note mt">{ico("info")}<p><strong>Before you book:</strong> check that the thermostat is on Cool and set below room temperature, replace a dirty filter, and check the breaker. If the drain pan is full of water, the float switch has shut the system off to protect your ceiling.</p></div>
</div></section>
<section class="band band-mist" id="visit"><div class="wrap">
{sh("The visit", "What happens on a cooling call")}
{flow([("Day before", "Confirmation", "A text with your window. On the day, your technician’s photo and live ETA."), ("First 10 min", "Listen and look", "What you noticed, when it started, then a look at the thermostat, filter and drain."), ("Next 30 min", "Measure", "Refrigerant pressures, superheat, subcooling, amp draw, capacitors and airflow, recorded."), ("Then", "Options in writing", "Repair choices with prices on a tablet. You pick; nothing starts until you sign."), ("Most visits", "Fixed today", "94% of repairs are finished on the first visit from parts on the truck.")])}
</div></section>
<section class="band" id="tuneup"><div class="wrap split top">
<div>{sh("Tune-ups", "A spring tune-up with real numbers on it", "$129, or included twice a year with Comfort Club. Every reading is written on your service report, so next year’s technician can see what changed.")}
<div class="actions"><a class="btn" href="~/residential/book.html#tuneup">Book a tune-up</a><a class="btn btn-ghost" href="~/residential/comfort-club.html">Comfort Club</a></div></div>
<div class="card"><h3>What we check and record</h3>{ticks(tune, "ticks two")}</div>
</div></section>
<section class="band band-navy on-dark" id="refrigerant"><div class="wrap split top">
<div>{sh("Refrigerant", "R-22, R-410A and the new A2L systems, explained", "Refrigerant rules have changed twice in five years. Here’s what it means for the system you already have.")}</div>
<div class="g2" style="gap:14px">
<div class="card"><h3>R-22 (before 2010)</h3><p>Production ended in 2020. Recharging uses reclaimed supply and costs more each year. A leak in an R-22 system is usually the time to plan a replacement.</p></div>
<div class="card"><h3>R-410A (2010–2024)</h3><p>Still fully serviceable for the life of the system. Supply is being stepped down under federal rules, so refrigerant prices will rise over time. Fix leaks; don’t just top up.</p></div>
<div class="card"><h3>A2L: R-454B and R-32 (2025 on)</h3><p>New systems use lower-impact refrigerants that are mildly flammable, so installs follow updated codes: leak sensors in some equipment, specific line sets and brazing practices. Every Conlee installer is A2L-certified.</p></div>
<div class="card"><h3>Mixing is not an option</h3><p>An A2L outdoor unit can’t be paired with an R-410A coil. When we replace one half, we tell you up front whether the other half has to change too.</p></div>
</div></div></section>
<section class="band" id="faq"><div class="wrap">{faq([
        ("Why does my AC struggle on 100-degree afternoons?", "Most DFW systems are designed to hold about 75°F inside when it’s 100°F outside. Above that, or with leaky attic ducts, a dirty condenser coil or low charge, they fall behind. We test which one it is."),
        ("What temperature should I set?", "Each degree above 72°F saves about 3% on cooling. Many customers are comfortable at 76–78°F with lower humidity and ceiling fans. A sudden change in comfort at the same setting is worth a call."),
        ("Is it normal for my AC to run all day in July?", "On the hottest days, yes: a correctly sized system runs nearly nonstop at the peak. What isn’t normal is warm air at the vents, ice, or a house that keeps climbing."),
        ("Should I just add refrigerant?", "Refrigerant doesn’t get used up. If it’s low, there’s a leak. We can find it with electronic and bubble tests and quote the repair, so you aren’t paying for a recharge every summer."),
        ("Do you charge more on weekends?", "No. Standard windows run seven days a week until 8 pm at the same price. Only after-hours and holiday calls carry an extra fee."),
    ])}</div></section>''' + cta_res('AC not keeping up?', 'Book a cooling visit online, or call and a dispatcher will find the earliest window.')
    add('residential/cooling.html', 'Air conditioning repair and service', 'AC repair, tune-ups and refrigerant leak repair across Dallas–Fort Worth. Common symptoms and typical prices, written quotes before work, 2-year repair warranty.', body)


cooling()


# ------------------------------------------------------------------ heating
def heating():
    sym = [
        ('Furnace lights, then shuts off', 'Dirty or failing flame sensor', '$165–$245'),
        ('Clicks but never lights', 'Failed hot-surface igniter; gas valve; pressure switch', '$275–$395'),
        ('Blower runs, air is cold', 'Ignition lockout; limit switch; heat pump in defrost', '$165 and up'),
        ('Heat pump iced over and stays iced', 'Defrost control or sensor; low refrigerant; outdoor fan', '$245–$695'),
        ('Electric bill doubled in a cold month', 'Heat strips running instead of the heat pump; thermostat setup', 'Diagnosis first'),
        ('Humming, then nothing', 'Inducer motor or blower motor failure', '$695–$1,650'),
        ('Rotten-egg smell', 'Possible gas leak: leave and call Atmos Energy and 911', 'Emergency'),
    ]
    body = page_hero(C((None, 'Heating')), 'Heating', 'Furnace and heat pump repair, before the next cold front', 'Gas furnaces, heat pumps and electric heat strips repaired by technicians who test for carbon monoxide on every heating call.',
                     actions=f'<a class="btn btn-lg" href="~/residential/book.html#heat">{ico("calendar-check")}Book heating repair</a><a class="btn btn-ghost btn-lg" href="tel:{TEL_RES[1]}">{ico("phone")}{TEL_RES[0]}</a>',
                     media=img('torch', 'Technician brazing copper with a torch at a workbench', '(max-width: 900px) 100vw, 45vw', eager=True),
                     meta=[('flame', 'Gas furnaces, heat pumps, heat strips'), ('shield-check', 'CO test on every heating call')])
    body += f'''<section class="band"><div class="wrap">
{sh("Symptoms", "What it’s doing, and what usually fixes it")}
{table(["What you notice", "Common causes", "Typical cost"], [(a, b, (c, "p")) for a, b, c in sym], caption="Heating symptoms")}
</div></section>
<section class="band band-mist"><div class="wrap">
{sh("Three kinds of heat", "Most DFW homes have one of these")}
<div class="g3">
{card("flame", "Gas furnace", "The most common in DFW. Each fall we inspect the heat exchanger for cracks, clean the flame sensor and burners, check gas pressure, verify the venting and test for carbon monoxide.")}
{card("fan", "Heat pump", "Moves heat from outdoor air into the house and runs far cheaper than electric resistance heat. Needs a working defrost cycle and a thermostat set up to use heat strips only when needed.")}
{card("zap", "Electric heat strips", "Backup heat inside the air handler. Simple and dependable, but expensive to run. A failed sequencer can leave half the strips off, or all of them on.")}
</div></div></section>
<section class="band"><div class="wrap split">
<div>{sh("Carbon monoxide", "Every heating visit includes a CO test", "A cracked heat exchanger or a blocked flue can push carbon monoxide into the house. We measure CO in the flue and the living space and check every gas appliance we can reach. Have a CO alarm on every floor; replace them every 7 to 10 years.")}
<div class="alert">{ico("triangle-alert")}<p><strong>If a CO alarm sounds:</strong> get everyone outside and call 911. If you smell gas, leave without switching anything on or off, and call Atmos Energy’s emergency line and 911 from outside.</p></div></div>
<div class="card"><h3>Before the first cold front</h3>{ticks(["Replace the filter", "Run the heat for 15 minutes on a mild day; a little dust smell is normal", "Test CO and smoke alarms", "Clear boxes away from the furnace closet or attic platform", "On a heat pump, clear leaves from the outdoor unit", "Book a fall tune-up before the first freeze"])}</div>
</div></section>
<section class="band band-navy on-dark"><div class="wrap split">
<div>{sh("Winter storms", "Ready for the next hard freeze", "During Winter Storm Uri in 2021, we answered 1,900 no-heat calls in nine days. Here is what we learned about keeping a DFW house warm through a multi-day freeze.")}</div>
<div class="g2" style="gap:14px">
<div class="card"><h3>Heat pumps</h3><p>Set the thermostat to hold one temperature; big setbacks force heat strips on at the worst time. Keep snow and ice off the top and sides of the outdoor unit.</p></div>
<div class="card"><h3>Gas furnaces</h3><p>Check that the intake and exhaust pipes of high-efficiency furnaces aren’t blocked by snow or ice. A blocked pipe shuts the furnace down.</p></div>
<div class="card"><h3>Power outages</h3><p>When power returns, wait a few minutes before raising the thermostat so the whole neighborhood doesn’t restart at once.</p></div>
<div class="card"><h3>Members first</h3><p>In a storm, Comfort Club members and at-risk households are dispatched first, around the clock.</p></div>
</div></div></section>
<section class="band"><div class="wrap">{faq([
        ("Why does my furnace smell like burning dust?", "The first run of the season burns off dust on the heat exchanger. It should fade within an hour. A persistent burning, electrical or rotten-egg smell is not normal: turn it off and call."),
        ("Is it worth repairing a 20-year-old furnace?", "For a small repair like a flame sensor, yes. For a cracked heat exchanger, an inducer motor on an old unit, or a failed control board where parts are scarce, we’ll show you replacement options alongside the repair price."),
        ("Why is my heat pump blowing cool air?", "Heat pump air feels warm rather than hot, usually 90–100°F at the register. If it’s cool for more than a few minutes, it may be stuck in defrost or low on refrigerant."),
        ("Do I need a furnace tune-up every year?", "Yes for gas furnaces, mainly for safety: heat exchanger, venting and CO. It’s included in every Comfort Club plan."),
    ])}</div></section>''' + cta_res('No heat?', 'Book online or call. Households with infants, older adults or medical needs go to the front of the line.')
    add('residential/heating.html', 'Furnace and heat pump repair', 'Gas furnace, heat pump and heat strip repair in Dallas–Fort Worth, with a carbon monoxide test on every heating call. Typical prices and winter storm advice.', body)


heating()


# ------------------------------------------------------------------ heat pumps
def heat_pumps():
    body = page_hero(C((None, 'Heat pumps')), 'Heat pumps', 'Heat pumps make more sense in North Texas than almost anywhere', 'Long cooling seasons and short winters favor a heat pump: one system that cools all summer and heats efficiently down into the 20s, with backup heat for the rare hard freeze.',
                     actions=f'<a class="btn btn-lg" href="~/residential/replacement.html">{ico("calculator")}Price a heat pump</a><a class="btn btn-ghost btn-lg" href="~/residential/book.html#replace">Free in-home estimate</a>',
                     media=img('heat-pump', 'Modern outdoor heat pump unit beside a brick house and shrubs', '(max-width: 900px) 100vw, 45vw', eager=True))
    body += f'''<section class="band"><div class="wrap">
{sh("Compare", "Heat pump, gas furnace or both?", "Typical results for a 2,200 sq ft DFW home. We run the numbers for your house at the in-home visit.")}
{table(["", "AC with gas furnace", "Heat pump", "Dual fuel"], [
        ("How it heats", "Burns natural gas", "Moves heat from outdoor air", "Heat pump down to about 35°F, then gas"),
        ("Installed, better tier", ("$10,900–$12,700", "p"), ("$11,300–$13,100", "p"), ("$12,800–$14,600", "p")),
        ("Typical winter heating cost", "$310–$420", "$240–$360", "$230–$330"),
        ("Comfort", "Hot air, shorter cycles", "Steady, warm air, longer cycles", "Steady most days, hot air in a freeze"),
        ("Best for", "Homes with gas and an older electric panel", "All-electric homes, solar, most new builds", "Gas homes that want lower bills")], caption="Heating system comparison")}
<p class="small muted mt-s">Winter cost assumes typical DFW electric and gas rates and a mild-to-average winter. Sample figures for a concept site.</p>
</div></section>
<section class="band band-mist"><div class="wrap">
{sh("What to look for", "Not all heat pumps are equal in a Texas winter")}
<div class="g4">
{card("gauge", "Variable speed", "Inverter compressors ramp up and down instead of switching on and off. They hold temperature within a degree and keep heating well below freezing.")}
{card("thermometer-snowflake", "Low-temperature rating", "Look at rated capacity at 17°F and 5°F, not just SEER2. Our best tier keeps most of its capacity at 17°F.")}
{card("zap", "Right-sized heat strips", "Backup heat sized to the house, usually 5 to 10 kW, and locked out above 35°F, so it never runs when it isn’t needed.")}
{card("sliders-horizontal", "Thermostat setup", "A thermostat configured for a heat pump avoids long setbacks that force the heat strips on every morning.")}
</div></div></section>
<section class="band"><div class="wrap split">
<div>{sh("Rebates", "Utility incentives, filed for you", "Oncor’s energy efficiency programs pay incentives through participating contractors for qualifying high-efficiency heat pumps. Funding runs by program year and can run out, so we check what’s available when we quote and file the paperwork for you.")}
<div class="note warn">{ico("info")}<p><strong>Federal tax credit:</strong> the 25C energy-efficient home improvement credit ended for equipment placed in service after December 31, 2025. We’ll show you the incentives that still apply.</p></div>
<p class="mt"><a class="link" href="~/residential/financing.html#rebates">Rebates and financing {ico("arrow-right")}</a></p></div>
{photo("outdoor-units", "Outdoor heat pump units mounted on a wall", "ar-43")}
</div></section>
<section class="band band-mist"><div class="wrap">{faq([
        ("Will a heat pump keep my house warm in a freeze?", "Yes, with backup heat. A good variable-speed heat pump heats well into the low 20s; below that, heat strips or a gas furnace (dual fuel) help it out. During the 2021 storm, the homes that struggled were mostly those with undersized or disconnected backup heat."),
        ("Can I keep my gas furnace and add a heat pump?", "Yes. That’s dual fuel: the heat pump replaces your AC and handles most of the winter, and the furnace takes over in the coldest weather."),
        ("Does a heat pump cost more to run in summer?", "No. In cooling mode it is an air conditioner, and a heat pump at the same SEER2 rating costs the same to run."),
        ("What maintenance does a heat pump need?", "Two tune-ups a year, because it works in both seasons: spring for cooling, fall for heating, including a defrost test."),
    ])}</div></section>''' + cta_res('Curious what a heat pump would cost?', 'Our estimator shows installed prices in 30 seconds. The in-home visit and load calculation are free.')
    add('residential/heat-pumps.html', 'Heat pumps', 'Heat pump and dual-fuel installation and service in Dallas–Fort Worth. Compare costs with a gas furnace, what to look for, and available utility rebates.', body)


heat_pumps()


# ------------------------------------------------------------------ replacement estimator
def replacement():
    tiers = [
        ('good', 'Good', '$8,400', ['14.3–15.2 SEER2, single-stage', 'Standard blower', '10-year parts and labor', 'Programmable thermostat'], ['Variable-speed blower', 'Humidity control']),
        ('better', 'Better', '$10,900', ['16–17.5 SEER2, two-stage', 'Variable-speed blower', '10-year parts and labor', 'Wi-Fi thermostat', 'Better humidity control'], ['Variable-speed compressor']),
        ('best', 'Best', '$14,600', ['19–22 SEER2, variable-speed inverter', 'Holds temperature within 1°F', '12-year parts and labor', 'Communicating thermostat', 'Strongest dehumidification', 'Two years of Comfort Club'], []),
    ]
    tc = ''
    for k, n, p, yes, no in tiers:
        best = ' is-best' if k == 'better' else ''
        tag = '<span class="tag">Most chosen</span>' if k == 'better' else ''
        li = ''.join(f'<li>{x}</li>' for x in yes) + ''.join(f'<li class="no">{x}</li>' for x in no)
        tc += f'<div class="tier{best}">{tag}<h3>{n}</h3><div class="pr"><span>from</span><b>{p}</b></div><p class="small muted">3-ton AC with gas furnace, installed</p><ul class="ticks">{li}</ul><a class="btn{" btn-ghost" if k != "better" else ""}" href="~/residential/book.html#replace">Free in-home estimate</a></div>'
    est = f'''<div class="est" data-est>
<div class="est-in">
<div class="field"><div class="rowv"><label for="e-sq">Home size</label><output data-o="sqft" for="e-sq">2,200 sq ft</output></div><input class="range" id="e-sq" type="range" name="sqft" min="900" max="5000" step="50" value="2200"></div>
<fieldset class="field" style="border:0;padding:0;margin:0"><legend class="flabel">Stories</legend><div class="chips" style="margin-top:8px"><label class="chip"><input type="radio" name="stories" value="1" checked><span>One story</span></label><label class="chip"><input type="radio" name="stories" value="2"><span>Two stories</span></label></div></fieldset>
<fieldset class="field" style="border:0;padding:0;margin:0"><legend class="flabel">When was the house built?</legend><div class="chips" style="margin-top:8px"><label class="chip"><input type="radio" name="era" value="old"><span>Before 1990</span></label><label class="chip"><input type="radio" name="era" value="mid" checked><span>1990–2009</span></label><label class="chip"><input type="radio" name="era" value="new"><span>2010 or newer</span></label></div></fieldset>
<fieldset class="field" style="border:0;padding:0;margin:0"><legend class="flabel">System</legend><div class="opts" style="grid-template-columns:repeat(auto-fill,minmax(180px,1fr));margin-top:8px">
{opt("sys", "split", "AC + gas furnace", "Most common in DFW", "flame", checked=True)}{opt("sys", "hp", "Heat pump", "All-electric", "fan")}{opt("sys", "dual", "Dual fuel", "Heat pump + furnace", "zap")}</div></fieldset>
<fieldset class="field" style="border:0;padding:0;margin:0"><legend class="flabel">Equipment tier</legend><div class="tiersel" style="margin-top:8px">
{opt("tier", "good", "Good", "Single-stage")}{opt("tier", "better", "Better", "Two-stage", checked=True)}{opt("tier", "best", "Best", "Variable-speed")}</div></fieldset>
</div>
<div class="est-out" aria-live="polite">
<h3>Estimated installed price</h3>
<div><div class="est-big" data-o="range">$10,900–$12,700</div><p class="est-sub" data-o="tier">Better: AC with gas furnace</p></div>
<div class="est-mo"><div><b data-o="mo">$144</b><span>a month</span></div><p>at 9.99% APR for 120 months, or <b data-o="zero">$606</b> a month at 0% for 18 months</p></div>
<dl class="kv">
<div><span>Size for your home</span><b data-o="tons">3-ton</b></div>
<div><span>Efficiency</span><b data-o="seer">16–17.5 SEER2</b></div>
<div><span>Compressor</span><b data-o="stage">Two-stage</b></div>
<div><span>Warranty</span><b data-o="war">10-year parts and labor</b></div>
</dl>
<a class="btn btn-white btn-lg" href="~/residential/book.html#replace">{ico("calendar-check")}Book a free in-home estimate</a>
<p class="fine">Includes equipment, permit and inspection, new pad, line-set flush or replacement, drain and float switch, thermostat, startup and haul-away. Size is a rule-of-thumb starting point; your final size comes from a room-by-room ACCA Manual J load calculation. Payments shown with approved credit. Sample prices for a concept site.</p>
</div></div>'''
    body = page_hero(C((None, 'New systems')), 'New system estimator', 'What a new system costs in Dallas–Fort Worth, before anyone visits', 'Move the sliders and see installed prices for good, better and best equipment, with monthly payments. We confirm everything at a free in-home visit, with a written price that doesn’t change.',
                     meta=[('ruler', 'Room-by-room load calculation'), ('file-check', 'Permit and city inspection included'), ('award', '10- to 12-year parts and labor')])
    body += f'''<section class="band"><div class="wrap">{est}</div></section>
<section class="band band-mist"><div class="wrap">
{sh("Good, better, best", "Three tiers, explained without the sales pitch", "All three are quality equipment installed the same way by the same crews. The difference is how evenly they hold temperature, how well they pull humidity, and what they cost to run.", center=True)}
<div class="tiers">{tc}</div></div></section>
<section class="band"><div class="wrap split top">
<div>{sh("Included", "What every installation includes")}<p class="lead">No line items appear later. If the house needs something extra, like a new return or a bigger electrical circuit, it’s in the written price before you sign.</p></div>
<div class="card">{ticks(["ACCA Manual J load calculation, room by room", "City permit and inspection", "New outdoor pad, disconnect and whip", "Line set flushed, or replaced for A2L systems", "Nitrogen-purged brazing and pressure test", "Evacuation to 500 microns, verified", "New condensate drain and float switch", "Thermostat installed and set up", "Airflow and charge verified at startup", "Old equipment recovered and recycled", "Warranty registered in your name", "Follow-up visit within 30 days"], "ticks two")}</div>
</div></section>
<section class="band band-navy on-dark"><div class="wrap">
{sh("Install day", "Most replacements take one day")}
{flow([("7:30 am", "Crew arrives", "Floor protection down, power and gas off, old equipment recovered."), ("9:00 am", "Out with the old", "Refrigerant recovered to EPA rules, old units removed."), ("11:00 am", "In with the new", "New pad, outdoor unit, coil and furnace or air handler set and connected."), ("2:00 pm", "Startup", "Leak test, evacuation, charge by weight and readings, airflow verified."), ("4:00 pm", "Walk-through", "Thermostat, filter and warranty explained; attic left cleaner than we found it.")])}
</div></section>
<section class="band"><div class="wrap">{faq([
        ("Why do your prices show ranges?", "Access, the size of the house and what the ducts need all affect price. At the in-home visit, your range becomes one written number, and that number doesn’t change."),
        ("Do I really need a load calculation?", "Yes. About half the systems we replace in DFW are oversized, which causes short-cycling, clammy air and uneven rooms. A Manual J tells us the right size for your house, not your neighbor’s."),
        ("What about the new refrigerant?", "New systems use A2L refrigerants such as R-454B. Our installers are certified for them, and we replace or flush line sets as the manufacturer requires."),
        ("Can I replace just the outdoor unit?", "Rarely. A new outdoor unit has to match the indoor coil and refrigerant to work and keep its warranty. We’ll quote a matched system."),
        ("How soon can you install?", "Usually within three to five days of approval, and next-day when a system has failed in summer heat."),
    ])}</div></section>''' + cta_res('Ready for a firm price?', 'Book a free in-home estimate. One visit, about an hour, with a written price you can take to anyone.')
    add('residential/replacement.html', 'New system estimator', 'Estimate the installed price of a new air conditioner, furnace or heat pump in Dallas–Fort Worth. Good, better and best ranges with monthly payments.', body)


replacement()


# ------------------------------------------------------------------ ductless
def ductless():
    body = page_hero(C((None, 'Ductless mini-splits')), 'Ductless mini-splits', 'Cooling and heating for rooms the main system can’t reach', 'Garage gyms, converted attics, sunrooms and additions. A mini-split heats and cools one space on its own, quietly, with no ductwork.',
                     actions=f'<a class="btn btn-lg" href="~/residential/book.html#replace">Free in-home estimate</a>',
                     media=img('wall-unit', 'Ductless mini-split indoor unit mounted high on a white wall', '(max-width: 900px) 100vw, 45vw', eager=True))
    body += f'''<section class="band"><div class="wrap">
{sh("Where it fits", "The rooms we put mini-splits in most")}
<div class="g4">{card("dumbbell", "Garages and gyms", "A garage in July can pass 110°F. An 18,000 BTU heat pump makes it usable year-round.")}{card("house-plus", "Additions", "Extending the main system often overloads it. A mini-split handles the new space on its own.")}{card("sun", "Sunrooms", "Glass rooms swing 30 degrees a day. Inverter systems keep up without overcooling.")}{card("layers", "Bonus rooms and attics", "Upstairs rooms the main system never quite reaches.")}</div></div></section>
<section class="band band-mist"><div class="wrap split top">
<div>{sh("Prices", "Typical installed prices", "Includes the outdoor unit, indoor heads, line sets in a painted cover, electrical circuit, permit and startup.")}</div>
{table(["System", "Typical price"], [("Single zone, 9,000–12,000 BTU", ("$4,800–$6,900", "p")), ("Single zone, 18,000–24,000 BTU", ("$5,900–$8,400", "p")), ("Two zones", ("$9,500–$13,500", "p")), ("Three zones", ("$12,500–$17,500", "p")), ("Four zones", ("$15,500–$21,000", "p")), ("Mini-split cleaning, per head", ("$195", "p"))], caption="Mini-split prices")}
</div></section>
<section class="band"><div class="wrap">{faq([
        ("Do mini-splits heat, too?", "Yes. They’re heat pumps, and the models we install heat efficiently well below freezing."),
        ("How often do they need cleaning?", "Rinse the filters monthly in summer. The indoor coil and blower wheel need a professional cleaning every year or two, or they grow mold and lose airflow."),
        ("Where does the outdoor unit go?", "On a pad or wall bracket within about 50 feet of the indoor heads. We route line sets in a cover painted to match your brick or siding."),
    ])}</div></section>''' + cta_res('A room that never gets comfortable?', 'Book a free visit. We’ll measure the room and tell you whether a mini-split or a duct fix is the right answer.')
    add('residential/ductless.html', 'Ductless mini-splits', 'Ductless mini-split heat pumps for garages, additions, sunrooms and bonus rooms in Dallas–Fort Worth. Typical installed prices and what to expect.', body)


ductless()


# ------------------------------------------------------------------ indoor air quality
def iaq():
    body = page_hero(C((None, 'Indoor air quality')), 'Indoor air quality', 'Cleaner, drier air for allergy season and muggy summers', 'Oak and cedar pollen, ozone days and sticky spring humidity are part of life in North Texas. The right filter, dehumidifier or fresh-air system makes the inside of your house the exception.',
                     actions=f'<a class="btn btn-lg" href="~/residential/book.html#iaq">Book an air quality visit</a>',
                     media=img('family-bright', 'Family relaxing in a bright, airy bedroom', '(max-width: 900px) 100vw, 45vw', eager=True))
    body += f'''<section class="band"><div class="wrap">
{sh("Problems and fixes", "Start with the symptom")}
{table(["What you notice", "Usually the fix", "Typical price"], [
        ("Dust on furniture a day after cleaning", "Seal return ducts; 4- or 5-inch media filter cabinet", ("$545–$795", "p")),
        ("Allergies worse inside than out", "MERV 11–13 media filter, sealed filter slot", ("$545–$795", "p")),
        ("House feels clammy at 74°F", "Whole-home dehumidifier, or a variable-speed system", ("$2,650–$3,600", "p")),
        ("Musty smell when the AC starts", "Coil and drain cleaning; UV light at the coil", ("$595–$895", "p")),
        ("Stuffy air, odors linger", "Energy recovery ventilator (ERV) for fresh air", ("$2,900–$4,200", "p")),
        ("Dry skin and static in winter", "Bypass or steam humidifier", ("$950–$1,900", "p"))], caption="Air quality fixes")}
</div></section>
<section class="band band-mist"><div class="wrap split top">
<div>{sh("Filters", "What MERV numbers actually mean")}<p class="lead">Higher isn’t always better: a thick high-MERV filter in a slot built for a 1-inch filter can choke airflow. We match the filter to the system and test static pressure before and after.</p></div>
{table(["Rating", "Catches", "Good for"], [("MERV 4–6", "Lint, large dust", "Protecting the equipment only"), ("MERV 8", "Pollen, dust mites, mold spores", "Most homes, changed every 30–60 days"), ("MERV 11", "Fine dust, pet dander", "Pets and seasonal allergies"), ("MERV 13", "Smoke, many bacteria and virus carriers", "Asthma and allergies, with a media cabinet")], caption="Filter ratings")}
</div></section>
<section class="band"><div class="wrap">
{sh("Humidity", "Why 50% matters more than 72°F")}
<div class="g3">{card("droplets", "Too humid", "Above 60% indoor humidity, dust mites and mold thrive and the house feels warm at any setting. Common in DFW springs and in homes with oversized AC.")}{card("gauge", "Just right", "40 to 50% is the comfort sweet spot. You can set the thermostat 2 degrees higher and feel the same.")}{card("wind", "Too dry", "Below 30% in a cold snap: dry skin, static and cracked wood floors. A humidifier fixes it.")}</div>
</div></section>
<section class="band band-mist"><div class="wrap">{faq([
        ("Do air purifiers in the duct work?", "Some do. We install proven media filtration and UV for the coil. We don’t sell ionizers that create ozone, and we’ll tell you honestly when a portable HEPA purifier in a bedroom is the better buy."),
        ("Is duct cleaning worth it?", "Sometimes: after a remodel, a rodent problem or visible mold. For ordinary dust, sealing the return and upgrading the filter does more. We’ll inspect with a camera before recommending it."),
        ("How do I know my humidity?", "Many smart thermostats show it. We leave a small humidity monitor after every air quality visit."),
    ])}</div></section>''' + cta_res('Breathe easier at home', 'Book an air quality visit. We test humidity, static pressure and filter fit, then recommend what will actually help.')
    add('residential/air-quality.html', 'Indoor air quality', 'Indoor air quality for Dallas–Fort Worth homes: media filters, whole-home dehumidifiers, UV lights, fresh-air ventilation and humidifiers, with typical prices.', body)


iaq()


# ------------------------------------------------------------------ ducts, zoning, thermostats
def ducts():
    body = page_hero(C((None, 'Ducts, zoning and thermostats')), 'Ducts, zoning and thermostats', 'Most comfort problems in DFW homes live in the attic', 'Hot upstairs bedrooms, rooms that never cool and high bills are usually airflow problems, not equipment problems. We test, seal, reroute and zone so the air goes where you live.',
                     actions=f'<a class="btn btn-lg" href="~/residential/book.html#other">Book a duct test</a>',
                     media=img('thermostat', 'Smart thermostat on a white wall', '(max-width: 900px) 100vw, 45vw', eager=True))
    body += f'''<section class="band"><div class="wrap split">
<div>{sh("Ducts", "Your ducts sit in the hottest room of the house", "Most DFW ducts are flex duct in an attic that passes 140°F in July. Leaks, crushed runs and missing insulation there cost cooling you’re already paying for.")}
{ticks(["The current energy code allows new-home ducts to leak no more than 4 cubic feet per minute per 100 sq ft at test pressure", "Older DFW homes we test often leak three to five times that", "Sealing with mastic and insulating to R-8 typically cuts cooling costs 10–20%"])}</div>
{spec([("Duct leakage test", "$295, written report"), ("Mastic sealing", "$950–$2,200"), ("Replace one supply run", "$325–$495"), ("Add a return", "$650–$1,200"), ("Full duct replacement", "$4,800–$9,500"), ("Attic insulation top-up", "Quoted by area")])}
</div></section>
<section class="band band-mist"><div class="wrap">
{sh("Zoning", "Upstairs and downstairs at the temperature you choose")}
<div class="g3">{card("layers", "How it works", "Motorized dampers in the ducts, a thermostat per zone, and a control panel that sends air only where it’s called for.")}{card("house", "Best for", "Two-story homes on one system, rooms over the garage, and houses with a west-facing wall of glass.")}{card("badge-dollar-sign", "Typical price", "$2,400–$4,200 for two zones on an existing system; best paired with a two-stage or variable-speed unit.")}</div>
</div></section>
<section class="band"><div class="wrap split">
{photo("duct-dark", "Exposed round ductwork against a dark ceiling", "ar-43")}
<div>{sh("Thermostats", "A thermostat set up for your system", "We install and configure smart thermostats for heat pumps, dual fuel and multi-stage systems, including the settings that matter: heat-strip lockout, dehumidify-on-cool and the right cycle rate.")}
{ticks(["Installed and set up: $295–$495 plus the thermostat", "Bring your own, or choose one of ours", "Check eligibility for Oncor smart thermostat programs"])}</div>
</div></section>''' + cta_res('Rooms that won’t cooperate?', 'A duct test shows exactly where the air is going. Book one, and we’ll walk you through the results.')
    add('residential/ductwork.html', 'Ducts, zoning and thermostats', 'Attic duct testing, sealing and replacement, zoning for two-story homes, and smart thermostat installation in Dallas–Fort Worth.', body)


ducts()


# ------------------------------------------------------------------ pricing
def pricing():
    rows = []
    for r in PRICES:
        if isinstance(r, str):
            rows.append(r)
        else:
            a, b, c, d = r
            rows.append((f'{a}' + (f'<small>{d}</small>' if d else ''), (b, 'p'), (c, 'p')))
    body = page_hero(C((None, 'Price guide')), 'Price guide', 'Our prices, published', 'Typical prices for common repairs and services in Dallas–Fort Worth in 2026. We price by the job, not the hour, and your exact price is written down before we start.',
                     meta=[('receipt', 'Flat price per job'), ('badge-check', 'Comfort Club saves 15%'), ('file-check', 'Written before work starts')])
    body += f'''{subnav([("guide", "Price guide"), ("how", "How we price"), ("systems", "New systems"), ("faq", "Questions")])}
<section class="band" id="guide"><div class="wrap">
<div class="sh-row">{sh("Price guide", "Search the price guide")}<div class="field" style="min-width:min(100%,340px)"><label for="ps">Search jobs</label><input id="ps" class="inp" type="search" placeholder="e.g. capacitor, drain, filter" data-search="ptab" data-none="pnone"></div></div>
<div id="ptab-wrap">{table(["Job", "Typical price", "Comfort Club"], rows).replace('<table class="tbl stack">', '<table class="tbl stack" id="ptab">')}</div>
<p id="pnone" class="note mt" hidden>{ico("search")}<span>Nothing matches that search. Call {TEL_RES[0]} and we’ll give you a price range on the phone.</span></p>
<p class="small muted mt-s">Prices include parts, labor and our 2-year repair warranty. Sample prices for a concept site.</p>
</div></section>
<section class="band band-mist" id="how"><div class="wrap">
{sh("How we price", "Four rules we don’t bend")}
<div class="g4">{card("receipt", "By the job", "A price per repair, set from our cost data, not an hourly meter that rewards a slow technician.")}{card("file-check", "Written first", "You see the price on a tablet and approve it before work starts. It doesn’t change.")}{card("scale", "Options, not pressure", "Where there’s a choice, like repair versus replace, you see both with prices.")}{card("badge-check", "Members save", "Comfort Club members get 15% off every repair and never pay the diagnostic fee.")}</div>
</div></section>
<section class="band" id="systems"><div class="wrap split top">
<div>{sh("New systems", "Typical installed replacement prices", "For a 3-ton system, installed with permit. Your home’s size and layout move the price; the estimator shows yours.")}<a class="btn" href="~/residential/replacement.html">{ico("calculator")}Open the estimator</a></div>
{table(["System", "Good", "Better", "Best"], [("AC with gas furnace", ("$8,400", "p"), ("$10,900", "p"), ("$14,600", "p")), ("Heat pump with air handler", ("$8,800", "p"), ("$11,300", "p"), ("$15,000", "p")), ("Dual fuel", ("$10,300", "p"), ("$12,800", "p"), ("$16,500", "p")), ("AC only (keep furnace)", ("$5,900", "p"), ("$7,600", "p"), ("$10,400", "p"))], caption="Replacement prices from")}
</div></section>
<section class="band band-mist" id="faq"><div class="wrap">{faq([
        ("Why ranges instead of one price?", "The same repair takes longer on a unit in a tight attic than on one in a closet, and parts differ by brand. Your technician gives you one exact price before starting."),
        ("Is there a trip charge?", "The $89 diagnostic covers the visit and is waived when you go ahead with the repair. There are no separate trip, fuel or truck charges."),
        ("What if the repair doesn’t fix it?", "If a repair we made doesn’t solve the problem we quoted it for, we make it right at no charge, and every repair is warranted for two years."),
        ("Do you match other quotes?", "We don’t match prices, but we will review another company’s quote line by line for free, and tell you whether it’s fair."),
    ])}</div></section>''' + cta_res()
    add('residential/pricing.html', 'Price guide', 'Published prices for heating and air conditioning repairs in Dallas–Fort Worth: diagnostic fee, common repairs, air quality, ducts and new systems.', body)


pricing()


# ------------------------------------------------------------------ comfort club
def club():
    plans = [
        ('essential', 'Essential', '16.95', False, ['Spring AC and fall heating tune-ups', '15% off every repair', 'Priority scheduling', 'After-hours visits at the standard $89', '2-year repair warranty'], ['Diagnostic fee waived', 'Drain-line treatment', 'Repair coverage']),
        ('plus', 'Plus', '24.95', True, ['Everything in Essential', '20% off every repair', 'Diagnostic fee always waived', 'Drain-line treatment each visit', 'Filters delivered four times a year'], ['Repair coverage']),
        ('total', 'Total', '39.95', False, ['Everything in Plus', 'Covered repairs: parts and labor, $0', 'No after-hours fees at all', '$500 credit toward a new system', 'Annual duct and attic inspection'], []),
    ]
    tc = ''
    for k, n, p, best, yes, no in plans:
        li = ''.join(f'<li>{x}</li>' for x in yes) + ''.join(f'<li class="no">{x}</li>' for x in no)
        tc += f'<div class="tier{" is-best" if best else ""}" data-plan="{k}">{"<span class=tag>Most popular</span>" if best else ""}<h3>{n}</h3><div class="pr"><b data-price>${p}</b><span data-per>/month</span></div><p class="small muted">For <span data-o="n">1 system</span></p><ul class="ticks">{li}</ul><a class="btn{"" if best else " btn-ghost"}" href="#join" data-pick="{k}">Choose {n}</a></div>'
    tune = ['Refrigerant charge by superheat and subcooling', 'Temperature split and static pressure', 'Capacitors and contactors tested', 'Condenser coil rinsed', 'Drain flushed, float switch tested', 'Heat exchanger inspected (gas)', 'Flame sensor and burners cleaned', 'CO tested in flue and living space', 'Heat-strip amp draw (electric)', 'Defrost test (heat pumps)', 'Thermostat calibrated', 'Report with every reading']
    body = page_hero(C((None, 'Comfort Club')), 'Comfort Club', 'Two tune-ups a year, priority service, and lower repair bills', '14,200 North Texas households are members. Your system gets checked before each season, and when something does break, you go to the front of the line.',
                     media=img('home-stone', 'Stone and stucco house with landscaping under a bright sky', '(max-width: 900px) 100vw, 45vw', eager=True),
                     meta=[('calendar-check', 'Spring and fall tune-ups'), ('percent', '15–20% off repairs'), ('clock', 'Priority scheduling')])
    body += f'''<section class="band"><div class="wrap" data-club id="club">
<div class="sh-row">{sh("Plans", "Choose a plan")}
<div style="display:grid;gap:14px;min-width:min(100%,360px)">
<div class="field"><div class="rowv"><label for="c-n">Systems in your home</label><output data-o="n" for="c-n">1 system</output></div><input class="range" id="c-n" type="range" name="systems" min="1" max="4" step="1" value="1"></div>
<div class="toggle" role="group" aria-label="Billing" data-toggle="club"><button type="button" data-v="mo" aria-pressed="true">Monthly</button><button type="button" data-v="yr" aria-pressed="false">Yearly, 1 month free</button></div>
</div></div>
<div class="tiers">{tc}</div>
<p class="small muted mt">Each additional system adds $8 (Essential), $11 (Plus) or $19 (Total) a month. Cancel any time. Total covers repairs on systems we’ve inspected and found in working order, up to 15 years old. Sample prices for a concept site.</p>
</div></section>
<section class="band band-mist"><div class="wrap split top">
<div>{sh("The tune-up", "What we actually do on a Comfort Club visit", "Each tune-up takes about 75 minutes per system. You get a report with every reading, so you can see the system’s condition change year to year.")}</div>
<div class="card">{ticks(tune, "ticks two")}</div>
</div></section>
<section class="band" id="join"><div class="wrap split top">
<div>{sh("Join", "Sign up in two minutes", "We’ll call to schedule your first tune-up. Your membership starts the day you join, including the repair discount.")}
<div class="note">{ico("info")}<p><strong>Already booked a repair?</strong> Join before the technician leaves and the discount applies to today’s work.</p></div></div>
<div class="panel"><form class="form" data-form action="~/forms/submit.php" method="post" novalidate data-ok-head="Welcome to the Comfort Club." data-ok="We’ll call within one business day to schedule your first tune-up.">
{hidden_bits("comfort-club")}
<div class="fgrid">
{select("plan", "Plan", [("essential", "Essential"), ("plus", "Plus"), ("total", "Total")])}
{select("systems", "Systems", [("1", "1 system"), ("2", "2 systems"), ("3", "3 systems"), ("4", "4 systems")])}
{field("name", "Name", auto="name")}
{field("phone", "Phone", "tel", auto="tel")}
{field("address", "Service address", auto="street-address", full=True)}
{field("zip", "ZIP code", attrs='inputmode="numeric" maxlength="5" pattern="[0-9]{5}" title="Enter a 5-digit ZIP code."')}
{select("billing", "Billing", [("monthly", "Monthly"), ("yearly", "Yearly")])}
{field("email", "Email", "email", auto="email", full=True)}
{consent()}
</div>
<button class="btn btn-lg" type="submit">Join the Comfort Club</button>
<div class="form-msg" role="status" aria-live="polite"></div>
</form></div></div></section>
<section class="band band-mist"><div class="wrap">{faq([
        ("Is there a contract?", "No. Membership renews monthly or yearly, and you can cancel by phone any time."),
        ("What does Total cover?", "Parts and labor for repairs to covered components on systems up to 15 years old that we’ve inspected and found working when you join. Refrigerant, ductwork and full equipment replacement aren’t covered; we list everything on the agreement."),
        ("When are tune-ups scheduled?", "AC tune-ups March through May, heating tune-ups September through November. We call you; you pick the window."),
        ("Does it transfer if I sell my home?", "Yes. Plans transfer to the new owner at no charge, which buyers like to see."),
    ])}</div></section>''' + cta_res('Questions about a plan?', 'Call and a customer care specialist will help you pick the right one.')
    add('residential/comfort-club.html', 'Comfort Club maintenance plans', 'Conlee Comfort Club HVAC maintenance plans: two tune-ups a year, priority service, 15–20% off repairs and optional repair coverage. Compare plans and prices.', body)


club()


# ------------------------------------------------------------------ financing
def financing():
    calc = f'''<div class="est" data-fin>
<div class="est-in">
<div class="field"><div class="rowv"><label for="fa">Project amount</label><output data-o="amount" for="fa">$11,000</output></div><input class="range" id="fa" type="range" name="amount" min="2000" max="30000" step="100" value="11000"></div>
<div class="field"><label for="fp">Plan</label><select id="fp" name="plan"><option value="0|18|0% APR for 18 months">0% APR for 18 months, equal payments</option><option value="7.99|60|7.99% APR for 60 months">7.99% APR for 60 months</option><option value="9.99|120|9.99% APR for 120 months" selected>9.99% APR for 120 months</option></select></div>
<p class="hint">With approved credit through our lending partners. Rates and terms here are examples for a concept site.</p>
</div>
<div class="est-out" aria-live="polite"><h3>Estimated monthly payment</h3><div class="est-big" data-o="mo">$145</div><p class="est-sub" data-o="term">9.99% APR for 120 months</p>
<dl class="kv"><div><span>Total of payments</span><b data-o="total">$17,437</b></div><div><span>Interest</span><b data-o="int">$6,437</b></div></dl>
<a class="btn btn-white btn-lg" href="~/residential/book.html#replace">Book a free estimate</a></div></div>'''
    body = page_hero(C((None, 'Financing and rebates')), 'Financing and rebates', 'Comfort now, paid over time', 'Three financing plans, a two-minute application with no effect on your credit score to see what you qualify for, and utility rebates we file for you.',
                     meta=[('percent', '0% for 18 months'), ('credit-card', 'Payments from $105 a month'), ('file-check', 'Rebates filed for you')])
    body += f'''<section class="band"><div class="wrap">{sh("Calculator", "See your monthly payment")}{calc}</div></section>
<section class="band band-mist"><div class="wrap">
{sh("Plans", "Pick the plan that fits")}
<div class="g3">{card("percent", "0% APR for 18 months", "Equal monthly payments, no interest. Best if you can pay it off in a year and a half.")}{card("calendar", "7.99% APR for 60 months", "A middle path: lower payments than 18 months, less interest than ten years.")}{card("credit-card", "9.99% APR for 120 months", "The lowest monthly payment. No prepayment penalty, so pay it off early if you like.")}</div>
<h3 class="mt-l" style="font-size:22px;margin-bottom:6px">How financing works</h3>
{flow([("2 minutes", "Apply", "Online or on the technician’s tablet. Checking your options doesn’t affect your credit score."), ("Same visit", "Decision", "Most decisions come back in under a minute."), ("Install day", "Nothing due", "Your first payment is due about 30 days after the installation.")])}
</div></section>
<section class="band" id="rebates"><div class="wrap split top">
<div>{sh("Rebates", "Incentives we check and file for you", "Rebates change by program year and some run out of funds. We check what applies when we quote, show it on your price, and file the paperwork.")}</div>
<div class="stack">
<div class="card"><h3>Oncor energy efficiency programs</h3><p>Oncor, the electric delivery utility for most of DFW, pays incentives through participating contractors for qualifying high-efficiency air conditioners and heat pumps, and offers a program for income-qualified households. Program years typically run from late winter until funds are committed.</p></div>
<div class="card"><h3>Manufacturer promotions</h3><p>Seasonal factory rebates on select equipment, usually in spring and fall. We apply them automatically.</p></div>
<div class="card"><h3>Federal tax credit: ended</h3><p>The 25C energy-efficient home improvement credit doesn’t apply to equipment placed in service after December 31, 2025. Be wary of any quote that still counts it.</p></div>
</div></div></section>
<section class="band band-mist"><div class="wrap">{faq([
        ("Does applying hurt my credit?", "Checking your options uses a soft inquiry and doesn’t affect your score. If you accept a plan, the lender does a full credit check."),
        ("Can I finance a repair?", "Yes, for repairs over $1,000, such as a coil or compressor replacement."),
        ("Can I pay off early?", "Yes. None of our plans have prepayment penalties."),
    ])}</div></section>''' + cta_res('Want a firm price to finance?', 'Book a free in-home estimate. We’ll show financing and rebates on the same page as the price.')
    add('residential/financing.html', 'Financing and rebates', 'HVAC financing for Dallas–Fort Worth homeowners: 0% for 18 months, low monthly payments, a payment calculator, and Oncor rebates filed for you.', body)


financing()


# ------------------------------------------------------------------ emergency
def emergency():
    q1 = ''.join(opt('t1', v, t, s, i) for v, t, s, i in [
        ('gas', 'I smell gas', 'Rotten-egg or sulfur smell', 'flame'), ('co', 'CO alarm is sounding', 'Carbon monoxide detector', 'siren'),
        ('water', 'Water is leaking', 'Through a ceiling or from the unit', 'droplets'), ('cool', 'No cooling', 'Hot house, system not keeping up', 'thermometer-sun'),
        ('heat', 'No heat', 'Cold house, system not heating', 'thermometer-snowflake')])
    q2 = ''.join(opt('t2', v, t, s) for v, t, s in [('yes', 'Yes', 'Infant, older adult, medical condition, or extreme heat or cold'), ('no', 'No', 'Everyone is safe and comfortable enough for now')])
    body = page_hero(C((None, '24/7 emergency')), '24/7 emergency service', 'A person answers at any hour, and a technician is on the way', 'Nights, weekends and holidays, all year. If it’s urgent, call; it’s faster than any form.',
                     actions=f'<a class="btn btn-lg" href="tel:{TEL_RES[1]}">{ico("phone")}Call {TEL_RES[0]}</a><a class="btn btn-ghost btn-lg" href="#triage">Is this an emergency?</a>',
                     bg=('fleet-night', 'Conlee service vans parked at night, ready for after-hours calls'))
    body += f'''<section class="band" id="triage"><div class="wrap split top">
<div>{sh("Quick check", "Is this an emergency?", "Answer two questions and we’ll tell you what to do right now.")}
<div class="note">{ico("info")}<p><strong>After-hours visits</strong> after 8 pm, Sundays before 11 am and holidays are $189, which covers the diagnosis. Comfort Club members pay the standard $89.</p></div></div>
<div class="triage" data-triage>
<fieldset data-q="1"><legend>What’s happening?</legend><div class="opts">{q1}</div></fieldset>
<fieldset data-q="2" hidden><legend>Is anyone at risk from the heat or cold?</legend><div class="opts">{q2}</div></fieldset>
<div class="triage-out" data-o="result" aria-live="polite" hidden></div>
</div></div></section>
<section class="band band-mist"><div class="wrap">
{sh("While you wait", "What to do before we arrive")}
<div class="g3">{card("thermometer-sun", "In the heat", "Close blinds on sunny windows, run ceiling fans, stay on the lowest floor and drink water. Check on older neighbors.")}{card("thermometer-snowflake", "In the cold", "Close doors to unused rooms, open cabinet doors under sinks on outside walls, and use space heaters only with 3 feet of clearance.")}{card("droplets", "With a leak", "Turn the system off at the thermostat, set out towels and a bucket, and don’t walk on the attic drywall to reach the unit.")}</div>
</div></section>''' + cta_res('Call now, any hour', 'A dispatcher answers 24 hours a day, 365 days a year.')
    add('residential/emergency.html', '24/7 emergency HVAC service', '24/7 emergency heating and air conditioning service in Dallas–Fort Worth. A quick check to decide what to do now, after-hours fees, and safety advice.', body)


emergency()


# ------------------------------------------------------------------ service area
def area():
    groups = [
        ('Dallas County', 'Dallas, Addison, Balch Springs, Carrollton, Cedar Hill, Coppell, DeSoto, Duncanville, Farmers Branch, Garland, Grand Prairie, Highland Park, Irving, Lancaster, Mesquite, Richardson, Rowlett, Sachse, University Park'),
        ('Tarrant County', 'Fort Worth, Arlington, Bedford, Colleyville, Euless, Grapevine, Haltom City, Hurst, Keller, Mansfield, North Richland Hills, Southlake, Watauga'),
        ('Collin County', 'Allen, Anna, Celina, Frisco, McKinney, Melissa, Murphy, Plano, Princeton, Prosper, Wylie'),
        ('Denton County', 'Argyle, Denton, Flower Mound, Highland Village, Lewisville, Little Elm, The Colony, Trophy Club'),
        ('Rockwall County', 'Fate, Heath, Rockwall, Royse City'),
        ('Edge of our area (call to confirm)', 'Burleson, Forney, Midlothian, Waxahachie, Weatherford'),
    ]
    ar = ''.join(f'<section><h3>{g}</h3><ul>' + ''.join(f'<li>{c.strip()}</li>' for c in cs.split(',')) + '</ul></section>' for g, cs in groups)
    body = page_hero(C((None, 'Service area')), 'Service area', 'Across Dallas–Fort Worth, from three service centers', 'Garland covers Dallas County and the east side, Fort Worth covers Tarrant County and the west, and Frisco covers Collin and Denton. The closest available truck takes your call.')
    body += f'''<section class="band"><div class="wrap split">
<div>{sh("Check your ZIP", "Are you in our area?")}
<form class="zipr" data-zipcheck action="#" novalidate><label class="sr" for="sa-zip">ZIP code</label><input class="inp" id="sa-zip" name="zip" inputmode="numeric" maxlength="5" placeholder="Enter your ZIP" autocomplete="postal-code"><button class="btn btn-navy" type="submit">Check</button></form>
<p class="zip-msg" aria-live="polite" style="margin-top:10px"></p>
<div class="g3 mt" style="gap:10px">
<div class="loc"><b>Garland</b><span>Dallas, Rockwall and the east side</span></div>
<div class="loc"><b>Fort Worth</b><span>Tarrant, Parker and Johnson</span></div>
<div class="loc"><b>Frisco</b><span>Collin and Denton</span></div>
</div></div>
{D.map_fig()}
</div></section>
<section class="band band-mist"><div class="wrap">{sh("Cities", "Cities and towns we serve")}<div class="areas">{ar}</div></div></section>''' + cta_res()
    add('residential/service-area.html', 'Service area', 'Conlee HVAC serves Dallas, Tarrant, Collin, Denton and Rockwall counties from service centers in Garland, Fort Worth and Frisco. Check your ZIP code.', body)


area()


# ------------------------------------------------------------------ reviews
def reviews():
    bars = ''.join(f'<div><span>{n} stars</span><i><b style="width:{w}%">{w}%</b></i><span>{w}%</span></div>' for n, w in ((5, 92), (4, 6), (3, 1), (2, 0), (1, 1)))
    items = ''.join(review(q, n, w, t, s, c) for q, n, w, t, s, c in REVIEWS)
    f = [('all', 'All'), ('cool', 'Cooling'), ('heat', 'Heating'), ('install', 'New systems'), ('club', 'Comfort Club'), ('iaq', 'Air quality'), ('emergency', 'Emergency'), ('pm', 'Property managers')]
    fb = ''.join(f'<button type="button" data-v="{v}">{t}</button>' for v, t in f)
    body = page_hero(C((None, 'Reviews')), 'Reviews', 'What 6,800 North Texas customers say', 'Reviews from Google and from the follow-up survey every customer receives. We read every one, and a manager calls anyone who gives us less than five stars.')
    body += f'''<section class="band"><div class="wrap">
<div class="split" style="margin-bottom:40px"><div class="rating"><b>4.9</b><div><div class="stars" style="color:#E8A200;font-size:22px;letter-spacing:2px">★★★★★</div><p class="muted">6,800 reviews</p></div></div><div class="bars">{bars}</div></div>
<div class="filters" data-filter="#revs .rev" data-count="rcount" role="group" aria-label="Filter reviews">{fb}</div>
<p class="sr" id="rcount" aria-live="polite"></p>
<div class="g3" id="revs">{items}</div>
</div></section>''' + cta_res('Join them', 'Book online in two minutes, and see why customers stay for decades.')
    add('residential/reviews.html', 'Reviews', 'Customer reviews of Conlee HVAC from Dallas–Fort Worth homeowners and property managers: 4.9 stars from 6,800 reviews.', body)


reviews()


# ------------------------------------------------------------------ property managers
def pm():
    body = page_hero(C((None, 'Property managers')), 'Property managers and builders', 'HVAC for rental portfolios, without the phone tag', 'We schedule directly with tenants, stay under your not-to-exceed, and put photos and readings on every invoice. One account for every door you manage across DFW.',
                     actions=f'<a class="btn btn-lg" href="#setup">Set up an account</a><a class="btn btn-ghost btn-lg" href="tel:{TEL_RES[1]}">{ico("phone")}{TEL_RES[0]}</a>',
                     media=img('townhomes', 'Row of new two-story townhomes with garages', '(max-width: 900px) 100vw, 45vw', eager=True))
    body += f'''<section class="band"><div class="wrap">{stats([("2,900", "Rental homes under our accounts"), ("2 hr", "No-cooling response for at-risk tenants"), ("100%", "Invoices with photos and readings"), ("$0", "Work above your NTE without approval")])}</div></section>
<section class="band band-mist"><div class="wrap">
{sh("How it works", "Built around the way you already work")}
<div class="g3">
{card("users", "Tenant scheduling", "Send us the work order; we contact the tenant, confirm a window and text them the technician’s photo. You get updates, not phone calls.")}
{card("badge-dollar-sign", "Not-to-exceed limits", "Set an NTE per property or per job. Anything over it waits for your approval, with photos and a written quote.")}
{card("camera", "Photos on every invoice", "Before and after photos, nameplate, readings and the cause, attached to every invoice in your portal or by email.")}
{card("clipboard-check", "Make-ready inspections", "Pre-lease system checks with a pass, fix or replace report and prices, usually within 48 hours.")}
{card("receipt", "Portfolio pricing", "Volume pricing on repairs and replacements, consolidated monthly invoicing, and W-9 and COI on file.")}
{card("cpu", "Software you use", "Work orders by email, or from your property management platform. Invoices formatted to drop straight into it.")}
</div></div></section>
<section class="band" id="setup"><div class="wrap split top">
<div>{sh("Set up an account", "Takes one call", "Tell us about your portfolio, and an account manager will call within one business day to set NTEs, billing and contacts.")}
{ticks(["Single-family rentals and small multifamily", "HOAs and community associations", "Home builders’ warranty service", "Relocation and corporate housing"])}</div>
<div class="panel"><form class="form" data-form action="~/forms/submit.php" method="post" novalidate data-ok-head="Thanks. An account manager will call you." data-ok="Expect a call within one business day to set up NTEs, billing and contacts.">
{hidden_bits("property-manager")}
<div class="fgrid">
{field("company", "Company", auto="organization", full=True)}
{field("name", "Your name", auto="name")}
{field("phone", "Phone", "tel", auto="tel")}
{field("email", "Email", "email", auto="email", full=True)}
{select("doors", "Homes or units managed", [("under-50", "Under 50"), ("50-250", "50–250"), ("250-1000", "250–1,000"), ("1000+", "Over 1,000")])}
{select("software", "Property management software", [("appfolio", "AppFolio"), ("buildium", "Buildium"), ("yardi", "Yardi"), ("rentmanager", "Rent Manager"), ("other", "Other or none")], opt=True)}
{field("notes", "Anything we should know?", "textarea", opt=True, full=True)}
{consent()}
</div>
<button class="btn btn-lg" type="submit">Request account setup</button>
<div class="form-msg" role="status" aria-live="polite"></div>
</form></div></div></section>''' + cta_res('Tenant without cooling right now?', 'Call the 24/7 line and give us the property address. We’ll handle the tenant from there.')
    add('residential/property-managers.html', 'Property managers', 'HVAC service for property managers, HOAs and builders in Dallas–Fort Worth: tenant scheduling, not-to-exceed limits, photos on every invoice and portfolio pricing.', body)


pm()
