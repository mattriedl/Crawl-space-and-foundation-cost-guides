"""Home page, section index pages and trust pages."""
from datetime import date

from .common import a, img, table, ul

BLOG = []   # filled in by build.py

SITE = 'Crawl Space Cost Guide'
EMAIL = 'contact@crawlspacecostguide.com'


def card(g, go='See costs'):
    price = f'<span class="price">{g["price"]}</span>' if g.get('price') and g['price'] not in ('Guide', 'Calculator') else ''
    return (f'<a class="card" href="{g["path"]}"><h3>{g["nav"]}</h3><p>{g["card"]}</p>{price}'
            f'<span class="go">{"Read guide" if g.get("price") == "Guide" else "Open calculator" if g.get("price") == "Calculator" else go} &rarr;</span></a>')


def section_page(sec, guides, intro, extra=''):
    items = [g for g in guides.GUIDES if g['section'] == sec['key']]
    rows = [[a(g['path'], g['nav']), g['price']] for g in items if g['price'] not in ('Guide', 'Calculator')]
    return {
        'path': sec['path'], 'crumbs': [(sec['name'], None)],
        'title': intro['title'], 'desc': intro['desc'], 'h1': intro['h1'], 'deck': intro['deck'],
        'html': ('<h2>Typical costs at a glance</h2>' + table(['Job', 'Typical range'], rows)
                 + '<p style="font-size:.9rem;color:#5a666b">National ranges from the published cost surveys cited on each guide. Your price depends on your home, region and contractor.</p>'
                 + f'<h2>All {sec["name"].lower()} cost guides</h2><div class="cards">' + ''.join(card(g) for g in items) + '</div>' + extra),
    }


