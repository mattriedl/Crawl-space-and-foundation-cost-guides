"""Foundation cost guides."""
from .common import (S_FIXR_FD, S_HG_ENCAP, S_FIXR_WP, S_HA_REPAIR, S_HG_FOUND, S_HG_JOIST, S_HG_MUD, S_NERD, S_EPA_MOLD, a, img, note, ol, src, table, ul)

F = ('Foundation', '/foundation/')

ENGINEER = ('<p>Before paying for major foundation work, consider an independent structural engineer. HomeGuide puts an engineer&rsquo;s assessment at '
            '$300 to $800 in its floor joist guide; that report tells you what is actually wrong and gives every contractor the same scope to bid on, '
            'which is the best protection against both under- and over-selling.</p>')

REPAIR = dict(
    path='/foundation/repair-cost/', section='foundation', nav='Foundation repair', price='$250–$20,000',
    card='Costs by problem and repair method, per-pier pricing and costs for slab, crawl space and basement foundations.',
    title='Foundation Repair Cost: Prices by Problem, Method and Pier',
    desc='Foundation repair runs $250 to $800 for minor cracks and $4,500 to $20,000 for settling or bowed walls. See costs by repair method, foundation type and pier.',
    h1='Foundation Repair Cost',
    deck='Minor crack repairs cost <b>$250 to $800</b>, while fixing settling, sinking or bowed walls typically costs <b>$4,500 to $20,000</b>. What you pay depends on the cause, the repair method and your foundation type.',
    facts=[('$250–$800', 'minor crack repair'), ('$4,500–$20,000', 'settling or bowed walls'), ('$1,000–$1,600', 'per steel pier')],
    image=img('foundation'), caption='Poured concrete foundation walls of a house during construction, coated for waterproofing', crumbs=[F, ('Repair cost', None)],
    sections=[
        ('by-problem', 'Foundation repair cost by problem',
         f'<p>Ranges from {src(S_HG_FOUND, "HomeGuide")}:</p>'
         + table(['Problem', 'Typical cost'], [
             ['Minor cracks', '$250 – $800'], ['Foundation leaks', '$2,000 – $12,000'], ['Bowed foundation walls', '$5,000 – $15,000'],
             ['Settling, sinking or bowed walls (major repair)', '$4,500 – $20,000']])
         + '<p>Most homeowners with hairline cracks and no other symptoms land at the low end. Doors that stick, sloping floors, stair-step cracks in brick and gaps around windows point to movement, which costs far more to fix.</p>'),
        ('by-method', 'Cost by repair method',
         table(['Method', 'What it does', 'Typical cost'], [
             ['Crack injection or stitching', 'Seals or bonds a crack in concrete', '$250 – $800 per crack'],
             ['Foundation sealing', 'Exterior waterproofing, often with excavation', '$1,500 – $7,300'],
             ['Mudjacking / slab jacking', 'Pumps grout under a sunken slab to lift it', '$4,500 – $9,000 for a foundation slab'],
             ['Wall anchors, carbon fiber straps, helical tiebacks', 'Stabilize bowing walls', '$5,000 – $15,000'],
             ['Piering or underpinning', 'Transfers load to deeper, stable soil or rock', '$10,000 – $20,000 typical; $30,000+ for large jobs']])
         + f'<p>Source: {src(S_HG_FOUND, "HomeGuide")}. Slab lifting figures are for a 1,500 sq ft foundation slab from {src(S_HG_MUD, "HomeGuide&rsquo;s mudjacking guide")}.</p>'),
        ('per-pier', 'Foundation repair cost per pier',
         '<p>Piering is priced per pier, and the number of piers depends on how much of the house has settled and how far apart the engineer specifies them. '
         'HomeGuide lists steel piers at <b>$1,000 to $1,600 per pier</b>, and piering or underpinning jobs at $10,000 to $20,000 overall.</p>'
         + table(['Piers', 'At $1,000 each', 'At $1,600 each'], [['6', '$6,000', '$9,600'], ['10', '$10,000', '$16,000'], ['15', '$15,000', '$24,000']])
         + '<p>The table is arithmetic on HomeGuide&rsquo;s per-pier range and excludes engineering, permits, landscaping and interior cosmetic repair. '
         'Ask quotes to state the pier type (push pier, helical pier), the depth or load they will be driven to, and the warranty, which is often transferable.</p>'),
        ('by-type', 'Cost by foundation type',
         table(['Foundation type', 'Typical repair cost'], [
             ['Concrete slab', '$1,000 – $10,000'], ['Crawl space', '$2,500 – $8,000 (can exceed $15,000)'], ['Pier and beam', '$2,000 – $15,000+'],
             ['Basement', '$500 – $2,000 minor; $2,500 – $25,000 major']])
         + f'<p>Source: {src(S_HG_FOUND, "HomeGuide")}. See the detailed guides for '
         + a('/foundation/slab-repair-cost/', 'slab foundations') + ', ' + a('/foundation/pier-and-beam-repair-cost/', 'pier and beam foundations') + ' and '
         + a('/crawl-space/repair-cost/', 'crawl spaces') + '.</p>'),
        ('signs', 'Warning signs that need a professional',
         ul(['Cracks wider than about 1/4 inch, or cracks that are growing.', 'Horizontal cracks or bowing in basement or block walls.',
             'Stair-step cracks in brick or block.', 'Doors and windows that stick or show gaps at the top corners.', 'Sloping or bouncy floors.', 'Water coming through cracks.'])
         + note('Small vertical hairline cracks in poured concrete are common as concrete cures. Mark the ends with a pencil and date; if they grow, get an assessment.')),
        ('engineer', 'Get an independent assessment first', ENGINEER),
        ('insurance', 'Will insurance pay?',
         f'<p>Usually not for settling. According to {src(S_NERD, "NerdWallet")}, homeowners insurance generally covers foundation damage only when it is caused by a covered peril and is sudden and accidental, '
         'such as a burst pipe. Settling, gradual cracks, poor construction and maintenance-related damage are generally excluded, and floods and earthquakes need separate policies. '
         'Read our ' + a('/foundation/insurance-coverage/', 'guide to insurance and foundation repair') + '.</p>'),
    ],
    faq=[
        ('How much does foundation repair cost on average?', 'Minor crack repairs cost $250 to $800; major repairs for settling or bowed walls typically cost $4,500 to $20,000, according to HomeGuide.'),
        ('How much does foundation repair cost per pier?', 'HomeGuide lists steel piers at about $1,000 to $1,600 each. Most piering jobs need several piers.'),
        ('Is foundation repair covered by homeowners insurance?', 'Generally only when a covered, sudden event such as a burst pipe causes it. Settling and gradual cracking are usually excluded.'),
        ('Should I buy a house that needed foundation repair?', 'It can be fine if the repair was engineered, permitted and comes with a transferable warranty. Ask for the engineer&rsquo;s report and warranty paperwork.'),
        ('Do I need a structural engineer for foundation repair?', 'For anything beyond minor cracks it is strongly recommended. An independent report defines the scope so you can compare contractor bids fairly.'),
    ],
    sources=[S_HG_FOUND, S_HG_MUD, S_HG_JOIST, S_NERD],
    related=['/foundation/crack-repair-cost/', '/foundation/slab-repair-cost/', '/calculators/foundation-repair-cost-calculator/', '/foundation/insurance-coverage/'],
)

