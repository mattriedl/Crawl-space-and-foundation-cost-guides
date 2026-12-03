"""Crawl space cost guides."""
from .common import (S_BASC, S_EPA_MOLD, S_FIXR_WP, S_ESTAR, S_HA_REPAIR, S_HG_DIG, S_HG_ENCAP, S_HG_FOUND, S_HG_INSUL, S_HG_JOIST,
                     S_TOH_MOLD, a, img, note, ol, src, table, ul)

C = ('Crawl Space', '/crawl-space/')

ENCAP = dict(
    path='/crawl-space/encapsulation-cost/', section='crawl', nav='Crawl space encapsulation', price='$3,000–$15,000',
    card='Sealed liner, vents, insulation and dehumidifier: typical totals, cost per square foot and what moves the price.',
    title='Crawl Space Encapsulation Cost: Per Sq Ft and Total Price',
    desc='Crawl space encapsulation typically costs $3,000 to $15,000, or $3 to $10 per square foot. See prices by size, what the job includes and how to compare quotes.',
    h1='Crawl Space Encapsulation Cost',
    deck='Sealing a crawl space usually runs <b>$3,000 to $15,000</b>, or about <b>$3 to $10 per square foot</b>. The spread comes from size, access and whether water, mold or damaged insulation must be fixed first.',
    facts=[('$3–$10', 'per square foot installed'), ('$3,000–$15,000', 'typical total'), ('$3,000–$10,000', 'for a 1,000 sq ft crawl space')],
    image=img('crawl'), caption='A crawl space under a house, the area an encapsulation job seals and conditions', crumbs=[C, ('Encapsulation cost', None)],
    sections=[
        ('cost-by-size', 'Encapsulation cost by crawl space size',
         '<p>Encapsulation is priced by the square foot of crawl space floor, so the footprint of the house is the biggest single driver. '
         f'{src(S_HG_ENCAP, "HomeGuide")} puts the installed price at $3 to $10 per square foot, which works out as follows:</p>'
         + table(['Crawl space size', 'Typical installed cost'], [
             ['1,000 sq ft', '$3,000 – $10,000'], ['1,500 sq ft', '$4,500 – $15,000'], ['2,000 sq ft', '$6,000 – $20,000'],
             ['2,500 sq ft', '$7,500 – $25,000'], ['3,000 sq ft', '$9,000 – $30,000']])
         + '<p>The low end of each range is a dry, roomy crawl space that only needs a liner, sealed vents and basic air sealing. '
         'The high end adds thick reinforced liner up the walls, wall insulation, a dedicated crawl space dehumidifier and some repair work. '
         'If your quote is above the top of the range for your size, ask what non-encapsulation work (drainage, mold, structural) is bundled in.</p>'),
        ('per-square-foot', 'Cost per square foot and what it covers',
         '<p>A per-square-foot quote of $3 to $10 is an <em>all-in</em> figure. Broken out, a full encapsulation is several separate jobs, '
         'and seeing them individually makes quotes far easier to compare:</p>'
         + table(['Part of the job', 'Typical cost'], [
             ['Crawl space inspection', '$100 – $250'],
             ['Cleaning or repairs before sealing (if needed)', '$500 – $8,000'],
             [a('/crawl-space/vapor-barrier-cost/', 'Vapor barrier installation'), '$1,200 – $4,000'],
             ['Sealing vents and holes', '$150 – $450'],
             [a('/crawl-space/insulation-cost/', 'Insulation installation'), '$500 – $3,700'],
             [a('/crawl-space/dehumidifier-cost/', 'Dehumidifier installation'), '$1,000 – $3,500'],
             ['Interior drainage with pump (if there is standing water)', '$800 – $3,000']])
         + f'<p>Source: {src(S_HG_ENCAP, "HomeGuide")}. Not every home needs every line. A dry crawl space with sound insulation may only need the liner, '
         'vent sealing and a drying method, which is why some homeowners pay near $3 per square foot and others pay $10.</p>'),
        ('what-is-included', 'What a full encapsulation includes',
         '<p>Contractors use &ldquo;encapsulation&rdquo; loosely, so confirm the scope in writing. A complete job normally covers:</p>'
         + ol(['<b>Prep:</b> removing debris, old torn plastic and, if it is wet or falling, old fiberglass batts.',
               '<b>Ground liner:</b> a continuous polyethylene sheet over the soil, seams overlapped and taped, run up the walls and piers.',
               '<b>Sealing:</b> closing foundation vents, the crawl space door gap, plumbing and wire penetrations and rim-joist gaps.',
               '<b>Insulation:</b> usually rigid foam or closed-cell spray foam on the foundation walls instead of batts between floor joists.',
               '<b>A drying method:</b> a dehumidifier, a small supply of conditioned air or a continuous exhaust fan so moisture that gets in can get out.'])
         + note('Ask whether the price includes a dehumidifier. It is the single line most often left out of a low quote and added later.')),
        ('price-factors', 'What raises or lowers the price',
         ul(['<b>Height and access.</b> Low crawl spaces are slower and harder to work in. HomeAdvisor notes that crawl spaces under three feet high often carry an extra access fee.',
             '<b>Standing water.</b> Water on the soil has to be drained before sealing, adding drainage and a sump pump.',
             '<b>Mold.</b> Mold on joists or the subfloor has to be cleaned first; HomeGuide lists mold remediation at $15 to $30 per square foot of affected area.',
             '<b>Liner thickness.</b> A 6-mil sheet is the code minimum; 10-, 12- and 20-mil reinforced liners cost more but survive foot traffic and storage.',
             '<b>Wall insulation type.</b> Closed-cell spray foam costs more per square foot than rigid foam board.',
             '<b>Structural repairs.</b> Rotted sill plates, sagging joists or failing piers are separate jobs and can cost more than the encapsulation itself.'])
         + f'<p>Sources: {src(S_HA_REPAIR, "HomeAdvisor")}, {src(S_HG_ENCAP, "HomeGuide")}.</p>'),
        ('vs-vapor-barrier', 'Encapsulation vs. a vapor barrier only',
         '<p>A vapor barrier is just the ground liner, typically $1,200 to $4,000 installed. Encapsulation is the liner <em>plus</em> sealing, insulation and a drying method, '
         'which turns the crawl space into a semi-conditioned space. A liner alone in a vented crawl space still lets humid outdoor air in through the vents; '
         'it slows ground moisture but doesn&rsquo;t control humidity. If your problem is musty smells, damp insulation or high indoor humidity, '
         'a liner alone often doesn&rsquo;t fix it. See our ' + a('/crawl-space/vapor-barrier-cost/', 'vapor barrier cost guide') + ' and '
         + a('/crawl-space/vented-vs-sealed/', 'vented vs. sealed crawl spaces') + '.</p>'),
        ('code', 'Building code basics for sealed crawl spaces',
         '<p>The International Residential Code allows unvented (sealed) crawl spaces when specific conditions are met. As summarized by the U.S. Department of Energy&rsquo;s '
         f'{src(S_BASC, "Building America Solution Center")}:</p>'
         + ul(['Exposed soil is covered with a continuous vapor retarder, with seams overlapped (the code minimum is 6 inches; 12 inches is recommended) and sealed.',
               'The space has a drying mechanism, such as a continuously operating exhaust fan or a conditioned air supply.',
               'Conditioned air, where used, is supplied at about 1 cfm for each 50 square feet of under-floor area.'])
         + f'<p>Local codes vary, so a reputable contractor should pull any required permit. {src(S_ESTAR, "ENERGY STAR")} also warns that sealing a home can trap indoor pollutants '
         'and recommends having combustion appliance venting checked before and after sealing if you have gas or oil equipment.</p>'),
        ('quotes', 'How to compare encapsulation quotes',
         ol(['Get at least three written quotes that list square footage, liner thickness, how far the liner runs up the walls, and whether seams are taped.',
             'Check what drying method is included: dehumidifier model and capacity, or a conditioned-air supply.',
             'Ask whether vents, the access door and rim joists are sealed and how walls are insulated.',
             'Separate any drainage, mold, or structural work into its own line so you can compare like with like.',
             'Read the warranty: liner warranties and dehumidifier warranties are usually different and shorter for the machine.'])),
        ('worth-it', 'Is crawl space encapsulation worth it?',
         f'<p>It depends on the problem. The {src(S_EPA_MOLD, "EPA")} says &ldquo;the key to mold control is moisture control&rdquo; and recommends keeping indoor relative humidity below 60 percent, '
         'ideally between 30 and 50 percent. If your crawl space has damp soil, sweating ducts, falling insulation or mold, sealing it addresses the moisture source. '
         'If it is already dry and the house has no humidity problems, a well-installed vapor barrier and fixed gutters and grading may be enough. '
         'Fix outside water first: gutters, downspouts and soil that slopes away from the house cost less than any interior system.</p>'),
    ],
    faq=[
        ('How much does it cost to encapsulate a 1,000 sq ft crawl space?', 'Typically $3,000 to $10,000 installed, based on HomeGuide&rsquo;s $3 to $10 per square foot. The low end assumes a dry space needing only a liner and sealing.'),
        ('Does encapsulation include a dehumidifier?', 'Not always. A crawl space dehumidifier with installation typically adds $1,000 to $3,500, so confirm whether it is in the quote.'),
        ('Can I encapsulate a crawl space myself?', 'You can install a liner yourself in an accessible, dry crawl space; a heavy liner roll is a few hundred dollars. Sealing, wall insulation and drying equipment, plus any permit, are where professional work usually pays off.'),
        ('How long does crawl space encapsulation last?', 'A heavy, properly sealed liner can last many years, but the dehumidifier is a machine with a shorter life. Ask for both warranties in writing.'),
        ('Does encapsulation fix foundation problems?', 'No. It controls moisture. Cracks, settling or sagging floors need a ' + a('/foundation/repair-cost/', 'foundation repair') + ' assessment first.'),
    ],
    sources=[S_HG_ENCAP, S_HA_REPAIR, S_BASC, S_ESTAR, S_EPA_MOLD],
    related=['/crawl-space/vapor-barrier-cost/', '/crawl-space/dehumidifier-cost/', '/calculators/encapsulation-cost-calculator/', '/crawl-space/vented-vs-sealed/'],
)