def simple_pages(guides, figure):
    out = []
    g = {x['path']: x for x in guides.GUIDES}

    # ------------------------------------------------------------ home
    snap_rows = ''.join(f'<tr><td><a href="{p}">{g[p]["nav"]}</a></td><td>{g[p]["price"]}</td></tr>' for p in (
        '/crawl-space/encapsulation-cost/', '/crawl-space/vapor-barrier-cost/', '/foundation/repair-cost/', '/moisture/basement-waterproofing-cost/',
        '/moisture/sump-pump-cost/', '/moisture/mold-remediation-cost/'))
    sec_bands = ''
    for i, sec in enumerate(guides.SECTIONS):
        items = [x for x in guides.GUIDES if x['section'] == sec['key']]
        sec_bands += (f'<section class="band{" alt" if i % 2 == 0 else ""}"><div class="wrap"><h2>{sec["name"]} costs</h2><p class="sub">{sec["blurb"]}</p>'
                      f'<div class="cards">' + ''.join(card(x) for x in items) + f'</div><p style="margin-top:14px"><a href="{sec["path"]}"><b>All {sec["name"].lower()} costs &rarr;</b></a></p></div></section>')
    blog = ''
    if BLOG:
        blog = ('<section class="band"><div class="wrap"><h2>From the blog</h2><p class="sub">Sourced, practical articles on crawl space and foundation problems.</p><div class="cards">'
                + ''.join(f'<a class="card" href="{b["path"]}"><h3>{b["display_title"]}</h3><p>{b["excerpt"]}</p><span class="go">Read &rarr;</span></a>' for b in BLOG[:3])
                + '</div><p style="margin-top:14px"><a href="/blog/"><b>All articles &rarr;</b></a></p></div></section>')
    home_html = (
        '<main id="main"><section class="hero"><div class="wrap grid"><div>'
        '<span class="eyebrow">Independent cost guides &middot; sourced figures</span>'
        '<h1>What crawl space and foundation work really costs</h1>'
        '<p class="lead">Encapsulation, foundation repair, waterproofing, sump pumps and mold removal: national price ranges from published cost surveys, what drives the price up or down, and how to compare contractor quotes.</p>'
        '<div class="btns"><a class="btn" href="/crawl-space/encapsulation-cost/">Encapsulation costs</a><a class="btn ghost" href="/calculators/">Cost calculators</a></div></div>'
        f'<div class="snap"><h2>Typical price ranges</h2><table>{snap_rows}</table><small>National ranges; sources cited on each guide.</small></div>'
        '</div></section>'
        + sec_bands
        + '<section class="band"><div class="wrap split"><div><h2>Estimate before you call</h2>'
          '<p class="sub">Two calculators add up published cost ranges line by line, so you can check whether a quote is in a sensible range before you sign.</p>'
          '<div class="cards">' + ''.join(card(c) for c in guides.CALCULATORS) + '</div></div>'
          '<div><h2>How we research costs</h2><ul class="checks">'
          '<li>Every price comes from a published cost survey or official source, cited on the page.</li>'
          '<li>We show ranges, not single numbers, because location and access change real prices.</li>'
          '<li>We don&rsquo;t sell repairs, take referral fees or pass your details to contractors.</li>'
          '<li>We point to EPA, DOE and building-code guidance where it applies.</li>'
          '</ul><p style="margin-top:14px"><a href="/editorial-policy/">Read our editorial policy &rarr;</a></p></div></div></section>'
        + blog + '</main>')
    out.append({'path': '/', 'raw': True, 'title': 'Crawl Space Cost Guide: Encapsulation, Foundation and Water Costs',
                'desc': 'Independent, sourced cost guides for crawl space encapsulation, foundation repair, basement waterproofing, sump pumps and mold removal, plus cost calculators.',
                'html': home_html,
                'extra': ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebSite","name":"Crawl Space Cost Guide",'
                          '"url":"https://crawlspacecostguide.com/"}</script>')})

    # ------------------------------------------------------------ section indexes
    secs = {s['key']: s for s in guides.SECTIONS}
    out.append(section_page(secs['crawl'], guides, dict(
        title='Crawl Space Costs: Encapsulation, Repair, Insulation, Mold',
        desc='What crawl space work costs: encapsulation, vapor barriers, insulation, repairs, mold removal, dehumidifiers and basement conversions, with sourced price data.',
        h1='Crawl Space Cost Guides',
        deck='Prices for sealing, insulating, cleaning and repairing the space under your house, and for fixing the moisture that causes most crawl space problems.'),
        extra='<h2>Start here</h2>' + ul([
            'Musty smell, damp insulation or high humidity? Start with ' + a('/crawl-space/vented-vs-sealed/', 'vented vs. sealed crawl spaces') + ' and ' + a('/crawl-space/encapsulation-cost/', 'encapsulation costs') + '.',
            'Sagging floors? See ' + a('/foundation/floor-joist-repair-cost/', 'floor joist repair') + ' and ' + a('/crawl-space/repair-cost/', 'crawl space repair') + '.',
            'Water on the soil? Fix drainage first: ' + a('/moisture/french-drain-cost/', 'French drains') + ' and ' + a('/moisture/sump-pump-cost/', 'sump pumps') + '.'])))
    out.append(section_page(secs['foundation'], guides, dict(
        title='Foundation Repair Costs: Cracks, Leaks, Slabs, Piers, Joists',
        desc='What foundation repair costs: crack injection, leak repair, slab lifting, piers, pier and beam leveling and floor joists, and when insurance pays, with sources.',
        h1='Foundation Repair Cost Guides',
        deck='Prices for diagnosing and fixing foundation cracks, leaks, settling and sagging floors, and what to check before you pay for major work.'),
        extra='<h2>Before major foundation work</h2>' + ul([
            'Get an independent structural engineer&rsquo;s assessment ($300 to $800 per HomeGuide) so every contractor bids the same scope.',
            'Check whether ' + a('/foundation/insurance-coverage/', 'insurance') + ' could apply: usually only for sudden damage from covered perils.',
            'Use the ' + a('/calculators/foundation-repair-cost-calculator/', 'foundation repair calculator') + ' to sanity-check quotes.'])))
    out.append(section_page(secs['moisture'], guides, dict(
        title='Basement Water and Mold Costs: Waterproofing, Drains, Pumps',
        desc='What basement water and mold fixes cost: waterproofing, French drains, sump pump replacement and mold remediation, with sourced national price ranges and tips.',
        h1='Water and Mold Cost Guides',
        deck='Prices for keeping water out of basements and crawl spaces, and for cleaning up the mold it leaves behind.'),
        extra='<h2>Cheapest fixes first</h2><p>The EPA advises making sure the ground slopes away from the foundation and fixing water problems promptly. '
              'Clean gutters, extend downspouts and regrade before paying for interior drainage. See ' + a('/moisture/basement-waterproofing-cost/', 'basement waterproofing costs') + '.</p>'))
    out.append({'path': '/calculators/', 'crumbs': [('Calculators', None)],
                'title': 'Crawl Space and Foundation Cost Calculators',
                'desc': 'Free calculators that estimate crawl space encapsulation and foundation repair costs from published national price ranges, line by line, to check quotes.',
                'h1': 'Cost Calculators',
                'deck': 'Each calculator adds up published national cost ranges for the items you choose. Use them to sanity-check quotes, not to replace them.',
                'html': '<div class="cards">' + ''.join(card(c) for c in guides.CALCULATORS) + '</div>'})

    # ------------------------------------------------------------ trust pages
    out.append({'path': '/about/', 'crumbs': [('About', None)], 'title': 'About Crawl Space Cost Guide',
                'desc': 'Crawl Space Cost Guide publishes independent, sourced cost guides for crawl space, foundation and basement water work. Learn who we are and how we are funded.',
                'h1': 'About Crawl Space Cost Guide',
                'deck': 'Independent cost information for homeowners facing crawl space, foundation and basement water problems.',
                'html': ('<p>Repairs under a house are expensive, stressful and easy to oversell. Homeowners often get a single quote from a company that also did the inspection, '
                         'with little way to tell whether the price or the scope is reasonable. We publish plain-English cost guides so you can walk into those conversations informed.</p>'
                         '<h2>What we do</h2>' + ul(['Collect national price ranges from published cost surveys and cite every figure.',
                                                     'Explain what drives each price and which work is optional.',
                                                     'Point to official guidance from the EPA, the U.S. Department of Energy and building codes where it applies.',
                                                     'Offer calculators that add up those ranges line by line.'])
                         + '<h2>What we don&rsquo;t do</h2>' + ul(['We are not a contractor and don&rsquo;t sell repairs.', 'We don&rsquo;t sell leads or pass your details to contractors.',
                                                                    'We don&rsquo;t take payment to recommend companies.'])
                         + '<h2>How the site is funded</h2><p>The site may show advertising. Advertisers have no say over our content, and ads are labeled and kept separate from the guides.</p>'
                         + f'<h2>Contact</h2><p>Questions or corrections: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>')})
    out.append({'path': '/editorial-policy/', 'crumbs': [('Editorial policy', None)], 'title': 'Editorial Policy: How We Research Costs',
                'desc': 'How Crawl Space Cost Guide researches and updates its cost figures: published cost surveys, official guidance, clear citations and corrections on request.',
                'h1': 'Editorial Policy',
                'deck': 'How we research, cite and update the cost figures on this site.',
                'html': ('<h2>Where our numbers come from</h2><p>Cost figures come from published national cost surveys and guides (such as HomeGuide, HomeAdvisor, Fixr and This Old House) '
                         'and, for technical guidance, from official sources such as the U.S. Environmental Protection Agency, the U.S. Department of Energy and ENERGY STAR. '
                         'Every page lists its sources, and figures in the text say which source they come from.</p>'
                         '<h2>Ranges, not quotes</h2><p>We report ranges because real prices depend on region, access, soil, the extent of damage and the contractor. '
                         'Where sources disagree, we show both. Arithmetic we do ourselves, such as multiplying a per-square-foot range by an area, is labeled as such.</p>'
                         '<h2>No invented data</h2><p>We don&rsquo;t publish statistics we can&rsquo;t source. If a figure isn&rsquo;t available from a credible source, we say so rather than estimate it.</p>'
                         '<h2>Updates and corrections</h2><p>Pages show the date they were last updated. We review cost figures periodically and when sources publish new data. '
                         f'If you find an error, email <a href="mailto:{EMAIL}">{EMAIL}</a> and we will review it.</p>'
                         '<h2>Independence</h2><p>We don&rsquo;t accept payment for coverage, sell leads or take referral fees. Advertising, if shown, does not influence content.</p>')})
    out.append({'path': '/disclaimer/', 'crumbs': [('Disclaimer', None)], 'title': 'Disclaimer | Crawl Space Cost Guide',
                'desc': 'Cost figures on Crawl Space Cost Guide are general estimates from published sources, not quotes or professional advice. Read our full disclaimer here.',
                'h1': 'Disclaimer',
                'deck': 'Please read this before relying on any figure on the site.',
                'html': ('<p>Information on this site is general and educational. Cost figures are national ranges from published sources and are not quotes, bids or guarantees. '
                         'Actual prices vary with location, labor rates, access, soil, the condition of your home and the contractor.</p>'
                         '<p>Nothing on this site is engineering, legal, insurance or professional advice. Foundation and structural problems should be assessed in person by a qualified structural engineer or licensed contractor. '
                         'Mold and moisture guidance summarizes EPA publications; follow current official guidance and local codes. Insurance information is general; read your own policy and ask your insurer or agent.</p>'
                         '<p>We make reasonable efforts to keep information accurate and current but make no warranties about completeness or accuracy, and we are not liable for decisions made using it.</p>')})
    out.append({'path': '/privacy/', 'crumbs': [('Privacy policy', None)], 'title': 'Privacy Policy | Crawl Space Cost Guide',
                'desc': 'How Crawl Space Cost Guide handles visitor data, including analytics, advertising cookies, calculators that run in your browser and how to contact us about it.',
                'h1': 'Privacy Policy',
                'deck': 'What we collect, why, and your choices.',
                'html': ('<h2>Information we collect</h2><p>We don&rsquo;t require accounts and don&rsquo;t ask for personal information. Our calculators run entirely in your browser; the numbers you enter are not sent to us.</p>'
                         '<h2>Analytics</h2><p>We may use Google Analytics to understand which pages are useful. It collects information such as pages visited, device type and approximate location, using cookies. '
                         'You can opt out with Google&rsquo;s browser add-on or your browser&rsquo;s cookie settings.</p>'
                         '<h2>Advertising</h2><p>We may show ads served by Google AdSense. Google and its partners use cookies to serve ads based on your visits to this and other sites. '
                         'You can manage personalized advertising at Google&rsquo;s Ads Settings, or visit aboutads.info to opt out of some third-party vendors.</p>'
                         '<h2>Email</h2><p>If you email us, we use your message only to reply and don&rsquo;t share it.</p>'
                         f'<h2>Contact</h2><p>Privacy questions: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>')})
    out.append({'path': '/contact/', 'crumbs': [('Contact', None)], 'title': 'Contact Crawl Space Cost Guide',
                'desc': 'Contact Crawl Space Cost Guide with corrections, questions about our cost figures or feedback. We are an information site and do not provide repair quotes.',
                'h1': 'Contact Us',
                'deck': 'Corrections, questions about our sources and feedback are welcome.',
                'html': (f'<p>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p>'
                         '<p>We are an independent information site, not a contractor, so we can&rsquo;t provide quotes, inspections or contractor referrals. '
                         'For a problem with your home, contact local licensed contractors or a structural engineer.</p>'
                         '<p>If you spot an error in a cost figure, include the page address and the source you are comparing with, and we&rsquo;ll review it.</p>')})
    return out