CRACK = dict(
    path='/foundation/crack-repair-cost/', section='foundation', nav='Foundation crack repair', price='$250–$800',
    card='Per-crack repair prices, which cracks are cosmetic and which signal structural movement.',
    title='Foundation Crack Repair Cost and Which Cracks Matter',
    desc='Foundation crack repair typically costs $250 to $800 per crack for epoxy injection or stitching. Learn which cracks are cosmetic and which signal movement.',
    h1='Foundation Crack Repair Cost',
    deck='Repairing a single foundation crack with epoxy or polyurethane injection or crack stitching typically costs <b>$250 to $800</b>. The real question is whether the crack is cosmetic or a sign of movement that needs a bigger repair.',
    facts=[('$250–$800', 'per crack'), ('$250–$1,000', 'per crack, epoxy injection (Fixr)'), ('$4,500+', 'if the cause is settling')],
    image=img('crack'), caption='Cracks in a building foundation, filled after ground subsidence', crumbs=[F, ('Crack repair cost', None)],
    sections=[
        ('cost', 'Crack repair cost',
         f'<p>{src(S_HG_FOUND, "HomeGuide")} puts crack repair by epoxy injection or crack stitching at <b>$250 to $800 per crack</b>. '
         f'{src(S_FIXR_WP, "Fixr")} lists epoxy crack injection at $250 to $1,000 per crack, and {src(S_HA_REPAIR, "HomeAdvisor")} lists minor foundation crack repair at $250 to $1,000.</p>'
         + table(['Repair', 'Typical cost', 'Best for'], [
             ['Epoxy injection', '$250 – $1,000 per crack', 'Bonding a structural crack in poured concrete once movement has stopped'],
             ['Polyurethane injection', 'Similar per-crack pricing', 'Sealing leaking cracks; stays flexible'],
             ['Crack stitching', '$250 – $800 per crack', 'Reinforcing cracks with metal staples or carbon fiber'],
             ['Repair for the cause (piers, anchors)', '$4,500 – $20,000', 'Cracks caused by settling or bowing walls']])),
        ('types', 'Which cracks are serious?',
         table(['Crack', 'What it usually means'], [
             ['Thin vertical hairline crack in poured concrete', 'Often shrinkage during curing; monitor and seal if it leaks'],
             ['Diagonal crack from a window or corner', 'Can be shrinkage or differential settling; monitor width'],
             ['Horizontal crack in a block or poured wall', 'Soil pressure pushing the wall in; get an assessment'],
             ['Stair-step crack in block or brick', 'Settling or wall movement; get an assessment'],
             ['Crack wider at one end, or growing', 'Active movement; get an assessment']])
         + '<p>These are general patterns, not a diagnosis. Only someone who sees the crack in context, ideally a structural engineer, can tell you whether it is structural.</p>'),
        ('monitor', 'How to monitor a crack',
         ol(['Mark both ends of the crack with a pencil line and the date.', 'Measure the widest point with a crack gauge or a set of feeler gauges.',
             'Photograph it with a ruler for scale.', 'Check again every few months and after heavy rain or drought.', 'If it lengthens, widens or one side shifts out of plane, call a professional.'])),
        ('leaks', 'Cracks that leak',
         '<p>A crack that lets water in is a water problem first. Injection can seal it, but if water pressure from outside is high, it may find another path. '
         'See our ' + a('/foundation/leak-repair-cost/', 'foundation leak repair') + ' and ' + a('/moisture/basement-waterproofing-cost/', 'basement waterproofing') + ' cost guides.</p>'),
        ('diy', 'DIY crack repair kits',
         '<p>Homeowner injection kits are available for sealing small, stable, non-structural cracks in poured concrete. They are not a fix for horizontal cracks, bowing walls or cracks that keep growing, '
         'and sealing a crack hides the evidence you would need to monitor it. Photograph and measure it first.</p>'),
        ('engineer', 'When to call a structural engineer', ENGINEER),
    ],
    faq=[
        ('How much does it cost to fix a crack in a foundation?', 'About $250 to $800 per crack for injection or stitching, according to HomeGuide. Cracks caused by settling need a larger repair.'),
        ('Are hairline foundation cracks normal?', 'Thin vertical hairline cracks in poured concrete are common from shrinkage. Monitor them; growing, horizontal or stair-step cracks deserve an assessment.'),
        ('Is epoxy or polyurethane better for foundation cracks?', 'Epoxy bonds and restores strength in stable cracks; polyurethane foam stays flexible and is often used to stop leaks. A contractor should explain why they chose one.'),
        ('Does homeowners insurance cover foundation cracks?', 'NerdWallet says homeowners insurance doesn&rsquo;t usually cover foundation cracks, because they typically develop gradually.'),
    ],
    sources=[S_HG_FOUND, S_FIXR_WP, S_HA_REPAIR, S_HG_JOIST, S_NERD],
    related=['/foundation/repair-cost/', '/foundation/leak-repair-cost/', '/moisture/basement-waterproofing-cost/', '/foundation/insurance-coverage/'],
)

