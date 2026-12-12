"""Hand-drawn SVG system diagrams for the Conlee HVAC concept site."""

LN = '#5A7398'   # drawing line
F1 = '#0E2A4F'   # panel fill
F2 = '#143766'   # equipment fill
HL = '#8FA9CF'   # highlight line


def hot(x, y, label, note=None, cool=None, heat=None):
    attrs = f' data-note="{note}"' if note else ''
    if cool:
        attrs += f' data-cool="{cool}"'
    if heat:
        attrs += f' data-heat="{heat}"'
    return (f'<g class="hot" tabindex="0" role="button" aria-label="{label}"{attrs}>'
            f'<circle cx="{x}" cy="{y}" r="17" fill="transparent"/><circle class="p" cx="{x}" cy="{y}" r="11"/>'
            f'<path d="M{x-5} {y}h10M{x} {y-5}v10" stroke="#fff" stroke-width="2.2" stroke-linecap="round" pointer-events="none"/></g>')


def frame(title, toggle, svg, note, label):
    t = ''
    if toggle:
        t = ('<div class="toggle" role="group" aria-label="Mode" data-toggle="{id}">'
             '<button type="button" data-v="cool" aria-pressed="true">Cooling</button>'
             '<button type="button" data-v="heat" aria-pressed="false">Heating</button></div>')
    return title, t, svg, note, label


def wrap(id_, title, svg, note, label, toggle=False):
    t = ''
    mode = ''
    if toggle:
        t = (f'<div class="toggle" role="group" aria-label="Show the system in" data-toggle="{id_}">'
             '<button type="button" data-v="cool" aria-pressed="true">Cooling</button>'
             '<button type="button" data-v="heat" aria-pressed="false">Heating</button></div>')
        mode = ' data-mode="cool"'
    return (f'<figure class="dgm" id="{id_}"{mode} style="margin:0"><div class="dgm-bar"><h3>{title}</h3>{t}</div>'
            f'<div class="dgm-scroll"><svg viewBox="{svg[0]}" role="img" aria-label="{label}">{svg[1]}</svg></div>'
            f'<figcaption class="dgm-note" aria-live="polite">{note}</figcaption></figure>')