BARRIER = dict(
    path='/crawl-space/vapor-barrier-cost/', section='crawl', nav='Vapor barrier installation', price='$1,200–$4,000',
    card='Installed price, liner thickness and material cost per roll, and when a barrier alone is enough.',
    title='Crawl Space Vapor Barrier Cost: Installed and Material Prices',
    desc='A crawl space vapor barrier typically costs $1,200 to $4,000 installed, about $2 to $4 per square foot. Compare liner thickness prices and DIY material costs.',
    h1='Crawl Space Vapor Barrier Installation Cost',
    deck='Professional vapor barrier installation usually costs <b>$1,200 to $4,000</b>, roughly <b>$2 to $4 per square foot</b>. The liner itself is a small part of that; labor, prep and sealing are most of the price.',
    facts=[('$1,200–$4,000', 'typical installed cost'), ('$2–$4', 'per sq ft installed'), ('$0.30–$0.70', 'per sq ft, liner only')],
    image=img('barrier'), caption='Plastic sheeting laid over the soil of a crawl space during insulation work', crumbs=[C, ('Vapor barrier cost', None)],
    sections=[
        ('installed-cost', 'Installed vapor barrier cost',
         f'<p>{src(S_HG_ENCAP, "HomeGuide")} lists professional vapor barrier installation at <b>$1,200 to $4,000</b> and about <b>$2 to $4 per square foot</b> including installation. '
         'For most homes the barrier covers the crawl space floor and runs part or all of the way up the foundation walls and around piers.</p>'
         + table(['Crawl space', 'At $2/sq ft', 'At $4/sq ft'], [
             ['600 sq ft', '$1,200', '$2,400'], ['1,000 sq ft', '$2,000', '$4,000'], ['1,500 sq ft', '$3,000', '$6,000'], ['2,000 sq ft', '$4,000', '$8,000']])
         + '<p>The table is simple arithmetic on the per-square-foot range. Larger homes sit above the $4,000 &ldquo;typical&rdquo; ceiling because that ceiling reflects average-size crawl spaces.</p>'),
        ('thickness', 'Liner thickness and material prices',
         '<p>Vapor barriers are sold by thickness in mils (thousandths of an inch). Thicker liners resist punctures from gravel, foot traffic and stored items. Material-only prices from HomeGuide:</p>'
         + table(['Thickness', 'Cost per sq ft', 'Cost per 1,200 sq ft roll'], [
             ['6 mil', '$0.30 – $0.35', '$360 – $420'], ['8 mil', '$0.35 – $0.40', '$420 – $480'], ['10 mil', '$0.40 – $0.50', '$480 – $600'],
             ['12 mil', '$0.50 – $0.60', '$600 – $720'], ['20 mil', '$0.60 – $0.70', '$720 – $840']])
         + '<p>Six-mil polyethylene is the minimum the residential code describes for sealed crawl spaces, but many installers use 10 to 20 mil reinforced liners for anything beyond a ground cover nobody walks on. '
         'Upgrading from 6 to 12 mil on a 1,000 sq ft space adds only about $200 to $300 in material.</p>'),
        ('floor-vs-walls', 'Floor-only vs. floor-and-walls coverage',
         '<p>A basic ground cover lies on the soil and stops short of the walls. A better installation runs the liner up the foundation walls and wraps the piers, '
         'with all seams overlapped and taped. That costs more in material and labor but stops ground moisture escaping at the edges. '
         f'The DOE&rsquo;s {src(S_BASC, "Building America guidance")} for sealed crawl spaces calls for seams overlapped (6 inches minimum, 12 inches recommended) and sealed with adhesive and tape.</p>'),
        ('diy', 'DIY vapor barrier cost',
         '<p>For an accessible, dry crawl space, a DIY install is mostly the cost of the liner, seam tape, fasteners for the walls and a knee pad or crawler. '
         'A 1,200 sq ft roll of 10 mil liner is $480 to $600 per HomeGuide&rsquo;s figures. The hard parts are sealing seams well in a cramped space and dealing with anything you find, '
         'such as wet soil, pests or damaged insulation. If water collects on the soil after rain, fix drainage before laying plastic; a liner over standing water traps it.</p>'),
        ('barrier-vs-encapsulation', 'When a barrier alone is enough',
         ul(['<b>Probably enough:</b> the crawl space is dry, insulation is intact and the house has no musty smell or humidity problem.',
             '<b>Probably not enough:</b> ducts or pipes sweat in summer, insulation is falling, wood is damp or there is visible mold. These point to humid air, not just ground moisture, and usually call for full '
             + a('/crawl-space/encapsulation-cost/', 'encapsulation') + '.'])
         + f'<p>The {src(S_EPA_MOLD, "EPA")} recommends keeping indoor humidity below 60 percent, ideally 30 to 50 percent. A cheap hygrometer left in the crawl space for a week in summer tells you which group you are in.</p>'),
        ('quotes', 'What to check in a vapor barrier quote',
         ol(['Square footage and liner thickness in mils, and whether it is reinforced.', 'Whether the liner runs up the walls and around piers, and how it is fastened.',
             'Whether seams are overlapped and taped.', 'Whether old plastic and debris are removed first.', 'What warranty covers the liner.'])),
    ],
    faq=[
        ('How much does a crawl space vapor barrier cost?', 'Typically $1,200 to $4,000 installed, or about $2 to $4 per square foot, according to HomeGuide.'),
        ('What thickness of vapor barrier is best for a crawl space?', 'Six mil is the minimum; 10 to 20 mil reinforced liners hold up better to foot traffic and are common in professional installs.'),
        ('Is a vapor barrier the same as encapsulation?', 'No. A vapor barrier is only the ground liner. Encapsulation adds sealing of vents and gaps, wall insulation and a drying method such as a dehumidifier.'),
        ('Can you put a vapor barrier over wet soil?', 'Fix the water first. A liner over standing water traps it. Drainage or a sump pump may be needed before the liner goes down.'),
    ],
    sources=[S_HG_ENCAP, S_BASC, S_EPA_MOLD],
    related=['/crawl-space/encapsulation-cost/', '/crawl-space/insulation-cost/', '/crawl-space/vented-vs-sealed/', '/moisture/sump-pump-cost/'],
)