LEAK = dict(
    path='/foundation/leak-repair-cost/', section='foundation', nav='Foundation leak repair', price='$2,000–$12,000',
    card='What it costs to stop water coming through a foundation, from crack injection to drains and exterior sealing.',
    title='Foundation Leak Repair Cost: From Crack Sealing to Drainage',
    desc='Fixing a leaking foundation typically costs $2,000 to $12,000, but one leaking crack can be $250 to $1,000. Compare repair methods and what drives the price.',
    h1='Foundation Leak Repair Cost',
    deck='Stopping water coming through a foundation typically costs <b>$2,000 to $12,000</b>. A single leaking crack may be a few hundred dollars; persistent seepage usually needs drainage or exterior sealing.',
    facts=[('$2,000–$12,000', 'typical leak repair'), ('$250–$1,000', 'one leaking crack'), ('$40–$120', 'per linear ft, interior drain')],
    image=img('basement'), caption='Basement walls with an exterior waterproofing coating before backfill', crumbs=[F, ('Leak repair cost', None)],
    sections=[
        ('cost', 'Foundation leak repair cost',
         f'<p>{src(S_HG_FOUND, "HomeGuide")} lists fixing foundation leaks at <b>$2,000 to $12,000</b>. Where your job lands depends on whether the water comes through one crack or along the whole wall.</p>'
         + table(['Fix', 'Typical cost'], [
             ['Epoxy or polyurethane crack injection', '$250 – $1,000 per crack'], ['Interior perimeter drain (drain tile)', '$40 – $120 per linear ft'],
             ['Sump pump', '$600 – $2,500'], ['Exterior French drain', '$10 – $100 per linear ft'],
             ['Gutters and downspouts', '$3 – $30 per linear ft'], ['Regrading soil away from the house', '$500 – $3,000'],
             ['Exterior foundation sealing with excavation', '$1,500 – $7,300']])
         + f'<p>Sources: {src(S_FIXR_WP, "Fixr basement waterproofing")} (updated February 2026) and HomeGuide (exterior sealing).</p>'),
        ('find-source', 'Find the water source first',
         ul(['<b>Leaks after heavy rain only:</b> often gutters, downspouts dumping at the foundation, or soil sloping toward the house.',
             '<b>A single wet crack:</b> crack injection may solve it.', '<b>Water at the floor-wall joint or across the floor:</b> hydrostatic pressure from groundwater; usually needs interior drainage and a sump pump.',
             '<b>Dampness without visible leaks:</b> may be condensation, which needs dehumidification rather than waterproofing.'])
         + f'<p>The {src(S_EPA_MOLD, "EPA")} advises making sure the ground slopes away from the building foundation and fixing water problems as soon as possible. Outside fixes are usually the cheapest place to start.</p>'),
        ('interior-vs-exterior', 'Interior vs. exterior repairs',
         '<p><b>Interior systems</b> (drain tile along the footing, a sump pump, wall membranes) manage water that gets in and pump it out. They avoid digging around the house and are the most common basement fix. '
         '<b>Exterior systems</b> (excavating to the footing, sealing the wall and installing drains) stop water before it reaches the wall, but excavation is disruptive and more expensive. '
         'See the ' + a('/moisture/basement-waterproofing-cost/', 'basement waterproofing cost guide') + ' for a full comparison.</p>'),
        ('crawl-space', 'Leaks into a crawl space',
         '<p>In a crawl space, water usually arrives through block walls or rises across the soil. The fixes are similar but cheaper per foot: '
         'Fixr lists a French drain in a crawl space at $25 to $35 per linear foot, and HomeGuide lists an interior crawl space drainage system with pump at $800 to $3,000. '
         'Then a ' + a('/crawl-space/vapor-barrier-cost/', 'vapor barrier') + ' or ' + a('/crawl-space/encapsulation-cost/', 'encapsulation') + ' keeps the space dry.</p>'),
        ('quotes', 'Comparing quotes',
         ol(['Ask each contractor where they believe the water is coming from and why.', 'Get linear footage, pipe type and sump pump model in writing.',
             'Ask whether the system includes a battery backup pump and a discharge line that carries water away from the house.', 'Compare warranties: many interior drain systems carry long warranties, pumps much shorter.'])),
    ],
    faq=[
        ('How much does it cost to fix a leaking foundation?', 'Typically $2,000 to $12,000, according to HomeGuide. A single leaking crack may cost $250 to $1,000 to inject.'),
        ('Can a leaking foundation be fixed from the inside?', 'Yes. Interior drain tile and a sump pump are the most common fix and avoid excavation, though they manage water rather than stop it at the wall.'),
        ('Does homeowners insurance cover a leaking foundation?', 'Usually not for gradual seepage. Policies generally cover sudden, accidental damage from covered perils; flood requires separate coverage.'),
        ('Will sealing paint stop basement leaks?', 'Waterproof paints and sealants ($1 to $8 per sq ft per Fixr) can help with dampness but rarely stop active leaks under water pressure.'),
    ],
    sources=[S_HG_FOUND, S_FIXR_WP, S_FIXR_FD, S_HG_ENCAP, S_EPA_MOLD],
    related=['/moisture/basement-waterproofing-cost/', '/moisture/sump-pump-cost/', '/moisture/french-drain-cost/', '/foundation/crack-repair-cost/'],
)