# ------------------------------------------------------------------ house cut-away
def house():
    s = []
    # ground
    s.append(f'<rect x="0" y="470" width="960" height="50" fill="#0A2240"/><path d="M0 470H960" stroke="{LN}" stroke-width="2"/>')
    # house shell
    s.append(f'<path d="M180 470V200H730V470" fill="{F1}" stroke="{LN}" stroke-width="3"/>')
    s.append(f'<path d="M150 202L455 58L760 202Z" fill="#0B2547" stroke="{LN}" stroke-width="3" stroke-linejoin="round"/>')
    s.append(f'<path d="M180 330H730M180 200H730" stroke="{LN}" stroke-width="3"/>')
    # rooms: interior walls
    s.append(f'<path d="M455 200V330M520 330V470" stroke="{LN}" stroke-width="2" stroke-dasharray="0"/>')
    # windows
    for x, y in ((230, 240), (590, 240), (610, 375)):
        s.append(f'<rect x="{x}" y="{y}" width="56" height="44" rx="3" fill="#123B6B" stroke="{LN}" stroke-width="2"/><path d="M{x+28} {y}v44M{x} {y+22}h56" stroke="{LN}" stroke-width="1.5"/>')
    # door
    s.append(f'<rect x="330" y="398" width="44" height="72" rx="2" fill="#123B6B" stroke="{LN}" stroke-width="2"/>')
    # attic labels
    s.append('<text class="dl" x="520" y="120">ATTIC 140°F IN JULY</text>')
    s.append('<text class="dl" x="540" y="318">UPSTAIRS</text><text class="dl" x="200" y="458">DOWNSTAIRS</text>')
    # return grille + chase
    s.append(f'<rect x="196" y="372" width="14" height="56" fill="{F2}" stroke="{HL}" stroke-width="2"/>')
    s.append(f'<path d="M212 372V214H286" fill="none" stroke="{HL}" stroke-width="16" stroke-linejoin="round" opacity=".35"/>')
    # furnace / air handler + coil + plenum in attic
    s.append(f'<rect x="286" y="150" width="70" height="48" rx="3" fill="{F2}" stroke="{HL}" stroke-width="2"/><text class="dl w" x="292" y="168">FURNACE</text><path d="M296 182h50M296 190h50" stroke="#FF7A84" stroke-width="2"/>')
    s.append(f'<rect x="356" y="150" width="40" height="48" rx="3" fill="{F2}" stroke="{HL}" stroke-width="2"/><path d="M362 156l14 18-14 18M376 156l14 18-14 18" fill="none" stroke="#6FB7F2" stroke-width="2"/>')
    s.append(f'<rect x="396" y="156" width="24" height="36" fill="{F2}" stroke="{HL}" stroke-width="2"/>')
    # supply trunk + branches
    s.append(f'<path d="M420 174H700V320H560" fill="none" stroke="{HL}" stroke-width="16" stroke-linejoin="round" opacity=".35"/>')
    s.append(f'<path d="M500 174V200M640 174V200" stroke="{HL}" stroke-width="12" opacity=".35"/>')
    for x, y in ((488, 200), (628, 200), (548, 330)):
        s.append(f'<rect x="{x}" y="{y-3}" width="26" height="6" fill="{HL}"/>')
    # airflow
    s.append('<path class="air sup" d="M424 174H696V318H566"/><path class="air sup" d="M500 178V226M640 178V226M556 334V376"/>')
    s.append('<path class="air ret" d="M260 430C240 420 230 410 214 404M212 370V216H282"/>')
    # outdoor unit
    s.append(f'<rect x="44" y="398" width="104" height="72" rx="4" fill="{F2}" stroke="{HL}" stroke-width="2"/>')
    s.append(f'<path d="M52 410h88M52 420h88M52 430h88M52 440h88M52 450h88M52 460h88" stroke="{LN}" stroke-width="1.5"/>')
    s.append(f'<rect x="60" y="388" width="72" height="10" rx="2" fill="{F1}" stroke="{HL}" stroke-width="2"/>')
    s.append('<text class="dl" x="40" y="500">OUTDOOR UNIT</text>')
    # line set + drain on the outside wall
    s.append(f'<path d="M148 420H170V188H286" fill="none" stroke="#6FB7F2" stroke-width="5" stroke-linejoin="round"/>')
    s.append(f'<path d="M148 432H176V196H286" fill="none" stroke="#C6D3E6" stroke-width="2.5" stroke-linejoin="round" opacity=".8"/>')
    s.append(f'<path d="M376 198V206H184V466" fill="none" stroke="#3BD07A" stroke-width="2.5" stroke-dasharray="6 5"/>')
    # thermostat
    s.append(f'<rect x="430" y="380" width="24" height="32" rx="4" fill="#fff"/><rect x="434" y="386" width="16" height="10" rx="1" fill="#0B2545"/>')
    # legend
    s.append('<g transform="translate(780 230)"><text class="dl w" x="0" y="0">KEY</text>'
             '<path class="air sup" d="M0 22H40"/><text class="dl" x="50" y="26">Supply air</text>'
             '<path class="air ret" d="M0 48H40"/><text class="dl" x="50" y="52">Return air</text>'
             '<path d="M0 74H40" stroke="#6FB7F2" stroke-width="5"/><text class="dl" x="50" y="78">Refrigerant</text>'
             '<path d="M0 100H40" stroke="#3BD07A" stroke-width="2.5" stroke-dasharray="6 5"/><text class="dl" x="50" y="104">Condensate</text></g>')
    # hotspots
    s.append(hot(442, 366, 'Thermostat',
                 cool='Calls for cooling and runs the blower. Many summer no-cooling calls start here: dead batteries, the wrong mode, or a tripped float switch that cut the signal.',
                 heat='Calls for heat. On a heat pump it decides when the electric heat strips come on; set wrong, it runs them all winter and can double the bill.'))
    s.append(hot(96, 372, 'Outdoor unit',
                 cool='Compressor and condenser coil. It rejects the heat taken out of your house: on a 100°F afternoon a 3-ton system sheds more than 36,000 BTU an hour, so a dirty coil or weak capacitor fails first on the hottest days.',
                 heat='On a heat pump this unit runs in reverse and pulls heat out of outdoor air, even at 25°F. A defrost cycle every 30 to 90 minutes is normal; ice that never clears is not.'))
    s.append(hot(170, 300, 'Refrigerant line set',
                 cool='The insulated suction line carries cold vapor back to the compressor. New systems use A2L refrigerants (R-454B or R-32), so we flush or replace the line set and pressure-test it to the maker’s spec.',
                 heat='In heat mode the large line carries hot gas into the house. Its insulation matters both ways: bare line in a 140°F attic costs capacity all summer.'))
    s.append(hot(376, 136, 'Evaporator coil',
                 cool='Pulls heat and humidity out of the air. In a muggy DFW week it wrings gallons of water a day out of a house, which is why the drain matters.',
                 heat='On a heat pump the indoor coil becomes the hot side of the system and gives off heat into the airstream.'))
    s.append(hot(306, 136, 'Furnace or air handler',
                 cool='The blower moves about 400 cubic feet of air a minute for each ton of cooling. Low airflow from a dirty filter or a crushed duct is the usual cause of a frozen coil.',
                 heat='A gas furnace burns natural gas from Atmos Energy. Every visit we inspect the heat exchanger, flame sensor and venting, and test for carbon monoxide.'))
    s.append(hot(232, 400, 'Filter and return',
                 note='Every bit of supply air passes through here first. A 1-inch filter lasts 30 to 60 days in a DFW summer; a 4- or 5-inch media filter lasts 6 to 12 months.'))
    s.append(hot(600, 150, 'Supply ducts',
                 cool='Most DFW ducts run through an attic that tops 140°F in July. A 20% leak there can cost close to a ton of capacity; sealed and insulated to R-8, it doesn’t.',
                 heat='Leaky attic ducts lose heat to a freezing attic in winter, which is why upstairs bedrooms run cold. Sealing fixes both seasons at once.'))
    s.append(hot(184, 250, 'Condensate drain',
                 cool='Carries the water the coil pulls out of the air. Algae clogs it; a float switch shuts the system off before the pan overflows into your ceiling.',
                 heat='High-efficiency gas furnaces make condensate in winter too, so the same drain has to stay clear all year.'))
    return '0 0 960 520', ''.join(s)