INSUL = dict(
    path='/crawl-space/insulation-cost/', section='crawl', nav='Crawl space insulation', price='$500–$3,700',
    card='Spray foam, rigid board, blown-in and batts: price per square foot, removal of old insulation and R-values.',
    title='Crawl Space Insulation Cost by Type: Spray Foam, Board, Batts',
    desc='Crawl space insulation averages about $1,800 and typically costs $500 to $3,700, or $1.00 to $4.50 per square foot. Compare spray foam, foam board and batts.',
    h1='Crawl Space Insulation Cost',
    deck='Insulating a crawl space typically costs <b>$500 to $3,700</b>, with a national average around <b>$1,800</b>. Installed prices run about <b>$1.00 to $4.50 per square foot</b> depending on material and whether you insulate the walls or the floor above.',
    facts=[('$1,800', 'national average'), ('$500–$3,700', 'typical range'), ('$1.00–$4.50', 'per sq ft installed')],
    image=img('insulation'), caption='A weatherization worker installing insulation in a crawl space lined with plastic sheeting', crumbs=[C, ('Insulation cost', None)],
    sections=[
        ('by-type', 'Cost by insulation type',
         f'<p>Prices below are from {src(S_HG_INSUL, "HomeGuide")}. Totals assume a 1,000 sq ft crawl space with 3-foot walls, so wall jobs cover far fewer square feet than subfloor jobs.</p>'
         + table(['Type and location', 'Cost per sq ft', 'Total (1,000 sq ft, 3 ft walls)'], [
             ['Closed-cell spray foam, walls and subfloor', '$2.00 – $5.00', '$850 – $6,700'],
             ['Rigid foam board, walls', '$1.20 – $3.70', '$500 – $1,600'],
             ['Rigid foam board, subfloor', '$1.20 – $3.70', '$1,200 – $3,700'],
             ['Blown-in, subfloor', '$1.00 – $2.80', '$1,000 – $2,800'],
             ['Roll and batt, subfloor', '$0.90 – $1.40', '$900 – $1,400']])
         + '<p>Fiberglass batts are cheapest up front, but in damp crawl spaces they absorb moisture, sag and fall. That is why most sealed-crawl-space installs use foam on the walls instead.</p>'),
        ('walls-vs-floor', 'Insulate the walls or the floor?',
         '<p>The right location depends on whether the crawl space is vented or sealed:</p>'
         + ul(['<b>Vented crawl space:</b> the crawl space is treated as outdoors, so insulation goes in the floor above, between the joists, and the floor is air sealed.',
               '<b>Sealed (unvented) crawl space:</b> the crawl space is treated as part of the house, so insulation goes on the foundation walls and rim joists, and the floor above is left uninsulated.'])
         + f'<p>Wall insulation covers far less area. HomeGuide&rsquo;s example puts rigid board on 3-foot walls at $500 to $1,600, versus $1,200 to $3,700 for the same board on the subfloor. '
         f'{src(S_ESTAR, "ENERGY STAR")} points homeowners to Building Science Corporation guidance on how crawl spaces should be insulated, including diagrams. '
         'See ' + a('/crawl-space/vented-vs-sealed/', 'vented vs. sealed crawl spaces') + ' before choosing.</p>'),
        ('removal', 'Removing old insulation',
         '<p>Wet, moldy or fallen batts have to come out before new insulation goes in. HomeGuide puts removal and disposal at <b>$0.75 to $2.00 per square foot</b>; '
         f'{src(S_HA_REPAIR, "HomeAdvisor")} lists insulation removal and replacement together at $500 to $4,000. If insulation is moldy, removal may be part of a '
         + a('/crawl-space/mold-removal-cost/', 'mold remediation') + ' job instead.</p>'),
        ('r-value', 'R-value and cost',
         '<p>R-value measures resistance to heat flow. HomeGuide notes crawl space floors are commonly insulated to R-13 to R-30 depending on climate, with colder climates needing more. Higher R-values cost more per square foot:</p>'
         + table(['R-value', 'Foam board', 'Closed-cell spray foam', 'Roll and batt'], [
             ['R-6 to R-7', '$1.00 – $1.80', '$1.50 – $2.50', '$0.70 – $1.00'],
             ['R-12 to R-14', '$1.50 – $2.50', '$2.00 – $3.80', '$0.90 – $1.20'],
             ['R-18 to R-21', '$2.20 – $4.00', '$3.00 – $4.50', '$1.00 – $1.30'],
             ['R-22 to R-30', '$2.80 – $4.60', '$4.00 – $5.50', '$1.10 – $1.50']])
         + '<p>Check your local energy code for the required value; it varies by climate zone and by whether you insulate walls or the floor.</p>'),
        ('factors', 'Other cost factors',
         ul(['Crawl space height and access; tight spaces take longer.', 'Rim-joist air sealing, often done with spray foam at the same time.',
             'Moisture problems that must be fixed first; insulating a wet crawl space wastes money.', 'Whether a vapor barrier is installed at the same visit, which can save a separate trip.'])),
    ],
    faq=[
        ('How much does it cost to insulate a crawl space?', 'About $1,800 on average, with most jobs between $500 and $3,700, according to HomeGuide.'),
        ('Is spray foam worth it in a crawl space?', 'Closed-cell spray foam costs more ($2 to $5 per sq ft) but also air seals and resists moisture, which is why it is common on walls and rim joists in sealed crawl spaces.'),
        ('Should crawl space insulation go on the walls or under the floor?', 'Walls for a sealed crawl space; between the floor joists for a vented one. Doing both is usually unnecessary.'),
        ('Why is the insulation in my crawl space falling down?', 'Usually moisture. Damp fiberglass gets heavy and sags. Fix the moisture source before replacing it.'),
    ],
    sources=[S_HG_INSUL, S_HA_REPAIR, S_ESTAR],
    related=['/crawl-space/encapsulation-cost/', '/crawl-space/vented-vs-sealed/', '/crawl-space/vapor-barrier-cost/', '/crawl-space/repair-cost/'],
)