SLAB = dict(
    path='/foundation/slab-repair-cost/', section='foundation', nav='Slab foundation repair', price='$1,000–$10,000',
    card='Costs to repair or lift a concrete slab foundation: mudjacking, foam jacking, piers and crack sealing.',
    title='Slab Foundation Repair Cost: Mudjacking, Foam and Piers',
    desc='Slab foundation repair typically costs $1,000 to $10,000. Compare mudjacking at $3 to $6 per sq ft, foam jacking at $5 to $25 and piering for settling slabs.',
    h1='Concrete Slab Foundation Repair Cost',
    deck='Repairing a concrete slab foundation typically costs <b>$1,000 to $10,000</b>. Lifting a whole slab or piering under it can cost far more, so the method matters as much as the size.',
    facts=[('$1,000–$10,000', 'typical slab repair'), ('$3–$6', 'per sq ft, mudjacking'), ('$5–$25', 'per sq ft, foam jacking')],
    image=img('slab'), caption='Patched cracks along a concrete foundation after the ground beneath it settled', crumbs=[F, ('Slab repair cost', None)],
    sections=[
        ('cost', 'Slab foundation repair cost',
         f'<p>{src(S_HG_FOUND, "HomeGuide")} lists slab foundation repair at <b>$1,000 to $10,000</b>. Common repairs include sealing cracks, lifting sunken sections and installing piers under the slab&rsquo;s edges or interior.</p>'),
        ('lifting', 'Slab lifting: mudjacking vs. foam jacking',
         f'<p>Prices from {src(S_HG_MUD, "HomeGuide&rsquo;s slab lifting guide")}:</p>'
         + table(['Method', 'Cost per sq ft', 'Foundation slab (1,500 sq ft)'], [
             ['Mudjacking (cement slurry)', '$3 – $6', '$4,500 – $9,000'], ['Foam jacking (polyurethane)', '$5 – $25', '$10,000 – $25,000'], ['Sandjacking', '$3 – $7', 'Not listed']])
         + '<p>Mudjacking pumps a heavy cement-based grout through larger holes; foam jacking injects lightweight expanding polyurethane through smaller holes and cures fast. '
         'Neither fixes soil that keeps moving. If the slab is settling because of deep soil problems, piering is often the long-term fix.</p>'),
        ('other-slabs', 'Lifting other slabs',
         table(['Project', 'Mudjacking', 'Foam jacking'], [
             ['Sidewalk (100 sq ft)', '$300 – $600', '$800 – $1,800'], ['Patio or porch (150 sq ft)', '$450 – $900', '$1,100 – $2,300'],
             ['Garage floor (360 sq ft)', '$1,100 – $2,200', '$2,500 – $5,400'], ['Driveway (450 sq ft)', '$1,400 – $2,700', '$3,000 – $7,000'],
             ['Basement floor (800 sq ft)', '$2,400 – $4,800', '$5,000 – $12,000']])
         + '<p>Source: HomeGuide. A sunken patio or walk that tilts toward the house can send water to the foundation, so fixing it is also a drainage repair.</p>'),
        ('piers', 'Piering a slab',
         '<p>When a slab settles because the soil beneath it compresses or shrinks, piers driven to stable soil can support and sometimes lift it. HomeGuide lists steel piers at $1,000 to $1,600 per pier and '
         'piering or underpinning jobs at $10,000 to $20,000. See ' + a('/foundation/repair-cost/#per-pier', 'cost per pier') + '.</p>'),
        ('plumbing', 'Plumbing under the slab',
         '<p>Leaking supply or drain lines under a slab can wash out or swell soil and cause settling. Many foundation companies recommend a plumbing leak test before slab repair; '
         'fixing a leak first keeps the repair from failing. Accidental water discharge from plumbing is one of the perils homeowners policies may cover, '
         'per ' + a('/foundation/insurance-coverage/', 'our insurance guide') + ', so document it.</p>'),
        ('signs', 'Signs of slab movement',
         ul(['Cracks in tile or floors that keep growing.', 'Doors that stick or won&rsquo;t latch.', 'Gaps between baseboards and the floor.', 'Exterior brick cracks in a stair-step pattern.',
             'Sloping floors you can feel or see with a level.'])),
    ],
    faq=[
        ('How much does it cost to repair a slab foundation?', 'Typically $1,000 to $10,000, according to HomeGuide. Lifting an entire slab or installing many piers costs more.'),
        ('Is mudjacking or foam jacking better?', 'Mudjacking is cheaper per square foot ($3 to $6); foam jacking ($5 to $25) is lighter and uses smaller holes. Neither fixes ongoing deep soil movement.'),
        ('How long does mudjacking last?', 'It depends on soil and drainage. If the cause of settling is not fixed, slabs can settle again.'),
        ('Can a cracked slab foundation be repaired?', 'Yes. Cosmetic cracks can be sealed; cracks from settling need the cause addressed, often with piers.'),
    ],
    sources=[S_HG_FOUND, S_HG_MUD, S_NERD],
    related=['/foundation/repair-cost/', '/foundation/crack-repair-cost/', '/foundation/pier-and-beam-repair-cost/', '/calculators/foundation-repair-cost-calculator/'],
)