def house_fig():
    return wrap('house', 'How a DFW home system works', house(),
                'Tap a <b>red marker</b> to see what each part does, and switch between cooling and heating.',
                'Cut-away drawing of a two-story house with an attic furnace, evaporator coil, ducts, return, thermostat, refrigerant lines, condensate drain and outdoor unit', toggle=True)


# ------------------------------------------------------------------ rooftop unit section
def rtu():
    s = []
    s.append(f'<rect x="0" y="330" width="960" height="90" fill="#0A2240"/><path d="M0 330H960" stroke="{LN}" stroke-width="2"/>')
    s.append('<text class="dl" x="20" y="410">ROOF DECK</text>')
    # curb
    s.append(f'<rect x="150" y="300" width="470" height="30" fill="{F1}" stroke="{LN}" stroke-width="2"/><text class="dl" x="160" y="320">ROOF CURB</text>')
    # ducts down
    s.append(f'<rect x="230" y="330" width="90" height="90" fill="{F1}" stroke="{HL}" stroke-width="2" opacity=".8"/><rect x="430" y="330" width="90" height="90" fill="{F1}" stroke="{HL}" stroke-width="2" opacity=".8"/>')
    s.append('<text class="dl" x="262" y="400">RETURN</text><text class="dl" x="438" y="400">SUPPLY</text>')
    # unit cabinet
    s.append(f'<rect x="110" y="110" width="760" height="190" rx="4" fill="{F2}" stroke="{HL}" stroke-width="2.5"/>')
    # section dividers
    for x in (230, 300, 380, 520, 640):
        s.append(f'<path d="M{x} 110V300" stroke="{LN}" stroke-width="2"/>')
    # outdoor air hood + economizer
    s.append(f'<path d="M110 130L60 150V250L110 270" fill="{F1}" stroke="{HL}" stroke-width="2"/>')
    for y in (160, 185, 210, 235):
        s.append(f'<path d="M122 {y}l40 12" stroke="#C6D3E6" stroke-width="3" stroke-linecap="round"/>')
    s.append('<text class="dl" x="120" y="130">ECONOMIZER</text>')
    s.append(f'<path d="M182 300V270M200 300V270" stroke="#C6D3E6" stroke-width="3"/>')
    # filters
    for x in (244, 260, 276):
        s.append(f'<path d="M{x} 130V290" stroke="#C6D3E6" stroke-width="3" stroke-dasharray="4 3"/>')
    s.append('<text class="dl" x="236" y="128" dy="-6">FILTERS</text>')
    # evap coil
    s.append(f'<path d="M312 130l14 20-14 20 14 20-14 20 14 20-14 20 14 20-14 20M340 130l14 20-14 20 14 20-14 20 14 20-14 20 14 20-14 20" fill="none" stroke="#6FB7F2" stroke-width="2.5"/>')
    s.append('<text class="dl" x="302" y="104">EVAP COIL</text>')
    # supply fan
    s.append(f'<circle cx="440" cy="195" r="52" fill="{F1}" stroke="{HL}" stroke-width="2"/><circle cx="440" cy="195" r="34" fill="none" stroke="#C6D3E6" stroke-width="2" stroke-dasharray="6 5"/><circle cx="440" cy="195" r="6" fill="#C6D3E6"/>')
    s.append(f'<rect x="478" y="262" width="32" height="24" rx="2" fill="#0B2545" stroke="{HL}"/><text class="dl" x="480" y="278" style="font-size:10px">VFD</text>')
    s.append('<text class="dl" x="404" y="104">SUPPLY FAN</text>')
    # gas heat
    s.append(f'<path d="M540 140h80M540 170h80M540 200h80M540 230h80" stroke="#FF7A84" stroke-width="3" stroke-linecap="round"/>')
    s.append('<text class="dl" x="540" y="104">GAS HEAT</text>')
    # condenser section
    s.append(f'<path d="M650 130l12 16-12 16 12 16-12 16 12 16-12 16 12 16-12 16 12 16-12 16" fill="none" stroke="#FF9A6B" stroke-width="2.5"/>')
    s.append(f'<rect x="700" y="230" width="40" height="56" rx="18" fill="{F1}" stroke="{HL}" stroke-width="2"/><rect x="760" y="230" width="40" height="56" rx="18" fill="{F1}" stroke="{HL}" stroke-width="2"/>')
    s.append('<text class="dl" x="694" y="222">COMPRESSORS</text>')
    for cx in (700, 800):
        s.append(f'<rect x="{cx-44}" y="96" width="88" height="14" rx="3" fill="{F1}" stroke="{HL}" stroke-width="2"/>')
    s.append('<text class="dl" x="812" y="64">CONDENSER FANS</text>')
    # controller
    s.append(f'<rect x="820" y="140" width="38" height="50" rx="3" fill="#0B2545" stroke="{HL}"/><rect x="826" y="148" width="26" height="12" fill="#3BD07A" opacity=".7"/>')
    # airflow arrows
    s.append('<path class="air ret" d="M248 420V330C248 300 285 290 300 260"/><path class="air ret" d="M30 200H130"/>')
    s.append('<path class="air sup" d="M300 200H390M490 200H520C540 200 560 220 560 260S470 290 475 330V420"/>')
    s.append('<path class="air ret" d="M700 125V40M800 125V40" style="stroke:#FF9A6B"/>')
    # hotspots
    s.append(hot(150, 205, 'Economizer', note='Opens to outside air when it is cool and dry enough to cool the building for free. ASHRAE 90.1 requires economizers on most new units; in our experience about half of the existing ones we test are stuck, wired out or running on a failed sensor.'))
    s.append(hot(260, 160, 'Filters', note='Pleated MERV 8 as standard, MERV 13 where the owner follows ASHRAE 241 guidance. We record pressure drop at each visit, so changes follow loading instead of the calendar.'))
    s.append(hot(334, 270, 'Evaporator coil', note='Cleaned in place each spring. A fouled coil cuts airflow and capacity together and is the first thing we check on a hot-call.'))
    s.append(hot(440, 195, 'Supply fan and VFD', note='Most new units over 7.5 tons run a variable-speed supply fan. We verify airflow against design in CFM, not by ear, and log belt tension and bearing temperature each quarter.'))
    s.append(hot(580, 260, 'Gas heat section', note='Heat exchanger inspection, combustion analysis and safety-control checks each fall, before the first cold front.'))
    s.append(hot(740, 300, 'Compressors', note='Amp draw, superheat and subcooling recorded at every visit and trended, so a failing compressor shows up as a quote, not a breakdown.'))
    s.append(hot(670, 170, 'Condenser coil', note='Washed in spring before the heat arrives. Cottonwood and dust on a condenser coil can push head pressure past the high-pressure limit on a 105°F afternoon.'))
    s.append(hot(839, 214, 'Unit controller', note='Native BACnet controllers or a retrofit card tie each unit into the building automation system for schedules, alarms and trends.'))
    s.append(hot(380, 315, 'Curb and curb adapter', note='Replacements rarely line up with the old curb. We fabricate adapters in our Garland shop, so a crane pick and set takes hours, not days.'))
    return '0 0 960 420', ''.join(s)