REPAIR = dict(
    path='/crawl-space/repair-cost/', section='crawl', nav='Crawl space repair &amp; cleanup', price='$4,500–$8,000',
    card='Average repair cost, prices by repair type and size, plus cleanup, pest removal and inspection costs.',
    title='Crawl Space Repair Cost: Prices by Repair Type and Size',
    desc='Crawl space repair averages about $6,000, with most jobs between $4,500 and $8,000. See costs by repair type, crawl space size, cleanup, pests and inspection.',
    h1='Crawl Space Repair Cost',
    deck='Crawl space repairs average about <b>$6,000</b>, with most homeowners paying <b>$4,500 to $8,000</b>. Small fixes can be a few hundred dollars; structural or water damage can push past $15,000.',
    facts=[('$6,000', 'average repair'), ('$4,500–$8,000', 'typical range'), ('$3–$5.50', 'per sq ft')],
    image=img('crawl'), caption='The inside of a crawl space', crumbs=[C, ('Repair cost', None)],
    sections=[
        ('by-type', 'Cost by repair type',
         f'<p>&ldquo;Crawl space repair&rdquo; covers very different jobs. {src(S_HA_REPAIR, "HomeAdvisor")} lists these ranges:</p>'
         + table(['Repair', 'Typical cost'], [
             ['Foundation issues', '$3,000 – $15,000'], ['Minor foundation crack repair', '$250 – $1,000'], ['Mudjacking (foundation leveling)', '$500 – $2,000'],
             ['Water damage', '$2,000 – $10,000'], ['Insulation removal and replacement', '$500 – $4,000'], ['Full encapsulation', '$1,500 – $15,000'],
             ['Waterproofing (drains, sump pumps)', '$1,500 – $15,000'], ['Vapor barrier replacement', '$1,000 – $3,000'], ['Mold remediation', '$1,000 – $6,000'],
             ['Pest extermination', '$200 – $4,000'], ['Rodent removal (minor)', '$180 – $610'], ['Support beam replacement', '$1,500 – $5,000 per beam']])),
        ('by-size', 'Cost by crawl space size',
         '<p>For whole-space work priced by area, HomeAdvisor uses about <b>$3 to $5.50 per square foot</b>:</p>'
         + table(['Size', 'Typical cost'], [['800 sq ft', '$2,400 – $4,400'], ['1,000 sq ft', '$3,000 – $5,500'], ['1,500 sq ft', '$4,500 – $8,200'],
                                          ['2,000 sq ft', '$6,000 – $11,000'], ['2,500 sq ft', '$7,500 – $14,000']])
         + '<p>Spot repairs, such as replacing one beam or sistering a few joists, are priced per item instead.</p>'),
        ('structural', 'Structural repairs: joists, beams and supports',
         f'<p>Sagging floors above a crawl space usually trace back to joists, beams or the piers under them. {src(S_HG_JOIST, "HomeGuide")} lists sistering at $200 to $1,000 per joist, '
         'full joist replacement at $500 to $2,500 per joist and supplemental support posts or beams at $1,000 to $5,000. A structural engineer&rsquo;s assessment costs $300 to $800 and is worth it before any large job. '
         'HomeGuide also notes tight crawl spaces raise labor costs by 20% to 50%. See our ' + a('/foundation/floor-joist-repair-cost/', 'floor joist repair cost guide') + '.</p>'),
        ('cleanup', 'Crawl space cleanup and inspection',
         '<p>Cleanup jobs remove debris, old plastic, fallen insulation and animal waste before other work. Costs depend on what is down there:</p>'
         + ul(['Inspection: $100 to $250 (HomeGuide).', 'Cleaning or repair before encapsulation: $500 to $8,000 (HomeGuide), most of that range driven by insulation removal and damage found.',
               'Insulation removal and replacement: $500 to $4,000 (HomeAdvisor).', 'Minor rodent removal: $180 to $610; broader pest extermination $200 to $4,000 (HomeAdvisor).'])
         + note('Animal droppings and dead pests can carry disease. Professionals use protective equipment and disposal methods; if you clean it yourself, wear a respirator and gloves and follow your local health department&rsquo;s guidance.', 'blue')),
        ('moisture', 'Water damage and moisture repairs',
         '<p>Water is the root cause of most crawl space repairs: rotted sill plates, moldy joists and sagging insulation all start with moisture. HomeAdvisor lists water damage repair at $2,000 to $10,000. '
         'Fix the source before or with the repair: gutters and grading outside, then ' + a('/moisture/french-drain-cost/', 'drainage') + ' or a '
         + a('/moisture/sump-pump-cost/', 'sump pump') + ' if water still gets in, then a ' + a('/crawl-space/vapor-barrier-cost/', 'vapor barrier') + ' or '
         + a('/crawl-space/encapsulation-cost/', 'encapsulation') + '.</p>'),
        ('quotes', 'Getting a fair repair quote',
         ol(['Ask for photos of the problem areas the contractor found, with locations.', 'Get the scope itemized: structural, moisture, cleanup and encapsulation as separate lines.',
             'For structural work, consider an independent structural engineer rather than relying only on the repair company&rsquo;s inspector.',
             'Ask whether permits are needed and who pulls them.', 'Compare at least three written quotes.'])),
    ],
    faq=[
        ('How much does crawl space repair cost?', 'About $6,000 on average, with most jobs between $4,500 and $8,000, according to HomeAdvisor. Minor repairs can be a few hundred dollars.'),
        ('How much does a crawl space inspection cost?', 'Typically $100 to $250, according to HomeGuide. Some repair companies offer free inspections, but those come with a sales pitch.'),
        ('Does homeowners insurance cover crawl space repair?', 'Usually only when damage is sudden and accidental from a covered peril, such as a burst pipe. Gradual moisture damage and wear are generally excluded. See ' + a('/foundation/insurance-coverage/', 'insurance and foundation repair') + '.'),
        ('Can I clean my own crawl space?', 'Removing debris and old plastic is DIY-friendly if the space is accessible. Mold, animal waste and wet insulation are better left to professionals.'),
    ],
    sources=[S_HA_REPAIR, S_HG_ENCAP, S_HG_JOIST],
    related=['/foundation/floor-joist-repair-cost/', '/crawl-space/mold-removal-cost/', '/crawl-space/encapsulation-cost/', '/foundation/repair-cost/'],
)

