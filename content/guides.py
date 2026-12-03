"""All cost guides and calculators, grouped into site sections."""
from . import guides_crawl, guides_foundation, guides_moisture
from .common import S_HG_ENCAP, S_HG_FOUND, S_HG_MUD, S_HG_JOIST, a, img, note, ol, src, table, ul

SECTIONS = [
    {'key': 'crawl', 'name': 'Crawl Space', 'path': '/crawl-space/',
     'blurb': 'Encapsulation, vapor barriers, insulation, repairs, mold and dehumidifiers under the house.'},
    {'key': 'foundation', 'name': 'Foundation', 'path': '/foundation/',
     'blurb': 'Cracks, leaks, settling slabs, pier and beam homes, piers and floor joists.'},
    {'key': 'moisture', 'name': 'Water &amp; Mold', 'path': '/moisture/',
     'blurb': 'Basement waterproofing, sump pumps, French drains and mold remediation.'},
]

GUIDES = guides_crawl.GUIDES + guides_foundation.GUIDES + guides_moisture.GUIDES

CALC_JS = """<script>
(function(){
  function fmt(n){return '$'+(Math.round(n/10)*10).toLocaleString('en-US');}
  function bind(id, fn){var f=document.getElementById(id); if(!f) return; f.addEventListener('input', fn); f.addEventListener('change', fn); fn();}
  window.__calc = {fmt: fmt, bind: bind};
})();
</script>"""

ENCAP_CALC_HTML = """<form class="calc" id="encap" onsubmit="return false">
<label for="sqft">Crawl space floor area (sq ft)</label><input id="sqft" type="number" min="100" max="10000" step="50" value="1000" inputmode="numeric">
<div class="row"><div><label for="ins">Wall insulation</label><select id="ins"><option value="1">Yes</option><option value="0">No</option></select></div>
<div><label for="dh">Dehumidifier</label><select id="dh"><option value="1">Yes</option><option value="0">No</option></select></div></div>
<div class="row"><div><label for="clean">Cleanup or repairs first</label><select id="clean"><option value="0">No, it&rsquo;s clean and dry</option><option value="1">Yes</option></select></div>
<div><label for="drain">Standing water / drainage</label><select id="drain"><option value="0">No</option><option value="1">Yes, needs a drain and pump</option></select></div></div>
<div class="out" aria-live="polite"><span>Estimated range</span><b id="encap-out">&ndash;</b><ul id="encap-lines"></ul></div>
<p class="fine">Built from HomeGuide&rsquo;s published component ranges: inspection $100&ndash;$250, vapor barrier $2&ndash;$4 per sq ft installed, sealing vents and holes $150&ndash;$450,
insulation $500&ndash;$3,700, dehumidifier $1,000&ndash;$3,500, cleanup or repairs $500&ndash;$8,000, interior drainage with pump $800&ndash;$3,000. A rough estimate, not a quote.</p></form>
<script>
(function(){
  var C = window.__calc;
  function run(){
    var s = Math.max(0, +document.getElementById('sqft').value || 0);
    var lines = [['Inspection', 100, 250], ['Vapor barrier (' + s.toLocaleString('en-US') + ' sq ft at $2&ndash;$4)', 2*s, 4*s], ['Sealing vents and holes', 150, 450]];
    if (document.getElementById('ins').value === '1') lines.push(['Wall insulation', 500, 3700]);
    if (document.getElementById('dh').value === '1') lines.push(['Dehumidifier, installed', 1000, 3500]);
    if (document.getElementById('clean').value === '1') lines.push(['Cleanup or repairs', 500, 8000]);
    if (document.getElementById('drain').value === '1') lines.push(['Interior drainage with pump', 800, 3000]);
    var lo = 0, hi = 0, html = '';
    lines.forEach(function(l){ lo += l[1]; hi += l[2]; html += '<li>' + l[0] + ': ' + C.fmt(l[1]) + ' &ndash; ' + C.fmt(l[2]) + '</li>'; });
    html += '<li>Check: HomeGuide&rsquo;s all-in $3&ndash;$10 per sq ft gives ' + C.fmt(3*s) + ' &ndash; ' + C.fmt(10*s) + '</li>';
    document.getElementById('encap-out').innerHTML = C.fmt(lo) + ' &ndash; ' + C.fmt(hi);
    document.getElementById('encap-lines').innerHTML = html;
  }
  C.bind('encap', run);
})();
</script>"""