PIER_BEAM = dict(
    path='/foundation/pier-and-beam-repair-cost/', section='foundation', nav='Pier and beam repair', price='$2,000–$15,000',
    card='Repair costs for pier and beam foundations: shimming, new piers, beams, joists and leveling.',
    title='Pier and Beam Foundation Repair Cost and Common Fixes',
    desc='Pier and beam foundation repair typically costs $2,000 to $15,000 or more. See prices for piers, beams, joists and shimming, and what drives leveling costs.',
    h1='Pier and Beam Foundation Repair Cost',
    deck='Pier and beam foundation repairs typically cost <b>$2,000 to $15,000+</b>. Because the house sits above a crawl space on posts and beams, many fixes are made from underneath without breaking concrete.',
    facts=[('$2,000–$15,000+', 'typical repair'), ('$1,500–$5,000', 'per beam replaced'), ('$200–$1,000', 'per joist sistered')],
    image=img('pier'), caption='A house raised on piers', crumbs=[F, ('Pier and beam repair cost', None)],
    sections=[
        ('cost', 'Pier and beam repair cost',
         f'<p>{src(S_HG_FOUND, "HomeGuide")} puts pier and beam foundation repair at <b>$2,000 to $15,000 or more</b>. Typical line items:</p>'
         + table(['Repair', 'Typical cost', 'Source'], [
             ['Steel pier', '$1,000 – $1,600 per pier', 'HomeGuide'], ['Support beam replacement', '$1,500 – $5,000 per beam', 'HomeAdvisor'],
             ['Sistering a floor joist', '$200 – $1,000 per joist', 'HomeGuide'], ['Replacing a floor joist', '$500 – $2,500 per joist', 'HomeGuide'],
             ['Supplemental support posts or beams', '$1,000 – $5,000', 'HomeGuide'], ['Adjustable steel jack post (temporary)', '$50 – $100 each', 'HomeGuide']])),
        ('how-it-works', 'How pier and beam foundations fail',
         ul(['<b>Shifting or sinking piers:</b> soil movement or undersized footings let individual piers drop, so floors dip in spots.',
             '<b>Rotting wood:</b> moisture in the crawl space rots sill plates, beams and joists, especially where wood touches masonry or soil.',
             '<b>Overspanned framing:</b> beams or joists that are too small for their span sag over time.',
             '<b>Shims that crushed:</b> wood shims between pier and beam compress or rot, and floors settle.'])),
        ('leveling', 'Re-leveling (shimming) a pier and beam house',
         '<p>Re-leveling jacks the beams back up and replaces crushed shims with steel or composite shims. It is usually the cheapest pier and beam fix when the piers themselves are sound. '
         'Re-leveling an older house can open drywall or plaster cracks and make doors fit differently, so plan for some cosmetic repair afterwards.</p>'),
        ('moisture', 'Fix the crawl space moisture too',
         '<p>Wood rot is the most common reason pier and beam repairs come back. After structural repair, consider a ' + a('/crawl-space/vapor-barrier-cost/', 'vapor barrier')
         + ', better drainage and, in humid climates, ' + a('/crawl-space/encapsulation-cost/', 'encapsulation') + '. HomeGuide notes tight crawl spaces raise labor costs by 20% to 50%.</p>'),
        ('engineer', 'Independent assessment', ENGINEER),
    ],
    faq=[
        ('How much does pier and beam foundation repair cost?', 'Typically $2,000 to $15,000 or more, according to HomeGuide, depending on how many piers, beams and joists need work.'),
        ('How often does a pier and beam house need leveling?', 'It depends on soil, drainage and moisture. Fixing drainage and crawl space moisture extends the time between levelings.'),
        ('Is pier and beam better than slab?', 'Each has trade-offs. Pier and beam allows easier access to plumbing and repairs from below; slabs avoid crawl space moisture issues.'),
        ('Can I level my own pier and beam house?', 'Jacking a house carries real risk of damage and injury. Get an engineer&rsquo;s plan and use experienced contractors.'),
    ],
    sources=[S_HG_FOUND, S_HA_REPAIR, S_HG_JOIST],
    related=['/foundation/floor-joist-repair-cost/', '/crawl-space/repair-cost/', '/foundation/repair-cost/', '/crawl-space/encapsulation-cost/'],
)

