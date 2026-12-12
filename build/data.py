"""Shared sample content: reviews, price guide, projects."""

# (quote, name, neighborhood, tag, stars, category)
REVIEWS = [
    ('Our upstairs unit quit at 9 pm on a 104-degree Saturday. Luis was in the driveway by 10:40 with the capacitor and contactor on his truck, and the house was cooling by 11:15. The price on the tablet was the price on the bill.', 'Angela M.', 'Garland, Firewheel', 'AC repair', 5, 'repair cool'),
    ('Three companies quoted us a new system. Conlee was the only one that measured every room, looked at the attic ducts, and told us we needed a smaller unit than the one we had. Upstairs is finally the same temperature as downstairs.', 'David and Rosa K.', 'Plano, Willow Bend', 'New system', 5, 'install'),
    ('The technician texted a photo and an ETA, showed up inside the window, put on shoe covers, and explained the cracked flame sensor before he touched anything. We have used them for twelve years and it is the same every time.', 'Pat H.', 'Richardson, Canyon Creek', 'Heating', 5, 'repair heat'),
    ('Comfort Club paid for itself the first summer. Spring tune-up caught a failing capacitor, and when the drain clogged in August they came the same day with no after-hours charge.', 'Marcus T.', 'Frisco, Phillips Creek Ranch', 'Comfort Club', 5, 'club'),
    ('We manage 140 rental homes. Conlee schedules directly with tenants, sends photos with every invoice and never goes over our not-to-exceed without calling. Make-ready HVAC used to be our biggest headache.', 'Kristin W.', 'Property manager, Fort Worth', 'Property management', 5, 'pm'),
    ('Heat pump install in a 1978 ranch. They replaced the undersized return, sealed the ducts and pulled the city permit. Our December bill was lower than last year with a colder month.', 'Gene and Lori P.', 'Lake Highlands, Dallas', 'Heat pump', 5, 'install'),
    ('No heat at 6 am with a newborn in the house. The dispatcher moved us up, and Tanya had the inducer motor replaced by 9. She also found a cracked vent connector the last company missed.', 'Brianna S.', 'Arlington, Viridian', 'Emergency', 5, 'repair heat emergency'),
    ('Honest. The tech said our 9-year-old system did not need replacing, just a coil cleaning and a new blower capacitor. $286 instead of the $11,000 someone else quoted.', 'Tom R.', 'Mesquite', 'AC repair', 5, 'repair cool'),
    ('Ductless unit for the garage gym. Clean install, line set hidden in a cover painted to match the brick, and they explained the remote and the filter cleaning before they left.', 'Javier L.', 'Rowlett', 'Ductless', 5, 'install'),
    ('Our AC was blowing warm on and off. They found a refrigerant leak at the evaporator coil, showed us the bubbles on camera and gave three options with prices. No pressure either way.', 'Hannah C.', 'Carrollton', 'AC repair', 5, 'repair cool'),
    ('Whole-home dehumidifier and a media filter for our son’s allergies. The house feels cooler at 76 than it used to at 72, and the dust is way down.', 'Sunita V.', 'Coppell', 'Air quality', 5, 'iaq'),
    ('Showed up on time, fixed it, cleaned up. Only reason it’s not five stars is I had to wait two days in mid-July, but they were upfront about it and called when a slot opened early.', 'Craig B.', 'Keller', 'AC repair', 4, 'repair cool'),
    ('They pulled the permit, passed the city inspection the first time, registered the warranty and mailed us the paperwork. Install crew finished in one day and the attic was cleaner than they found it.', 'Melissa and Jon F.', 'McKinney, Stonebridge Ranch', 'New system', 5, 'install'),
    ('Our 22-year-old furnace was finally done. Good, better, best options on one page, financing at 0% for 18 months, and they were done by 3 pm.', 'Ernest W.', 'Duncanville', 'Heating', 5, 'install heat'),
    ('Tenant called at midnight about water through a ceiling. Conlee was there in under two hours, cleared the drain and set a float switch. Invoice and photos were in our portal by morning.', 'Andre P.', 'Rental owner, Grand Prairie', 'Property management', 5, 'pm emergency'),
    ('The tune-up checklist was actually filled out with readings, not just ticked. First time I have seen superheat and subcooling numbers on a residential invoice.', 'Steve O.', 'Southlake', 'Comfort Club', 5, 'club'),
    ('Two-zone system for a two-story house. Upstairs bedrooms used to be 80 at night. Now they hold 72 and the downstairs unit isn’t fighting it.', 'Amy N.', 'Flower Mound', 'Zoning', 5, 'install iaq'),
    ('Fast and professional. They texted the tech’s photo before arrival which my elderly mother really appreciated.', 'Linda G.', 'Rockwall', 'Heating', 5, 'repair heat'),
]

