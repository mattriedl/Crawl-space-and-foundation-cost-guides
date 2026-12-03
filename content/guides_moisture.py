"""Basement water and mold cost guides."""
from .common import (S_EPA_MOLD, S_FIXR_FD, S_FIXR_SUMP, S_FIXR_WP, S_HG_ENCAP, S_HG_FOUND, S_TOH_MOLD, S_HA_REPAIR, a, img, note, ol, src, table, ul)

M = ('Water &amp; Mold', '/moisture/')

WATERPROOF = dict(
    path='/moisture/basement-waterproofing-cost/', section='moisture', nav='Basement waterproofing', price='$3,000–$10,000',
    card='Interior and exterior waterproofing prices by method, from sealants and drain tile to sump pumps.',
    title='Basement Waterproofing Cost: Interior and Exterior Methods',
    desc='Basement waterproofing averages about $5,000, with most jobs between $3,000 and $10,000. Compare interior drains, sump pumps, sealants and exterior methods.',
    h1='Basement Waterproofing Cost',
    deck='Basement waterproofing averages about <b>$5,000</b>, with most projects between <b>$3,000 and $10,000</b>, or roughly $3 to $10 per square foot. Interior drainage is the most common fix; exterior work costs more but stops water at the wall.',
    facts=[('$5,000', 'national average'), ('$3,000–$10,000', 'typical range'), ('$3–$10', 'per sq ft')],
    image=img('basement'), caption='New basement walls with an exterior waterproofing coating before backfill', crumbs=[M, ('Basement waterproofing cost', None)],
    sections=[
        ('by-method', 'Cost by waterproofing method',
         f'<p>From {src(S_FIXR_WP, "Fixr")} (updated February 2026):</p>'
         + table(['Method', 'Interior / exterior', 'Typical cost'], [
             ['Waterproof paint or sealant', 'Interior', '$1 – $8 per sq ft'], ['Sodium bentonite waterproofing', 'Exterior', '$2 – $5 per sq ft'],
             ['Interior perimeter drain (drain tile)', 'Interior', '$40 – $120 per linear ft'], ['French drain', 'Exterior', '$10 – $100 per linear ft'],
             ['Gutters and downspouts', 'Exterior', '$3 – $30 per linear ft'], [a('/moisture/sump-pump-cost/', 'Sump pump'), 'Interior', '$600 – $2,500'],
             ['Epoxy crack injection', 'Interior', '$250 – $1,000 per crack'], ['Vapor barrier', 'Interior', '$1,500 – $4,000'],
             ['Dehumidifier installation', 'Interior', '$1,000 – $2,800'], ['Soil regrading', 'Exterior', '$500 – $3,000']])),
        ('interior', 'Interior waterproofing',
         '<p>The standard interior system cuts a trench along the inside of the footing, lays perforated drain pipe in gravel and routes water to a sump pump, often with a dimpled membrane on the walls. '
         'It manages water that gets in rather than stopping it, but it avoids digging around the house and works well against groundwater pressure at the floor-wall joint. '
         'At $40 to $120 per linear foot, a 100-foot perimeter runs roughly $4,000 to $12,000 before the pump.</p>'),
        ('exterior', 'Exterior waterproofing',
         f'<p>Exterior work excavates to the footing, applies a membrane or coating, installs footing drains and backfills. {src(S_HG_FOUND, "HomeGuide")} lists foundation sealing at $1,500 to $7,300, including about $3,000 of excavation. '
         'Costs climb with depth, decks, driveways and landscaping in the way. It is most common on new construction or when the outside is already being dug up.</p>'),
        ('cheap-fixes', 'Start with the cheap fixes outside',
         f'<p>The {src(S_EPA_MOLD, "EPA")} advises making sure the ground slopes away from the foundation. Before paying for a drainage system, check:</p>'
         + ul(['Gutters are clean and sized for the roof.', 'Downspouts discharge several feet from the house.', 'Soil and mulch beds slope away from the walls.', 'Window wells drain and have covers.'])
         + '<p>Fixr lists gutters at $3 to $30 per linear foot and regrading at $500 to $3,000, far less than interior drainage.</p>'),
        ('sealants', 'Do waterproof paints work?',
         '<p>Fixr notes acrylic sealants are usually the most affordable, epoxy can cost up to five times as much and silicate sealants fall in between. Coatings help with dampness and minor seepage but rarely hold back active leaks under water pressure.</p>'),
        ('quotes', 'How to compare quotes',
         ol(['Ask each contractor to explain the water source and their reasoning.', 'Compare linear footage, pipe type and gravel, and whether the floor is patched.',
             'Get the sump pump model, pit size and whether a battery backup and alarm are included.', 'Check warranties: system warranties are often long, pump warranties shorter.'])),
    ],
    faq=[
        ('How much does it cost to waterproof a basement?', 'About $5,000 on average, with most jobs between $3,000 and $10,000, according to Fixr.'),
        ('Is interior or exterior waterproofing better?', 'Exterior stops water at the wall but costs more and requires excavation. Interior drainage is cheaper and effective against groundwater pressure.'),
        ('Does basement waterproofing add value?', 'A dry basement avoids damage and is easier to finish or sell. Keep warranties and invoices for future buyers.'),
        ('Can I waterproof a basement myself?', 'Gutter, downspout and grading fixes are DIY-friendly. Interior drains and exterior excavation are usually professional jobs.'),
    ],
    sources=[S_FIXR_WP, S_HG_FOUND, S_EPA_MOLD],
    related=['/moisture/sump-pump-cost/', '/moisture/french-drain-cost/', '/foundation/leak-repair-cost/', '/moisture/mold-remediation-cost/'],
)