JOIST = dict(
    path='/foundation/floor-joist-repair-cost/', section='foundation', nav='Floor joist repair', price='$1,000–$10,000',
    card='Sistering vs. replacing joists, added support posts and beams, and why sagging floors happen.',
    title='Floor Joist Repair Cost: Sistering, Replacement and Supports',
    desc='Floor joist repair typically costs $1,000 to $10,000, averaging about $5,000. Sistering runs $200 to $1,000 per joist and replacement $500 to $2,500 per joist.',
    h1='Floor Joist Repair Cost',
    deck='Repairing floor joists typically costs <b>$1,000 to $10,000</b>, with a national average around <b>$5,000</b>. Sistering a damaged joist is far cheaper than replacing it.',
    facts=[('$5,000', 'national average'), ('$200–$1,000', 'sister one joist'), ('$500–$2,500', 'replace one joist')],
    image=img('joist'), caption='Wooden floor joists seen from below in an old basement', crumbs=[F, ('Floor joist repair cost', None)],
    sections=[
        ('cost', 'Floor joist repair cost',
         f'<p>Ranges from {src(S_HG_JOIST, "HomeGuide")}:</p>'
         + table(['Repair', 'Typical cost'], [
             ['Floor joist repair (overall)', '$1,000 – $10,000; average $5,000'], ['Sistering, per joist', '$200 – $1,000'], ['Full replacement, per joist', '$500 – $2,500'],
             ['Supplemental support posts or beams', '$1,000 – $5,000'], ['Adjustable steel jack post (temporary support)', '$50 – $100 each'], ['Structural engineer assessment', '$300 – $800']])),
        ('sister-vs-replace', 'Sistering vs. replacing',
         '<p><b>Sistering</b> fastens a new full-length board (or engineered lumber) alongside the damaged joist so the pair carries the load. It is faster, doesn&rsquo;t require removing the old joist and works for cracks, notches and moderate sag. '
         '<b>Replacement</b> removes the joist entirely and is needed when rot or insect damage is extensive or the joist is structurally compromised along its length.</p>'),
        ('access', 'Access drives the price',
         '<p>HomeGuide notes that tight crawl spaces raise labor costs by 20% to 50%, and that removing finished flooring or ceilings to reach joists can add $1,000 to $5,000 or more. '
         'Joists over an open crawl space or unfinished basement are the cheapest to fix.</p>'),
        ('causes', 'Why joists fail',
         ul(['Moisture and rot from a damp crawl space.', 'Termites or other wood-destroying insects.', 'Notches or holes cut by plumbers or electricians.',
             'Spans too long for the joist size, or heavy loads such as tubs, pianos or stone counters added later.', 'Settling beams or piers underneath.'])
         + '<p>If moisture is the cause, budget for a fix: see ' + a('/crawl-space/vapor-barrier-cost/', 'vapor barrier') + ' and '
         + a('/crawl-space/encapsulation-cost/', 'encapsulation') + ' costs.</p>'),
        ('signs', 'Signs of joist problems',
         ul(['Sagging or bouncy floors.', 'Cracks in drywall or tile above.', 'Gaps between floor and baseboard.', 'Visible rot, cracks or insect damage from below.'])),
    ],
    faq=[
        ('How much does it cost to fix floor joists?', 'Typically $1,000 to $10,000, with an average around $5,000, according to HomeGuide.'),
        ('How much does it cost to sister a floor joist?', 'About $200 to $1,000 per joist, according to HomeGuide.'),
        ('Can I sister floor joists myself?', 'Experienced DIYers can sister joists with good access, but structural changes may need a permit, and an engineer should specify the fix for significant damage.'),
        ('Does homeowners insurance cover floor joist repair?', 'Generally only if a covered sudden event, such as a burst pipe, caused the damage. Rot and insect damage are usually excluded.'),
    ],
    sources=[S_HG_JOIST, S_NERD],
    related=['/crawl-space/repair-cost/', '/foundation/pier-and-beam-repair-cost/', '/crawl-space/encapsulation-cost/', '/foundation/repair-cost/'],
)