FOUND_CALC_HTML = """<form class="calc" id="found" onsubmit="return false">
<div class="row"><div><label for="cracks">Cracks to seal or inject</label><input id="cracks" type="number" min="0" max="50" value="2" inputmode="numeric"></div>
<div><label for="piers">Piers needed (0 if none)</label><input id="piers" type="number" min="0" max="60" value="0" inputmode="numeric"></div></div>
<div class="row"><div><label for="walls">Bowed walls to stabilize</label><select id="walls"><option value="0">No</option><option value="1">Yes</option></select></div>
<div><label for="leak">Foundation leak repair</label><select id="leak"><option value="0">No</option><option value="1">Yes</option></select></div></div>
<div class="row"><div><label for="slab">Slab area to lift (sq ft, 0 if none)</label><input id="slab" type="number" min="0" max="5000" step="50" value="0" inputmode="numeric"></div>
<div><label for="method">Lifting method</label><select id="method"><option value="mud">Mudjacking ($3&ndash;$6/sq ft)</option><option value="foam">Foam jacking ($5&ndash;$25/sq ft)</option></select></div></div>
<label for="eng">Independent structural engineer report</label><select id="eng"><option value="1">Yes</option><option value="0">No</option></select>
<div class="out" aria-live="polite"><span>Estimated range</span><b id="found-out">&ndash;</b><ul id="found-lines"></ul></div>
<p class="fine">Built from HomeGuide&rsquo;s published ranges: crack repair $250&ndash;$800 per crack, steel piers $1,000&ndash;$1,600 each, bowed wall repair $5,000&ndash;$15,000,
foundation leaks $2,000&ndash;$12,000, mudjacking $3&ndash;$6 and foam jacking $5&ndash;$25 per sq ft, structural engineer $300&ndash;$800. A rough estimate, not a quote; the engineer&rsquo;s report decides the real scope.</p></form>
<script>
(function(){
  var C = window.__calc;
  function v(id){ return Math.max(0, +document.getElementById(id).value || 0); }
  function run(){
    var lines = [];
    if (v('cracks')) lines.push([v('cracks') + ' crack repair' + (v('cracks') > 1 ? 's' : ''), 250*v('cracks'), 800*v('cracks')]);
    if (v('piers')) lines.push([v('piers') + ' steel pier' + (v('piers') > 1 ? 's' : ''), 1000*v('piers'), 1600*v('piers')]);
    if (document.getElementById('walls').value === '1') lines.push(['Bowed wall stabilization', 5000, 15000]);
    if (document.getElementById('leak').value === '1') lines.push(['Foundation leak repair', 2000, 12000]);
    if (v('slab')) { var foam = document.getElementById('method').value === 'foam';
      lines.push([v('slab').toLocaleString('en-US') + ' sq ft ' + (foam ? 'foam jacking' : 'mudjacking'), (foam ? 5 : 3)*v('slab'), (foam ? 25 : 6)*v('slab')]); }
    if (document.getElementById('eng').value === '1') lines.push(['Structural engineer report', 300, 800]);
    var lo = 0, hi = 0, html = '';
    lines.forEach(function(l){ lo += l[1]; hi += l[2]; html += '<li>' + l[0] + ': ' + C.fmt(l[1]) + ' &ndash; ' + C.fmt(l[2]) + '</li>'; });
    document.getElementById('found-out').innerHTML = lines.length ? C.fmt(lo) + ' &ndash; ' + C.fmt(hi) : 'Choose at least one repair';
    document.getElementById('found-lines').innerHTML = html;
  }
  C.bind('found', run);
})();
</script>"""

K = ('Calculators', '/calculators/')