def rtu_fig():
    return wrap('rtu', 'Inside a packaged rooftop unit', rtu(),
                'Tap a <b>red marker</b> to see what our technicians check in each section.',
                'Section drawing of a packaged rooftop unit showing economizer, filters, evaporator coil, supply fan with VFD, gas heat, condenser coil, compressors, controller and roof curb')


# ------------------------------------------------------------------ chilled-water plant
def plant():
    s = []
    CW, CHW = '#FF9A6B', '#6FB7F2'
    s.append(f'<rect x="20" y="230" width="920" height="210" rx="8" fill="{F1}" stroke="{LN}" stroke-width="1.5" stroke-dasharray="6 6"/><text class="dl" x="34" y="428">CENTRAL PLANT ROOM</text>')
    s.append(f'<path d="M20 200H600" stroke="{LN}" stroke-width="2"/><text class="dl" x="34" y="192">ROOF</text>')
    # cooling tower
    s.append(f'<path d="M80 80H260V190H80Z" fill="{F2}" stroke="{HL}" stroke-width="2"/><ellipse cx="170" cy="80" rx="60" ry="10" fill="{F1}" stroke="{HL}" stroke-width="2"/>')
    for y in (110, 130, 150, 170):
        s.append(f'<path d="M92 {y}h156" stroke="{LN}" stroke-width="2" stroke-dasharray="8 4"/>')
    s.append('<text class="dl w" x="92" y="64">COOLING TOWER</text>')
    # chiller
    s.append(f'<rect x="330" y="300" width="240" height="44" rx="22" fill="{F2}" stroke="{HL}" stroke-width="2"/><text class="dl" x="350" y="327">CONDENSER</text>')
    s.append(f'<rect x="330" y="356" width="240" height="44" rx="22" fill="{F2}" stroke="{HL}" stroke-width="2"/><text class="dl" x="350" y="383">EVAPORATOR</text>')
    s.append(f'<rect x="420" y="262" width="80" height="36" rx="6" fill="#0B2545" stroke="{HL}" stroke-width="2"/><text class="dl" x="428" y="285">COMPRESSOR</text>')
    s.append('<text class="dl w" x="472" y="418" text-anchor="middle">CHILLER</text>')
    # pumps
    for cx, cy in ((240, 320), (700, 380)):
        s.append(f'<circle cx="{cx}" cy="{cy}" r="20" fill="#0B2545" stroke="{HL}" stroke-width="2"/><path d="M{cx-8} {cy}h16M{cx} {cy-8}l8 8-8 8" stroke="#C6D3E6" stroke-width="2" fill="none"/>')
    s.append('<text class="dl" x="200" y="360">CW PUMP</text><text class="dl" x="700" y="412" text-anchor="middle">CHW PUMP</text>')
    # condenser water loop
    s.append(f'<path d="M220 320H120V190M240 300V250H600" fill="none" stroke="{CW}" stroke-width="5" stroke-linejoin="round" opacity=".0"/>')
    s.append(f'<path d="M260 320H330M570 316H600V240H220V190" fill="none" stroke="{CW}" stroke-width="5" stroke-linejoin="round"/>')
    s.append(f'<path d="M220 320H130V190" fill="none" stroke="{CW}" stroke-width="5" stroke-linejoin="round"/>')
    s.append(f'<path class="air" style="stroke:#fff" d="M264 320H326M572 316H598V242H224V196"/>')
    # chilled water loop
    s.append(f'<path d="M570 380H680M720 380H800V150H760M570 390H580V420H860V170H840" fill="none" stroke="{CHW}" stroke-width="5" stroke-linejoin="round"/>')
    s.append(f'<path class="air" style="stroke:#fff" d="M574 380H676M724 380H796V154"/>')
    # AHU
    s.append(f'<rect x="700" y="60" width="200" height="110" rx="4" fill="{F2}" stroke="{HL}" stroke-width="2"/><text class="dl w" x="712" y="50">AIR HANDLER</text>')
    s.append(f'<path d="M760 70l12 16-12 16 12 16-12 16 12 16-12 16M840 70l12 16-12 16 12 16-12 16 12 16-12 16" fill="none" stroke="{CHW}" stroke-width="2.5"/>')
    s.append(f'<path d="M788 140h30" stroke="{HL}" stroke-width="2"/><circle cx="803" cy="140" r="7" fill="#0B2545" stroke="{HL}" stroke-width="2"/>')
    # water treatment + controls
    s.append(f'<rect x="60" y="250" width="70" height="44" rx="4" fill="#0B2545" stroke="{HL}"/><text class="dl" x="66" y="276" style="font-size:10px">TREATMENT</text>')
    s.append(f'<rect x="830" y="250" width="80" height="56" rx="4" fill="#0B2545" stroke="{HL}"/><rect x="838" y="258" width="64" height="20" fill="#3BD07A" opacity=".6"/><text class="dl" x="838" y="296" style="font-size:10px">PLANT CTRL</text>')
    # labels
    s.append(f'<text class="dl" x="250" y="232" style="fill:{CW}">CONDENSER WATER 85°F → 95°F</text>')
    s.append(f'<text class="dl" x="640" y="458" style="fill:{CHW}">CHILLED WATER 44°F → 56°F</text>')
    s.append(hot(170, 120, 'Cooling tower', note='Rejects the building’s heat by evaporation. Quarterly we inspect fill, drift eliminators, basin and fan drive; in a DFW summer a tower can evaporate thousands of gallons a day, so the water chemistry gets as much attention as the mechanics.'))
    s.append(hot(240, 296, 'Condenser water pump', note='Vibration readings, seal and coupling inspection, and motor amp draw against nameplate every quarter.'))
    s.append(hot(546, 322, 'Chiller condenser', note='Annual tube brushing, and eddy-current testing every three to five years. A 0.002-inch scale layer can add roughly 10% to compressor energy.'))
    s.append(hot(546, 378, 'Chiller evaporator', note='Approach temperature is our first health check: a rising approach between leaving water and refrigerant points to fouling or low charge long before a trip.'))
    s.append(hot(516, 280, 'Compressor', note='Oil analysis each year, vibration trending, refrigerant leak checks, and logs that meet EPA Section 608 recordkeeping for systems over 50 pounds.'))
    s.append(hot(700, 356, 'Chilled-water pump and VFD', note='Variable-primary pumping is reset from the critical valve position, not a fixed differential pressure. Most plants we audit can cut pump energy by a third with the right setpoints.'))
    s.append(hot(803, 118, 'Air-handler coil and valve', note='Low delta-T syndrome starts here: a fouled coil or a leaking valve sends cold water back unused. We test valves for full close and log coil delta-T.'))
    s.append(hot(130, 250, 'Water treatment', note='Corrosion and scale control coordinated with your treatment vendor, with conductivity and blowdown checks on every visit.'))
    s.append(hot(910, 250, 'Plant controls', note='Chiller sequencing, condenser-water reset and kW-per-ton trending. A well-run plant in Dallas should run below 0.8 kW per ton all-in at design conditions.'))
    return '0 0 960 470', ''.join(s)