# (facility quote, name, title, org-type)
COM_QUOTES = [
    ('Conlee’s quarterly reports list every deficiency with a photo, a priority and a price. I take that report straight into budget meetings.', 'Director of Facilities', 'Independent school district, Collin County'),
    ('We moved 22 stores to them. Walk-in temps are monitored, alerts come to my phone and theirs, and we haven’t lost product in two summers.', 'Regional Facilities Manager', 'Grocery and convenience chain, DFW'),
    ('They replaced 14 rooftop units on an occupied office building over four weekends, with crane picks before sunrise. Tenants never lost a workday.', 'Chief Engineer', 'Class A office, Las Colinas'),
]

# Price guide: (job, price, member price, note)
PRICES = [
    'Diagnostics and visits',
    ('Diagnostic visit, any system', '$89', 'Waived', 'Waived when you go ahead with the repair'),
    ('After-hours and holiday visit', '$189', '$89', 'Evenings after 8 pm, Sundays and holidays'),
    ('AC or heating tune-up', '$129', 'Included', 'Two a year included with Comfort Club'),
    ('Second opinion on a replacement quote', 'Free', 'Free', 'Bring the other quote; we review it line by line'),
    'Cooling repairs',
    ('Run or dual-run capacitor', '$185–$265', '$157–$225', 'The most common summer failure'),
    ('Contactor', '$195–$295', '$166–$251', 'Includes testing the low-voltage circuit'),
    ('Condenser fan motor', '$465–$725', '$395–$616', 'Motor, blade check and capacitor'),
    ('Clear a clogged condensate drain', '$149–$229', '$127–$195', 'Flush, treat and test the float switch'),
    ('Install float (safety) switch', '$165–$245', '$140–$208', 'Shuts the system off before a pan overflows'),
    ('Refrigerant leak search', '$295–$495', '$251–$421', 'Electronic and bubble test; nitrogen pressure test if needed'),
    ('R-410A refrigerant, per pound', '$95–$135', '$81–$115', 'Charged by weight to the maker’s spec'),
    ('Evaporator coil replacement', '$1,950–$3,400', '$1,658–$2,890', 'Depends on size, refrigerant and access'),
    ('Compressor replacement (in warranty)', '$1,650–$2,600', '$1,403–$2,210', 'Labor and refrigerant; part covered by maker'),
    'Heating repairs',
    ('Flame sensor clean or replace', '$165–$245', '$140–$208', 'Most common cause of a furnace that lights then quits'),
    ('Hot-surface igniter', '$275–$395', '$234–$336', ''),
    ('Inducer (draft) motor', '$695–$1,150', '$591–$978', ''),
    ('Blower motor, variable-speed (ECM)', '$895–$1,650', '$761–$1,403', 'Constant-torque and variable-speed motors'),
    ('Heat-pump reversing valve', '$1,250–$2,100', '$1,063–$1,785', 'Includes recovery, brazing and recharge'),
    ('Electric heat strip sequencer or element', '$295–$520', '$251–$442', ''),
    ('Carbon monoxide test, all gas appliances', '$99', 'Included', 'Included with every furnace visit'),
    'Air quality, ducts and controls',
    ('4- or 5-inch media filter cabinet, installed', '$545–$795', '$463–$676', ''),
    ('Whole-home dehumidifier, installed', '$2,650–$3,600', '$2,253–$3,060', '70 to 120 pints a day'),
    ('UV light for the coil', '$595–$895', '$506–$761', ''),
    ('Smart thermostat, installed and set up', '$295–$495', '$251–$421', 'Plus the thermostat, or bring your own'),
    ('Duct leakage test', '$295', '$251', 'Duct-blaster test with a written report'),
    ('Seal ducts with mastic, typical attic', '$950–$2,200', '$808–$1,870', 'Price after testing, by number of runs'),
    ('Replace one supply run', '$325–$495', '$276–$421', 'R-8 flex, new collar and register boot'),
]