MOLD = dict(
    path='/crawl-space/mold-removal-cost/', section='crawl', nav='Crawl space mold removal', price='$500–$2,000',
    card='Mold remediation prices for crawl spaces, per square foot costs, and why fixing moisture matters more.',
    title='Crawl Space Mold Removal Cost and What Drives the Price',
    desc='Crawl space mold remediation typically costs $500 to $2,000, or about $10 to $25 per square foot. See what the job includes and how to keep mold away.',
    h1='Crawl Space Mold Removal Cost',
    deck='Removing mold from a crawl space usually costs <b>$500 to $2,000</b>, at roughly <b>$10 to $25 per square foot</b> of affected area. Bigger outbreaks, or mold that has spread into ducts or the house, cost more.',
    facts=[('$500–$2,000', 'typical crawl space job'), ('$10–$25', 'per sq ft of mold'), ('10 sq ft', 'EPA threshold for DIY')],
    image=img('mold'), caption='Mold growing on an interior wall', crumbs=[C, ('Mold removal cost', None)],
    sections=[
        ('cost', 'Crawl space mold remediation cost',
         f'<p>{src(S_TOH_MOLD, "This Old House")} puts crawl space mold remediation at <b>$500 to $2,000</b>, with professional remediation of any location averaging about $2,300. '
         'Per square foot of affected area, it lists $10 at the low end, $18 on average and $25 at the high end.</p>'
         + table(['Location', 'Typical cost'], [['Crawl space', '$500 – $2,000'], ['Basement', '$500 – $3,000'], ['Attic', '$1,000 – $4,000'],
                                              ['Bathroom', '$500 – $1,000'], ['HVAC system', '$3,000 – $10,000']])
         + f'<p>Other sources run higher: {src(S_HG_ENCAP, "HomeGuide")} lists mold remediation at $15 to $30 per square foot, or $1,500 to $4,000 on average, and '
         f'{src(S_HA_REPAIR, "HomeAdvisor")} lists crawl space mold remediation at $1,000 to $6,000. Expect quotes anywhere in that span depending on how much wood is affected.</p>'),
        ('what-is-included', 'What remediation includes',
         ol(['Finding and fixing the moisture source.', 'Containing the area so spores don&rsquo;t spread into the house.',
             'Removing moldy materials that can&rsquo;t be cleaned, such as wet fiberglass batts and debris.',
             'Cleaning and treating framing and subfloor, often by scrubbing, sanding or blasting, then drying.',
             'Sometimes encapsulating wood or applying a coating, and optionally clearance testing afterwards.'])
         + '<p>This Old House notes third-party clearance testing is an optional extra cost. If a remediation company also sells testing, consider an independent tester.</p>'),
        ('diy-threshold', 'When you can handle it yourself',
         f'<p>The {src(S_EPA_MOLD, "EPA")} says that if the moldy area is less than about 10 square feet, you can usually handle the job yourself following its guidelines. '
         'For more than 10 square feet, or a lot of water damage, it points to its professional remediation guidance. The EPA also says to scrub mold off hard surfaces with detergent and water and dry completely, '
         'and not to paint or caulk over moldy surfaces.</p>'
         + note('Crawl spaces are cramped and poorly ventilated, which makes DIY cleanup harder and exposure higher than the same area in an open room. Use proper respiratory protection or hire it out.', 'blue')),
        ('moisture', 'Fix the moisture or the mold comes back',
         f'<p>&ldquo;The key to mold control is moisture control,&rdquo; according to the EPA, which also says you must clean up the mold <em>and</em> fix the water problem. '
         'In a crawl space, that usually means some combination of:</p>'
         + ul([a('/crawl-space/vapor-barrier-cost/', 'A vapor barrier') + ' over exposed soil ($1,200 to $4,000).',
               a('/crawl-space/encapsulation-cost/', 'Full encapsulation') + ' to stop humid outdoor air ($3,000 to $15,000).',
               a('/crawl-space/dehumidifier-cost/', 'A crawl space dehumidifier') + ' ($1,000 to $3,500 installed).',
               'Outside drainage fixes: gutters, downspout extensions and grading that slopes away from the house.'])),
        ('insurance', 'Does insurance pay for crawl space mold?',
         '<p>This Old House advises contacting your insurer, noting that coverage is more likely after a sudden, covered event and that some policies require third-party inspections before paying. '
         'Mold from long-term humidity or seepage is commonly excluded. See ' + a('/foundation/insurance-coverage/', 'what homeowners insurance covers') + '.</p>'),
    ],
    faq=[
        ('How much does crawl space mold removal cost?', 'Typically $500 to $2,000 according to This Old House, though other cost guides report $1,000 to $6,000 for larger jobs.'),
        ('Is crawl space mold dangerous?', 'Mold can trigger allergic and respiratory symptoms, and air from a crawl space can move into the living space. The EPA&rsquo;s guidance is to clean it up and fix the moisture problem.'),
        ('Can I remove crawl space mold myself?', 'The EPA says areas under about 10 square feet can usually be handled by the homeowner. Larger areas or heavy water damage call for professional remediation.'),
        ('Will encapsulation stop crawl space mold?', 'Encapsulation addresses the humidity that feeds mold, but existing mold should be remediated first and the space kept dry, ideally below 60% relative humidity.'),
    ],
    sources=[S_TOH_MOLD, S_EPA_MOLD, S_HG_ENCAP, S_HA_REPAIR],
    related=['/moisture/mold-remediation-cost/', '/crawl-space/encapsulation-cost/', '/crawl-space/dehumidifier-cost/', '/crawl-space/repair-cost/'],
)