def plant_fig():
    return wrap('plant', 'A chilled-water plant, end to end', plant(),
                'Tap a <b>red marker</b> to see what we inspect, test and trend at each point in the plant.',
                'Schematic of a chilled-water plant with cooling tower, condenser water pump, water-cooled chiller, chilled water pump, air handler coil, water treatment and plant controller')


# ------------------------------------------------------------------ controls architecture
def controls():
    s = []
    def box(x, y, w, h, t, sub='', fill=F2):
        out = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{HL}" stroke-width="2"/><text class="dl w" x="{x+12}" y="{y+22}">{t}</text>'
        if sub:
            out += f'<text class="dl" x="{x+12}" y="{y+40}" style="font-size:11px">{sub}</text>'
        return out
    # tiers labels
    for y, t in ((40, 'ENTERPRISE'), (150, 'SUPERVISORY'), (260, 'AUTOMATION'), (370, 'FIELD')):
        s.append(f'<text class="dl" x="20" y="{y}" style="fill:#6F86A8">{t}</text>')
    s.append(box(160, 20, 200, 54, 'OPERATOR LAPTOP', 'Graphics, alarms'))
    s.append(box(400, 20, 200, 54, 'ANALYTICS', 'Fault detection, kW/ton'))
    s.append(box(640, 20, 200, 54, 'CONLEE CONNECT', 'Work orders from alarms'))
    s.append(f'<rect x="440" y="94" width="120" height="28" rx="4" fill="#2A0E16" stroke="#FF8A93" stroke-width="2"/><text class="dl" x="452" y="113" style="fill:#FF8A93">FIREWALL / VPN</text>')
    s.append(box(360, 136, 280, 58, 'NIAGARA 4 SUPERVISOR', 'Histories, schedules, users'))
    s.append(f'<path d="M80 230H900" stroke="#6FB7F2" stroke-width="4"/><text class="dl" x="660" y="222" style="fill:#6FB7F2">BACnet/IP · building VLAN</text>')
    s.append(box(100, 250, 200, 54, 'PLANT CONTROLLER', 'Chillers, pumps, tower'))
    s.append(box(380, 250, 200, 54, 'ROUTER / JACE', 'BACnet MS/TP trunks'))
    s.append(box(660, 250, 200, 54, 'METER GATEWAY', 'Modbus to BACnet'))
    s.append(f'<path d="M80 340H620" stroke="#C6D3E6" stroke-width="3" stroke-dasharray="10 6"/><text class="dl" x="430" y="332">MS/TP @ 76.8 kbps</text>')
    for i, t in enumerate(('VAV', 'VAV', 'RTU', 'FCU', 'VAV')):
        x = 90 + i * 108
        s.append(f'<rect x="{x}" y="356" width="88" height="40" rx="5" fill="{F2}" stroke="{HL}" stroke-width="2"/><text class="dl w" x="{x+12}" y="381">{t}</text><path d="M{x+44} 340V356" stroke="#C6D3E6" stroke-width="2"/>')
    s.append(box(660, 356, 200, 40, 'CO2 · RH · TEMP', ''))
    # connectors
    for x in (260, 500, 740):
        s.append(f'<path d="M{x} 74V94" stroke="{HL}" stroke-width="2"/>')
    s.append(f'<path d="M260 94H740" stroke="{HL}" stroke-width="2"/><path d="M500 122V136M500 194V230" stroke="{HL}" stroke-width="2"/>')
    for x in (200, 480, 760):
        s.append(f'<path d="M{x} 230V250" stroke="#6FB7F2" stroke-width="2"/>')
    s.append(f'<path d="M480 304V340M760 304V356" stroke="{HL}" stroke-width="2"/>')
    s.append(hot(336, 47, 'Operator access', note='Role-based logins for each user, no shared accounts, and every change logged with a name and time.'))
    s.append(hot(578, 108, 'Firewall and VPN', note='Remote access only through the owner’s VPN or a managed gateway. We never open BACnet port 47808 to the internet and we change every default password at turnover.'))
    s.append(hot(616, 165, 'Supervisor', note='Niagara 4 on a server or JACE 9000: graphics, histories, alarm routing and schedules. Open licensing, so the owner can hire any qualified integrator later.'))
    s.append(hot(880, 230, 'BACnet/IP network', note='Building automation lives on its own VLAN, separate from tenant and corporate traffic, with BBMDs only where routing between subnets requires it.'))
    s.append(hot(278, 277, 'Plant controller', note='Sequences chillers, towers and pumps with condenser-water and chilled-water reset; every sequence is documented in plain English on the drawings.'))
    s.append(hot(604, 340, 'MS/TP trunk', note='Daisy-chained, terminated and biased correctly, with device counts kept under 32 per trunk segment for reliable polling.'))
    s.append(hot(160, 376, 'Terminal controllers', note='VAV and fan-coil controllers with airflow, damper and reheat points trended at 5-minute intervals, so comfort complaints can be answered with data.'))
    s.append(hot(838, 376, 'Sensors', note='CO2-based demand-controlled ventilation per ASHRAE 62.1, and humidity sensors that matter in a Gulf-moist spring.'))
    s.append(hot(838, 277, 'Meters', note='Electric, gas and water meters brought in over Modbus, so energy shows up next to the equipment that uses it.'))
    return '0 0 960 420', ''.join(s)