# Projects: (cat, title, place, scope, specs[], image, value)
PROJECTS = [
    ('office', 'Rooftop replacement over four weekends', 'Class A office, Las Colinas', 'Replaced 14 packaged rooftop units (310 tons total) on an occupied 9-story building. Pre-built curb adapters in our shop, crane picks before 7 am Saturday, units running by Sunday noon.', ['14 RTUs · 310 tons', 'R-454B, 2023 DOE efficiency', 'BACnet controllers on existing Niagara'], 'roof-aerial', '$2.4M'),
    ('education', 'Summer chiller replacement', 'ISD high school, Collin County', 'Replaced two 1998 air-cooled chillers with a 400-ton magnetic-bearing pair, new variable-primary pumping and plant controls, between graduation and the first teacher workday.', ['2 × 200-ton chillers', 'Variable-primary pumping', '0.62 kW/ton design'], 'classroom', '$1.9M'),
    ('healthcare', 'Operating-room humidity fix', 'Surgical hospital, Plano', 'ORs were running at 65% relative humidity on muggy mornings. Added dedicated outdoor-air dehumidification and reprogrammed AHU sequences to hold 20–60% RH and positive pressure per ASHRAE 170.', ['DOAS with hot-gas reheat', 'ASHRAE 170 sequences', 'Work in occupied hospital, ICRA Class IV'], 'hospital', '$860K'),
    ('retail', 'Refrigeration program for 22 stores', 'Grocery and convenience chain, DFW', 'Planned maintenance, 24/7 response and wireless temperature monitoring on 180 walk-ins and reach-ins. Product-loss claims went to zero in the first two summers.', ['180 boxes monitored', '2-hour response SLA', 'Leak-rate tracking per EPA 608'], 'kitchen', '$410K/yr'),
    ('data', 'Data room cooling upgrade', 'Regional bank operations center, Irving', 'Replaced two failing CRAC units with N+1 in-row cooling and hot-aisle containment, cutover with no downtime and temporary chillers on standby.', ['N+1 in-row units', 'Hot-aisle containment', 'ASHRAE TC 9.9 envelope'], 'servers-red', '$720K'),
    ('industrial', 'Warehouse evaporative and destratification', 'Distribution center, Alliance (Fort Worth)', 'Cooled a 400,000 sq ft pick area with direct-evaporative units and HVLS fans, cutting summer heat-stress incidents to zero.', ['24 evaporative units', '18 HVLS fans', 'Heat-illness plan with the client'], 'warehouse-red', '$1.3M'),
    ('office', 'VRF retrofit in a 1980s office', 'Medical office building, Fort Worth', 'Replaced a failing water-source heat-pump loop with a heat-recovery VRF system, floor by floor, while practices stayed open.', ['612 kW heat-recovery VRF', 'Dedicated outdoor air', 'Leak detection per ASHRAE 15'], 'office-glass', '$1.6M'),
    ('education', 'Controls migration to open BACnet', 'Community college, Dallas County', 'Moved 11 buildings from a proprietary legacy system to Niagara 4 with open licensing, new graphics and alarm routing, without a day of closed buildings.', ['11 buildings · 1,900 points', 'Niagara 4, open license', 'Owner-held passwords'], 'engineer-tablet-2', '$980K'),
    ('hospitality', 'Kitchen make-up air and hood balance', 'Restaurant group, Dallas and Frisco', 'Rebalanced hoods and make-up air at nine restaurants that were pulling hot air through dining rooms. Dining rooms now hold 72°F at the Friday rush.', ['9 locations', 'Hood capture testing', 'Tempered make-up air'], 'roof-ducts', '$290K'),
]