DEHUM = dict(
    path='/crawl-space/dehumidifier-cost/', section='crawl', nav='Crawl space dehumidifier', price='$1,000–$3,500',
    card='Unit-only vs. installed prices, whole-house options and how a dehumidifier fits into encapsulation.',
    title='Crawl Space Dehumidifier Cost: Unit Price and Installation',
    desc='A crawl space dehumidifier typically costs $1,000 to $3,500 installed, or $300 to $2,000 for the unit alone. Compare options and what to ask before you buy.',
    h1='Crawl Space Dehumidifier Installation Cost',
    deck='A professionally installed crawl space dehumidifier usually costs <b>$1,000 to $3,500</b>. The unit alone runs <b>$300 to $2,000</b>; installation adds drainage, mounting and sometimes a dedicated circuit.',
    facts=[('$1,000–$3,500', 'installed'), ('$300–$2,000', 'unit only'), ('30–50%', 'EPA ideal humidity')],
    image=img('dehumidifier'), caption='A dehumidifier', crumbs=[C, ('Dehumidifier cost', None)],
    sections=[
        ('cost', 'Dehumidifier cost: unit vs. installed',
         f'<p>Ranges from {src(S_HG_ENCAP, "HomeGuide")}:</p>'
         + table(['Option', 'Typical cost'], [['Dehumidifier unit only', '$300 – $2,000'], ['Crawl space unit, professionally installed', '$1,000 – $3,000'],
                                              ['Dehumidifier installation (as part of encapsulation)', '$1,000 – $3,500'], ['Whole-house unit, installed', '$1,500 – $3,500']])
         + f'<p>{src(S_FIXR_WP, "Fixr")} lists dehumidifier installation as part of basement waterproofing at $1,000 to $2,800, which falls inside the same band.</p>'),
        ('why', 'Why a sealed crawl space needs one',
         '<p>Once vents are closed and the soil is covered, moisture that still gets in (through the liner, the rim joist or from plumbing) needs somewhere to go. '
         f'The residential code, as summarized by the {src(S_BASC, "DOE Building America Solution Center")}, requires a drying mechanism in an unvented crawl space, such as a continuously running exhaust fan or a conditioned air supply. '
         'Many installers use a dedicated dehumidifier for this. Confirm with your contractor and local building official which method satisfies your code.</p>'),
        ('features', 'What separates a $300 unit from a $2,000 one',
         ul(['<b>Built for crawl spaces:</b> low-temperature operation, compact housings that can hang from joists and ducting options.',
             '<b>Capacity:</b> sized in pints per day; undersized units run constantly and still fail to keep up in humid summers.',
             '<b>Drainage:</b> a gravity drain or condensate pump so it never needs emptying.',
             '<b>Controls:</b> a built-in humidistat and, ideally, remote monitoring so you can see crawl space humidity without going down there.',
             '<b>Warranty:</b> machines wear out; compare warranty length and what it covers.'])
         + note('A portable room dehumidifier with a bucket is not a crawl space solution. Nobody empties it, and most aren&rsquo;t built for cool, damp conditions.')),
        ('target', 'What humidity to aim for',
         f'<p>The {src(S_EPA_MOLD, "EPA")} recommends keeping indoor relative humidity below 60 percent, ideally between 30 and 50 percent. '
         'Set the crawl space unit&rsquo;s humidistat in that range and check readings in the first summer. If the unit runs almost nonstop, look for a water source the encapsulation missed.</p>'),
        ('running-cost', 'Running costs and maintenance',
         '<p>A crawl space dehumidifier is a permanent appliance with an electricity cost and filter changes. Usage depends heavily on climate and how well the space is sealed, so ask the installer for the unit&rsquo;s rated power draw, '
         'multiply by your electricity rate and expected run hours, and factor that in when comparing it with a conditioned-air supply from your HVAC system.</p>'),
    ],
    faq=[
        ('How much does a crawl space dehumidifier cost?', 'Typically $1,000 to $3,000 installed, or $300 to $2,000 for the unit alone, according to HomeGuide.'),
        ('Do I need a dehumidifier if my crawl space is encapsulated?', 'A sealed crawl space needs some drying method under the residential code. A dehumidifier is common; a conditioned air supply or exhaust fan are alternatives.'),
        ('What humidity should a crawl space be?', 'Below 60% relative humidity, ideally 30 to 50%, in line with EPA guidance for homes.'),
        ('Can I install a crawl space dehumidifier myself?', 'Yes, if you can mount it, run its drain line and have a suitable outlet. Hire an electrician for any new circuit.'),
    ],
    sources=[S_HG_ENCAP, S_FIXR_WP, S_BASC, S_EPA_MOLD],
    related=['/crawl-space/encapsulation-cost/', '/crawl-space/vented-vs-sealed/', '/crawl-space/mold-removal-cost/', '/moisture/basement-waterproofing-cost/'],
)