MOLD = dict(
    path='/moisture/mold-remediation-cost/', section='moisture', nav='Mold remediation', price='$1,200–$3,750',
    card='Professional mold remediation prices by location, including attics and basements, and per square foot.',
    title='Mold Remediation Cost: By Location and Per Square Foot',
    desc='Professional mold remediation averages about $2,300, with most jobs from $1,200 to $3,750. See costs per square foot and for attics, basements and crawl spaces.',
    h1='Mold Remediation Cost',
    deck='Professional mold remediation averages about <b>$2,300</b>, with most jobs between <b>$1,200 and $3,750</b>, or roughly <b>$10 to $25 per square foot</b> of affected area.',
    facts=[('$2,300', 'average'), ('$1,200–$3,750', 'typical range'), ('$10–$25', 'per sq ft')],
    image=img('mold'), caption='Mold growing on an interior wall', crumbs=[M, ('Mold remediation cost', None)],
    sections=[
        ('by-location', 'Mold remediation cost by location',
         f'<p>From {src(S_TOH_MOLD, "This Old House")} (updated March 2026):</p>'
         + table(['Location', 'Typical cost'], [['Bathroom', '$500 – $1,000'], ['Crawl space', '$500 – $2,000'], ['Basement', '$500 – $3,000'],
                                              ['Attic', '$1,000 – $4,000'], ['HVAC system', '$3,000 – $10,000']])),
        ('per-square-foot', 'Cost per square foot',
         '<p>This Old House lists remediation at $10 per square foot at the low end, $18 on average and $25 at the high end. '
         f'{src(S_HG_ENCAP, "HomeGuide")} reports $15 to $30 per square foot. The rate covers containment, removal of unsalvageable material, cleaning, drying and disposal.</p>'
         + table(['Affected area', 'At $10/sq ft', 'At $25/sq ft'], [['25 sq ft', '$250', '$625'], ['50 sq ft', '$500', '$1,250'], ['100 sq ft', '$1,000', '$2,500'], ['200 sq ft', '$2,000', '$5,000']])
         + '<p>Most companies have a minimum charge, so very small jobs often cost more per square foot than this arithmetic shows.</p>'),
        ('attic', 'Attic mold remediation',
         '<p>Attic jobs ($1,000 to $4,000 per This Old House) cost more because mold spreads across roof sheathing, often the whole underside of the roof deck, and the cause is usually ventilation or a bathroom fan venting into the attic. '
         'Fix the ventilation and any roof leak at the same time, or the mold returns.</p>'),
        ('diy', 'When you can clean it yourself',
         f'<p>The {src(S_EPA_MOLD, "EPA")} says areas under about 10 square feet can usually be handled by the homeowner following its guidelines: scrub hard surfaces with detergent and water, dry completely, and don&rsquo;t paint or caulk over mold. '
         'Larger areas, or significant water damage, call for professional remediation.</p>'),
        ('moisture', 'Fixing the moisture source',
         '<p>The EPA&rsquo;s central point is that mold control is moisture control: clean up the mold <em>and</em> fix the water problem, and keep indoor humidity below 60 percent, ideally 30 to 50 percent. '
         'Depending on where the mold is, that may mean ' + a('/moisture/basement-waterproofing-cost/', 'basement waterproofing') + ', '
         + a('/crawl-space/encapsulation-cost/', 'crawl space encapsulation') + ' or a ' + a('/crawl-space/dehumidifier-cost/', 'dehumidifier') + '.</p>'),
        ('testing', 'Testing and clearance',
         '<p>This Old House lists third-party air quality or clearance testing after remediation as optional. If you test, use a company independent of the remediator. '
         'Visible mold doesn&rsquo;t need a test to justify removal.</p>'),
    ],
    faq=[
        ('How much does mold remediation cost?', 'About $2,300 on average, with most jobs between $1,200 and $3,750, according to This Old House.'),
        ('How much does attic mold remediation cost?', 'Typically $1,000 to $4,000, according to This Old House.'),
        ('Does homeowners insurance cover mold remediation?', 'Sometimes, if mold results from a sudden covered event. Mold from long-term humidity or leaks is often excluded; check with your insurer.'),
        ('Can I remove mold myself?', 'The EPA says areas under about 10 square feet can usually be handled by the homeowner following its guidance.'),
    ],
    sources=[S_TOH_MOLD, S_EPA_MOLD, S_HG_ENCAP],
    related=['/crawl-space/mold-removal-cost/', '/moisture/basement-waterproofing-cost/', '/crawl-space/dehumidifier-cost/', '/foundation/insurance-coverage/'],
)