INSURANCE = dict(
    path='/foundation/insurance-coverage/', section='foundation', nav='Does insurance cover it?', price='Guide',
    card='When homeowners insurance pays for foundation, crawl space and mold damage, and when it doesn&rsquo;t.',
    title='Does Homeowners Insurance Cover Foundation Repair?',
    desc='Homeowners insurance usually covers foundation damage only from sudden, covered perils like a burst pipe. Learn what is excluded and how to handle a claim.',
    h1='Does Homeowners Insurance Cover Foundation Repair?',
    deck='Usually not. Standard homeowners policies generally pay for foundation damage only when a <b>covered peril causes sudden, accidental damage</b>. Settling, gradual cracking and long-term moisture are typically excluded.',
    facts=[('Covered', 'sudden damage from a covered peril'), ('Excluded', 'settling, wear and gradual leaks'), ('Separate', 'flood and earthquake policies')],
    image=img('foundation'), caption='Poured concrete foundation walls of a house during construction', crumbs=[F, ('Insurance coverage', None)],
    sections=[
        ('rule', 'The general rule',
         f'<p>According to {src(S_NERD, "NerdWallet")}, home insurance generally pays for foundation repairs only when both of these apply: the cause is a covered peril, and the damage was sudden and accidental. '
         'Commonly covered perils include fire or lightning, windstorm or hail, explosion, vehicle or aircraft impact, vandalism, falling objects, and accidental discharge of water or steam from plumbing, air conditioning or appliances.</p>'
         + note('Policies differ. Read your own policy&rsquo;s perils and exclusions, or ask your agent, before assuming anything is or isn&rsquo;t covered.', 'blue')),
        ('covered', 'Examples that may be covered',
         ul(['A pipe suddenly bursts and the escaping water damages the foundation.', 'A vehicle hits the house and cracks the foundation wall.', 'A tree falls and damages the structure.'])),
        ('excluded', 'What is usually excluded',
         ul(['<b>Settling and normal wear:</b> gradual cracks and soil movement are treated as wear and tear.', '<b>Gradual leaks:</b> a long-running leak that went unrepaired is likely not covered.',
             '<b>Poor construction:</b> defects in how the foundation was built.', '<b>Maintenance issues:</b> damage that proper upkeep would have prevented, such as tree roots or pests.',
             '<b>Flood and earthquake:</b> standard policies usually exclude these; separate flood or earthquake insurance is needed.'])
         + '<p>Source: NerdWallet.</p>'),
        ('crawl-mold', 'Crawl space moisture and mold',
         '<p>Mold and rot from long-term humidity or seepage are typically treated as gradual or maintenance-related. '
         'This Old House advises contacting your insurer and notes coverage is more likely after a catastrophic event, with some policies requiring third-party inspections before paying a mold claim. '
         'See ' + a('/crawl-space/mold-removal-cost/', 'crawl space mold removal costs') + '.</p>'),
        ('claim', 'If you think you have a covered claim',
         ol(['Stop the source (shut off water) and take photos and video before cleanup.', 'Contact your insurer or agent promptly; most policies require prompt notice.',
             'Keep receipts for emergency repairs.', 'Consider an independent structural engineer&rsquo;s report on the cause of the damage.', 'Get written repair estimates.'])),
        ('budget', 'Budgeting when insurance won&rsquo;t pay',
         '<p>Since most foundation work is out of pocket, get the scope right before spending: an independent assessment, three itemized quotes and a clear warranty. '
         'Typical costs are in our ' + a('/foundation/repair-cost/', 'foundation repair cost guide') + ' and the '
         + a('/calculators/foundation-repair-cost-calculator/', 'foundation repair cost calculator') + '.</p>'),
    ],
    faq=[
        ('Does homeowners insurance cover foundation cracks?', 'NerdWallet says homeowners insurance doesn&rsquo;t usually cover foundation cracks, because most develop gradually from settling.'),
        ('Does insurance cover foundation damage from a plumbing leak?', 'A sudden, accidental leak such as a burst pipe may be covered; a slow leak left unrepaired generally is not.'),
        ('Is foundation damage from a flood covered?', 'Not under a standard homeowners policy. Flood damage requires separate flood insurance.'),
        ('Does home warranty cover foundation repair?', 'Home warranties usually cover systems and appliances, not structure. Check the contract; some builders offer separate structural warranties on new homes.'),
    ],
    sources=[S_NERD, ('This Old House: Mold remediation cost', 'https://www.thisoldhouse.com/foundations/mold-remediation-cost')],
    related=['/foundation/repair-cost/', '/crawl-space/mold-removal-cost/', '/foundation/leak-repair-cost/', '/foundation/crack-repair-cost/'],
)

GUIDES = [REPAIR, CRACK, LEAK, SLAB, PIER_BEAM, JOIST, INSURANCE]