CONVERT = dict(
    path='/crawl-space/basement-conversion-cost/', section='crawl', nav='Crawl space to basement', price='$50,000–$200,000',
    card='Digging out a crawl space into a full basement: costs per square foot, components and cheaper alternatives.',
    title='Crawl Space to Basement Conversion Cost and Alternatives',
    desc='Converting a crawl space to a finished basement typically costs $50,000 to $200,000, or $50 to $100 per square foot. See the cost breakdown and cheaper options.',
    h1='Crawl Space to Basement Conversion Cost',
    deck='Turning a crawl space into a finished basement typically costs <b>$50,000 to $200,000</b>, about <b>$50 to $100 per square foot</b>. It is one of the most expensive foundation projects, so compare it with an addition before committing.',
    facts=[('$50–$100', 'per sq ft, finished'), ('$50,000–$200,000', 'typical total'), ('$500–$2,000', 'permits')],
    image=img('excavation'), caption='Excavation work next to a house foundation', crumbs=[C, ('Basement conversion cost', None)],
    sections=[
        ('cost-by-size', 'Conversion cost by size',
         f'<p>{src(S_HG_DIG, "HomeGuide")} prices digging out and finishing a basement under an existing house as follows:</p>'
         + table(['Basement size', 'Dig out and finish'], [['800 sq ft', '$40,000 – $80,000'], ['1,000 sq ft', '$50,000 – $100,000'], ['1,200 sq ft', '$60,000 – $120,000'],
                                                           ['1,500 sq ft', '$75,000 – $150,000'], ['2,000 sq ft', '$100,000 – $200,000']])),
        ('breakdown', 'Where the money goes',
         table(['Component', 'Typical cost'], [['Crawl space excavation', '$20,000 – $45,000'], ['Underpinning to lower the floor', '$20,000 – $50,000'],
                                               ['Foundation benching (cheaper, loses floor area)', '$20,000 – $35,000'], ['Plumbing and drainage', '$6,300 – $17,000'],
                                               ['Finishing the basement', '$22,000 – $46,000'], ['Permits', '$500 – $2,000']])
         + f'<p>Source: {src(S_HG_DIG, "HomeGuide")}. Excavating under a standing house is slow, mostly hand or small-machine work, and existing footings must be underpinned or benched so the house doesn&rsquo;t move. '
         'A structural engineer&rsquo;s design and a building permit are standard.</p>'),
        ('alternatives', 'Cheaper alternatives',
         ul(['<b>Lift the house and build a basement under it:</b> HomeGuide lists $40,000 to $150,000 including finishing, and raising a house alone at $10,000 to $40,000.',
             '<b>Build an addition:</b> HomeGuide lists $22,500 to $74,000, often more space per dollar.',
             '<b>Encapsulate for storage:</b> if you mainly want dry storage, ' + a('/crawl-space/encapsulation-cost/', 'encapsulation') + ' at $3,000 to $15,000 makes a crawl space clean and usable without digging.'])),
        ('feasibility', 'Is your crawl space a candidate?',
         ul(['Soil and water table: high groundwater means heavy drainage and pumping costs.', 'Footing depth and condition: shallow or failing footings add underpinning cost.',
             'Access for excavation equipment and spoil removal.', 'Ceiling height you can realistically gain; local code sets minimum heights for habitable rooms.',
             'Utilities in the crawl space that must be moved.'])
         + note('Start with a structural engineer and a soils assessment before collecting contractor bids. It is the cheapest part of the project and it decides whether the rest is viable.')),
        ('timeline', 'How long it takes',
         '<p>HomeGuide puts a typical timeline at two to five weeks for the conversion, or several months when major obstacles such as rock, water or utility relocation come up.</p>'),
    ],
    faq=[
        ('How much does it cost to turn a crawl space into a basement?', 'Typically $50,000 to $200,000, or $50 to $100 per square foot including finishing, according to HomeGuide.'),
        ('Is converting a crawl space to a basement worth it?', 'It can add usable space, but an addition often costs less per square foot. Compare both with real quotes.'),
        ('Do I need a permit to dig out a crawl space?', 'Almost always. HomeGuide lists permit costs at $500 to $2,000, and an engineered design is typically required.'),
        ('Can you partially convert a crawl space?', 'Yes. Expanding a partial basement or digging out one section is common; HomeGuide lists expanding a partial basement at $20,000 to $80,000.'),
    ],
    sources=[S_HG_DIG],
    related=['/crawl-space/encapsulation-cost/', '/foundation/repair-cost/', '/moisture/basement-waterproofing-cost/', '/moisture/sump-pump-cost/'],
)