def controls_fig():
    return wrap('ctrl', 'An open building automation architecture', controls(),
                'Tap a <b>red marker</b> to see how each layer is built and secured.',
                'Diagram of a building automation system: operators and analytics, firewall, Niagara supervisor, BACnet IP network, plant controller, MS/TP router, meter gateway, terminal controllers and sensors')


# ------------------------------------------------------------------ DFW service map
def dfw_map():
    s = []
    C = [  # name, x, y, w, h, full coverage
        ('WISE', 60, 40, 180, 150, False), ('DENTON', 240, 40, 220, 150, True), ('COLLIN', 460, 40, 220, 150, True), ('HUNT', 680, 40, 180, 150, False),
        ('PARKER', 60, 190, 180, 160, False), ('TARRANT', 240, 190, 220, 160, True), ('DALLAS', 460, 190, 200, 160, True), ('ROCKWALL', 660, 190, 80, 80, True), ('KAUFMAN', 660, 270, 200, 160, False),
        ('JOHNSON', 240, 350, 220, 140, False), ('ELLIS', 460, 350, 200, 140, False),
    ]
    for n, x, y, w, h, full in C:
        fill = '#123B6B' if full else '#0C2747'
        s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="#2C4B74" stroke-width="2"/>')
        if n != 'ROCKWALL':
            s.append(f'<text class="cn" x="{x+10}" y="{y+22}">{n}</text>')
    # highways (schematic)
    hw = ['M330 40V490', 'M540 40V490', 'M240 285H860', 'M200 335H860', 'M600 40V250', 'M470 230C520 160 620 160 650 230C650 300 560 330 470 300']
    for d in hw:
        s.append(f'<path d="{d}" fill="none" stroke="#3E5F8C" stroke-width="3"/>')
    s.append('<g class="hwl"><text class="cn" x="336" y="482">I-35W</text><text class="cn" x="546" y="482">I-35E</text><text class="cn" x="806" y="279">I-30</text><text class="cn" x="806" y="329">I-20</text><text class="cn" x="606" y="80">US-75</text></g>')
    # name, dot x, dot y, anchor (s=start, e=end), major
    cities = [('Denton', 322, 100, 's', True), ('McKinney', 612, 92, 'e', True), ('Plano', 588, 168, 's', True),
              ('Lewisville', 410, 168, 'e', False), ('Grapevine', 440, 214, 'e', False), ('Irving', 494, 258, 's', False),
              ('Richardson', 598, 206, 's', False), ('Rockwall', 712, 214, 's', False), ('Arlington', 392, 318, 'e', False),
              ('Dallas', 560, 300, 's', True), ('Mesquite', 640, 318, 's', False), ('Mansfield', 360, 380, 's', False)]
    for n, x, y, an, major in cities:
        tx = x + 10 if an == 's' else x - 10
        anc = '' if an == 's' else ' text-anchor="end"'
        s.append(f'<g class="{"" if major else "mi"}"><circle cx="{x}" cy="{y}" r="4" fill="#C6D3E6"/><text class="cty{" b" if n == "Dallas" else ""}" x="{tx}" y="{y+6}"{anc}>{n}</text></g>')
    for n, x, y in (('Garland HQ', 630, 252), ('Fort Worth', 300, 262), ('Frisco', 505, 132)):
        s.append(f'<g><circle cx="{x}" cy="{y}" r="15" fill="#CC1F2D" stroke="#fff" stroke-width="3"/><circle cx="{x}" cy="{y}" r="5" fill="#fff"/>'
                 f'<text class="cty b pin" x="{x+22}" y="{y+7}">{n.replace(" HQ", "")}</text></g>')
    return '0 0 920 510', ''.join(s)


def map_fig():
    vb, body = dfw_map()
    legend = ('<div class="map-key"><span><i style="background:#CC1F2D;border-radius:50%"></i>Service center</span>'
              '<span><i style="background:#123B6B"></i>Full coverage</span><span><i style="background:#0C2747;border:1px solid #2C4B74"></i>Edge of area: call to confirm</span></div>')
    return (f'<figure class="map" style="margin:0"><svg viewBox="{vb}" role="img" aria-label="Map of the Dallas–Fort Worth area showing Conlee service centers in Garland, Fort Worth and Frisco and the counties we cover">{body}</svg>{legend}</figure>')