ENCAP_CALC = dict(
    path='/calculators/encapsulation-cost-calculator/', section='calc', nav='Encapsulation cost calculator', price='Calculator',
    card='Estimate a crawl space encapsulation from its size and the extras it needs, using published cost ranges.',
    title='Crawl Space Encapsulation Cost Calculator',
    desc='Estimate crawl space encapsulation cost from your square footage and the extras you need, like insulation, a dehumidifier or drainage, using published ranges.',
    h1='Crawl Space Encapsulation Cost Calculator',
    deck='Enter your crawl space size and what it needs. The estimate adds up published component ranges so you can sanity-check a contractor&rsquo;s quote line by line.',
    image=None, crumbs=[K, ('Encapsulation calculator', None)], extra=CALC_JS,
    sections=[
        ('calculator', 'Estimate your encapsulation cost', ENCAP_CALC_HTML),
        ('how-it-works', 'How the estimate works',
         f'<p>Each line uses a published range from {src(S_HG_ENCAP, "HomeGuide")}. The vapor barrier scales with floor area at $2 to $4 per square foot installed; the other items are typical job totals. '
         'The final line shows HomeGuide&rsquo;s all-in $3 to $10 per square foot as a cross-check. If the component total and the all-in range disagree a lot, your job is unusual and real quotes matter more.</p>'),
        ('measure', 'Measuring your crawl space',
         ol(['Use the house&rsquo;s ground-floor footprint from your plans, appraisal or listing as a starting point.', 'Subtract any area over a slab or basement.',
             'Add a little for liner running up walls and around piers; contractors often price from floor area and absorb the overlap.'])),
        ('what-changes', 'What the calculator can&rsquo;t see',
         ul(['Access: low crawl spaces often carry an extra fee.', 'Liner thickness and brand.', 'Local labor rates, which vary widely.', 'Hidden damage found during cleanup.',
             'Structural problems, which are separate jobs (see ' + a('/foundation/repair-cost/', 'foundation repair costs') + ').'])),
    ],
    faq=[
        ('How accurate is this encapsulation calculator?', 'It is a ballpark built from national ranges. Use it to check whether a quote is in a reasonable range, not to set a price.'),
        ('What does a typical encapsulation cost?', 'HomeGuide reports $3,000 to $15,000 for most homes, or $3 to $10 per square foot.'),
        ('Why is my quote higher than the calculator?', 'Common reasons: thicker liner, spray foam, mold or structural work bundled in, difficult access or higher local labor rates. Ask for an itemized quote.'),
        ('Do I need every item in the calculator?', 'No. A dry crawl space with good insulation may need only the liner, sealing and a drying method.'),
    ],
    sources=[S_HG_ENCAP],
    related=['/crawl-space/encapsulation-cost/', '/crawl-space/vapor-barrier-cost/', '/crawl-space/dehumidifier-cost/', '/calculators/foundation-repair-cost-calculator/'],
)

FOUND_CALC = dict(
    path='/calculators/foundation-repair-cost-calculator/', section='calc', nav='Foundation repair cost calculator', price='Calculator',
    card='Add up cracks, piers, wall stabilization, leaks and slab lifting to estimate a foundation repair budget.',
    title='Foundation Repair Cost Calculator: Cracks, Piers, Slabs',
    desc='Estimate foundation repair costs by adding cracks, piers, bowed wall stabilization, leak repair and slab lifting, using published national cost ranges.',
    h1='Foundation Repair Cost Calculator',
    deck='Add the repairs a contractor or engineer has recommended to see a published-range estimate for each line and the total.',
    image=None, crumbs=[K, ('Foundation repair calculator', None)], extra=CALC_JS,
    sections=[
        ('calculator', 'Estimate your foundation repair cost', FOUND_CALC_HTML),
        ('how-it-works', 'How the estimate works',
         f'<p>Every line uses a published national range: crack repair, piers, bowed walls and leaks from {src(S_HG_FOUND, "HomeGuide&rsquo;s foundation repair guide")}, slab lifting from '
         f'{src(S_HG_MUD, "HomeGuide&rsquo;s mudjacking guide")} and engineer fees from {src(S_HG_JOIST, "HomeGuide&rsquo;s floor joist guide")}. The calculator adds the low ends and the high ends.</p>'),
        ('scope', 'Get the scope before the price',
         '<p>The number of piers, and whether you need them at all, should come from an engineer&rsquo;s or contractor&rsquo;s inspection. '
         'Enter what was recommended, then compare the total with your quotes. A quote far above the high end deserves questions; far below may mean fewer piers, shallower installation or a weaker warranty.</p>'),
        ('not-included', 'What the calculator leaves out',
         ul(['Permits and inspections.', 'Landscaping, concrete and interior cosmetic repair after lifting.', 'Plumbing leak tests and repairs under slabs.',
             'Drainage fixes such as ' + a('/moisture/french-drain-cost/', 'French drains') + ' and ' + a('/moisture/sump-pump-cost/', 'sump pumps') + '.'])),
    ],
    faq=[
        ('How much does foundation repair cost?', 'HomeGuide reports $250 to $800 for minor cracks and $4,500 to $20,000 for settling, sinking or bowed walls.'),
        ('How many piers does a house need?', 'It depends on how much of the foundation has settled and the spacing the engineer specifies. Only an inspection can tell you.'),
        ('Is the calculator a quote?', 'No. It totals published national ranges so you can sanity-check real quotes.'),
        ('Should I get an engineer before repair?', 'For anything beyond minor cracks, yes. HomeGuide lists an engineer&rsquo;s assessment at $300 to $800.'),
    ],
    sources=[S_HG_FOUND, S_HG_MUD, S_HG_JOIST],
    related=['/foundation/repair-cost/', '/foundation/crack-repair-cost/', '/foundation/slab-repair-cost/', '/calculators/encapsulation-cost-calculator/'],
)

CALCULATORS = [ENCAP_CALC, FOUND_CALC]