VENTED = dict(
    path='/crawl-space/vented-vs-sealed/', section='crawl', nav='Vented vs. sealed crawl spaces', price='Guide',
    card='How vented and sealed crawl spaces work, what the code requires and what each costs to do properly.',
    title='Vented vs. Sealed Crawl Space: Costs, Code and Which to Choose',
    desc='Vented vs. sealed crawl spaces explained: how each handles moisture, what the residential code requires for unvented crawl spaces, and what each approach costs.',
    h1='Vented vs. Sealed Crawl Spaces',
    deck='Older homes were built with vented crawl spaces on the theory that outside air dries them. Building science and the residential code now also allow <b>sealed (unvented) crawl spaces</b>, which keep humid outdoor air out instead.',
    facts=[('$1,200–$4,000', 'vapor barrier only'), ('$3,000–$15,000', 'full sealing'), ('1 cfm / 50 sq ft', 'code air supply rate')],
    image=img('barrier'), caption='A crawl space with a ground cover', crumbs=[C, ('Vented vs. sealed', None)],
    sections=[
        ('how-they-differ', 'How the two approaches differ',
         table(['', 'Vented crawl space', 'Sealed (unvented) crawl space'], [
             ['Foundation vents', 'Open', 'Closed and sealed'], ['Ground cover', 'Recommended', 'Required, continuous and sealed'],
             ['Insulation', 'In the floor above', 'On foundation walls and rim joists'], ['Ducts and pipes', 'Effectively outdoors', 'Inside the conditioned envelope'],
             ['Drying method', 'Outdoor air through vents', 'Dehumidifier, conditioned air or exhaust fan']])
         + f'<p>The DOE&rsquo;s {src(S_BASC, "Building America Solution Center")} and {src(S_ESTAR, "ENERGY STAR")} both publish guidance on closing and conditioning ventilated crawl spaces. '
         'ENERGY STAR links a guide that &ldquo;explains the issues and concerns with conventional ventilated crawlspaces&rdquo; and offers prescriptive improvements for converting them.</p>'),
        ('problem', 'Why vented crawl spaces can get damp',
         '<p>In warm, humid weather, outdoor air carries moisture into a cooler crawl space, where it can condense on ducts, pipes and framing. Add moisture rising from bare soil and a vented crawl space can end up damper than the air outside. '
         f'Signs include sweating ducts, sagging fiberglass batts, musty odors and mold. The {src(S_EPA_MOLD, "EPA")} recommends keeping indoor humidity below 60 percent, ideally 30 to 50 percent.</p>'),
        ('code', 'What the code requires for a sealed crawl space',
         '<p>As summarized by the Building America Solution Center from the International Residential Code (section R408.3):</p>'
         + ul(['Exposed earth covered with a continuous vapor retarder (6-mil polyethylene is typical), seams overlapped at least 6 inches (12 recommended) and sealed, extending up the walls.',
               'A drying mechanism, such as a continuously operating exhaust fan or a conditioned air supply.',
               'Where conditioned air is supplied, about 1 cfm per 50 square feet of under-floor area.'])
         + '<p>The summary cites the 2009 IRC; your local code edition and amendments may differ, so confirm with your building department.</p>'),
        ('costs', 'What each approach costs to do right',
         table(['Upgrade', 'Typical cost'], [
             ['Ground vapor barrier in a vented crawl space', '$1,200 – $4,000'], ['Floor insulation between joists (vented)', '$900 – $3,700 for 1,000 sq ft'],
             ['Full encapsulation (sealed)', '$3,000 – $15,000'], ['Wall insulation, rigid board (sealed)', '$500 – $1,600 for 1,000 sq ft, 3 ft walls'],
             ['Crawl space dehumidifier, installed', '$1,000 – $3,500']])
         + f'<p>Sources: {src(S_HG_ENCAP, "HomeGuide encapsulation")}, {src(S_HG_INSUL, "HomeGuide insulation")}.</p>'),
        ('which', 'Which should you choose?',
         ul(['<b>Stay vented</b> if the crawl space is consistently dry, the climate is dry and you have no humidity, mold or insulation problems. Add or repair a ground cover and keep vents clear.',
             '<b>Seal it</b> if you see condensation, damp insulation, mold or high humidity, or if ducts and the furnace live in the crawl space and you want them inside the conditioned envelope.'])
         + f'<p>ENERGY STAR cautions that sealing can trap indoor pollutants and recommends checking combustion appliance venting before and after if you have gas or oil equipment.</p>'),
    ],
    faq=[
        ('Should I close my crawl space vents?', 'Only as part of a full sealing job with a continuous liner and a drying method. Closing vents over bare soil can make moisture worse.'),
        ('Is a sealed crawl space better?', 'In humid climates it usually controls moisture better, and building science guidance favors it, but it costs more and needs a drying method.'),
        ('Does a sealed crawl space need a dehumidifier?', 'It needs some drying mechanism under the code: a dehumidifier, conditioned air supply or exhaust fan.'),
        ('How much does it cost to seal a crawl space?', 'Full encapsulation typically costs $3,000 to $15,000, or $3 to $10 per square foot, according to HomeGuide.'),
    ],
    sources=[S_BASC, S_ESTAR, S_EPA_MOLD, S_HG_ENCAP, S_HG_INSUL],
    related=['/crawl-space/encapsulation-cost/', '/crawl-space/insulation-cost/', '/crawl-space/dehumidifier-cost/', '/crawl-space/vapor-barrier-cost/'],
)

GUIDES = [ENCAP, BARRIER, INSUL, REPAIR, MOLD, DEHUM, CONVERT, VENTED]