SUMP = dict(
    path='/moisture/sump-pump-cost/', section='moisture', nav='Sump pump installation', price='$800–$2,000',
    card='Replacement vs. new-pit installation, pump types, battery backups and labor.',
    title='Sump Pump Replacement and Installation Cost',
    desc='Replacing a sump pump typically costs $350 to $1,000, while a new installation with a pit averages about $1,400. Compare pump types, battery backups and labor.',
    h1='Sump Pump Replacement and Installation Cost',
    deck='Replacing an existing sump pump typically costs <b>$350 to $1,000</b>. A new installation with a pit averages about <b>$1,400</b>, with most jobs between $800 and $2,000.',
    facts=[('$350–$1,000', 'replace existing pump'), ('$1,400', 'average new install'), ('$150–$250', 'add battery backup')],
    image=img('sump'), caption='A newly installed submersible sump pump in a basement pit', crumbs=[M, ('Sump pump cost', None)],
    sections=[
        ('cost', 'Sump pump cost',
         f'<p>From {src(S_FIXR_SUMP, "Fixr")}:</p>'
         + table(['Job', 'Typical cost'], [['Replace an existing pump (pump and labor)', '$350 – $1,000'], ['New installation (national average)', '$1,400'],
                                          ['Typical installed range', '$800 – $2,000'], ['High-end system (new pit, two pumps, buried drainage, backup, alarm)', 'up to $4,000']])
         + '<p>Fixr notes replacement usually takes one to three hours.</p>'),
        ('types', 'Pump types and prices',
         table(['Pump', 'Unit cost'], [['Pedestal', '$80 – $800'], ['Submersible', '$90 – $1,000'], ['Battery backup', '$150 – $2,000'],
                                      ['Water-powered backup', '$200 – $900'], ['Combination (electric and water)', '$500 – $1,500']])
         + '<p>Submersible pumps sit in the pit, run quieter and handle more water; pedestal pumps are cheaper and easier to service. Adding a battery backup to an existing pump costs $150 to $250, according to Fixr.</p>'),
        ('new-pit', 'New installation: what adds cost',
         table(['Item', 'Typical cost'], [['Digging the pit', '$500 – $1,200'], ['Burying the discharge pipe', '$250 – $2,000'], ['Above-ground discharge extension', '$150 – $400'],
                                         ['French drain, if needed', '$2,800 – $6,500'], ['Plumber labor', '$75 – $150 per hour']])
         + '<p>Source: Fixr. Breaking a basement floor, running drain tile to the pit and adding a dedicated circuit are the biggest variables.</p>'),
        ('backup', 'Do you need a backup pump?',
         '<p>Primary pumps fail most often in storms, exactly when the power goes out. A battery backup ($150 to $2,000) or a water-powered backup ($200 to $900, which needs municipal water pressure) '
         'keeps running without electricity. A high-water alarm is a cheap add-on that warns you before the floor gets wet.</p>'),
        ('signs', 'Signs it is time to replace',
         ul(['The pump runs constantly or cycles on and off rapidly.', 'It is noisy, vibrates or the motor hums without pumping.', 'Visible rust, or the float sticks.',
             'It is many years old with no service history.', 'It struggled to keep up in the last heavy rain.'])),
        ('discharge', 'Where the water goes',
         '<p>Discharge lines should carry water well away from the foundation so it doesn&rsquo;t cycle back. Many municipalities restrict discharging into sanitary sewers; check local rules before tying in.</p>'),
    ],
    faq=[
        ('How much does it cost to replace a sump pump?', 'About $350 to $1,000 including the pump and labor, according to Fixr.'),
        ('How much does it cost to install a new sump pump and pit?', 'About $1,400 on average, with most jobs $800 to $2,000; complex systems can reach $4,000.'),
        ('Is a battery backup sump pump worth it?', 'If you rely on a sump pump and lose power in storms, a backup is inexpensive insurance against a flooded basement.'),
        ('Can I replace a sump pump myself?', 'Swapping a like-for-like pump in an existing pit is a common DIY job. New pits, drainage and electrical work are better left to professionals.'),
    ],
    sources=[S_FIXR_SUMP, S_FIXR_WP],
    related=['/moisture/basement-waterproofing-cost/', '/moisture/french-drain-cost/', '/foundation/leak-repair-cost/', '/crawl-space/encapsulation-cost/'],
)

FRENCH = dict(
    path='/moisture/french-drain-cost/', section='moisture', nav='French drain installation', price='$2,800–$6,500',
    card='Interior and exterior French drain prices per linear foot, by length and by location.',
    title='French Drain Installation Cost Per Linear Foot',
    desc='French drain installation averages about $5,000, typically $2,800 to $6,500. Exterior drains run $10 to $100 per linear foot and interior drains $40 to $100.',
    h1='French Drain Installation Cost',
    deck='Installing a French drain averages about <b>$5,000</b>, with most jobs between <b>$2,800 and $6,500</b>. Exterior drains cost $10 to $100 per linear foot; interior basement drains cost more because the floor must be cut.',
    facts=[('$5,000', 'national average'), ('$10–$100', 'per ft, exterior'), ('$40–$100', 'per ft, interior')],
    image=img('drain'), caption='A drainage trench with gravel and pipe', crumbs=[M, ('French drain cost', None)],
    sections=[
        ('cost', 'French drain cost per linear foot',
         f'<p>From {src(S_FIXR_FD, "Fixr")}:</p>'
         + table(['Type', 'Cost per linear foot', 'Average'], [['Exterior', '$10 – $100', '$25'], ['Interior', '$40 – $100', '$50'], ['Shallow exterior (about 2 in of gravel)', '$10 – $50', ''],
                                                             ['Deep footing / perimeter drain', '$80 – $100', '']])),
        ('by-length', 'Cost by length',
         table(['Length', 'Exterior', 'Interior'], [['50 ft', '$1,250 – $2,000', '$2,500 – $3,000'], ['100 ft', '$3,500 – $4,000', '$5,000 – $6,000'], ['150 ft', '$4,250 – $5,000', '$7,500 – $9,000']])
         + '<p>Source: Fixr. Fixr&rsquo;s per-foot ranges and length examples don&rsquo;t line up exactly, so treat these as ballparks and price your job from real quotes.</p>'),
        ('by-location', 'Cost by location',
         table(['Location', 'Per linear foot'], [['Yard', '$20 – $30'], ['Crawl space', '$25 – $35'], ['Around a patio', '$25 – $40'], ['Along a retaining wall', '$25 – $50'],
                                                ['Under a deck', '$35 – $45'], ['Driveway', '$45 – $55'], ['Garage', '$50 – $60'], ['Around the house', '$50 – $80'], ['Basement', '$60 – $70']])
         + '<p>Source: Fixr. Anything that has to be cut and patched, like a driveway or basement slab, costs more per foot than open yard.</p>'),
        ('extras', 'Other costs',
         ul(['Permits: $50 to $100.', 'Inspection: $150 to $250.', 'Storm drain connection: $100 to $200.', 'Sump pump if the drain can&rsquo;t daylight by gravity: see '
             + a('/moisture/sump-pump-cost/', 'sump pump costs') + '.'])
         + '<p>Source: Fixr. Pipe itself is inexpensive (about $1 to $1.50 per foot for 4-inch pipe); labor and excavation are most of the price.</p>'),
        ('when', 'When a French drain is the right fix',
         ul(['Surface water pools against the foundation after rain and grading alone can&rsquo;t fix it.', 'A soggy yard drains toward the house.',
             'Groundwater pushes into a basement or crawl space (interior or perimeter drain).'])
         + '<p>Fix gutters and downspouts first; they are often the real source of water at the foundation and cost far less.</p>'),
    ],
    faq=[
        ('How much does a French drain cost?', 'About $5,000 on average, with most jobs between $2,800 and $6,500, according to Fixr.'),
        ('How much is a French drain per foot?', 'Exterior drains run about $10 to $100 per linear foot (average $25); interior drains about $40 to $100 (average $50).'),
        ('Is an interior or exterior French drain better?', 'Exterior drains intercept water before it reaches the foundation; interior drains manage water already reaching the basement and usually feed a sump pump.'),
        ('Do French drains need a permit?', 'Sometimes. Fixr lists permits at $50 to $100 where required; check with your local building department.'),
    ],
    sources=[S_FIXR_FD, S_FIXR_SUMP],
    related=['/moisture/sump-pump-cost/', '/moisture/basement-waterproofing-cost/', '/foundation/leak-repair-cost/', '/crawl-space/vapor-barrier-cost/'],
)

GUIDES = [WATERPROOF, MOLD, SUMP, FRENCH]
