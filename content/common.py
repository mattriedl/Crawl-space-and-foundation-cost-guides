"""Shared helpers, sources and photo slots for the cost guides.

Every dollar figure on the site must come from one of the sources below and be cited on the page that uses it.
"""

# ------------------------------------------------------------------ sources (name, url)
S_HG_ENCAP = ('HomeGuide: How much does crawl space encapsulation cost?', 'https://homeguide.com/costs/crawl-space-encapsulation-cost')
S_HG_INSUL = ('HomeGuide: How much does crawl space insulation cost?', 'https://www.homeguide.com/costs/crawl-space-insulation-cost')
S_HA_REPAIR = ('HomeAdvisor: Crawl space repair cost', 'https://www.homeadvisor.com/cost/foundations/crawl-space-repair-and-clean')
S_HG_FOUND = ('HomeGuide: Foundation repair cost', 'https://www.homeguide.com/costs/foundation-repair-cost')
S_HG_MUD = ('HomeGuide: Mudjacking and foam jacking cost', 'https://homeguide.com/costs/mudjacking-cost')
S_HG_JOIST = ('HomeGuide: Floor joist repair cost', 'https://homeguide.com/costs/floor-joist-repair-cost')
S_HG_DIG = ('HomeGuide: Cost to dig out a basement', 'https://homeguide.com/costs/cost-to-dig-out-a-basement')
S_FIXR_WP = ('Fixr: Basement waterproofing cost (updated February 2026)', 'https://fixr.com/costs/basement-waterproofing')
S_FIXR_SUMP = ('Fixr: Sump pump installation cost', 'https://www.fixr.com/costs/sump-pump-installation')
S_FIXR_FD = ('Fixr: French drain installation cost', 'https://www.fixr.com/costs/french-drain-installation')
S_TOH_MOLD = ('This Old House: Mold remediation cost (updated March 2026)', 'https://www.thisoldhouse.com/foundations/mold-remediation-cost')
S_EPA_MOLD = ('U.S. EPA: A Brief Guide to Mold, Moisture, and Your Home', 'https://www.epa.gov/mold/brief-guide-mold-moisture-and-your-home')
S_ESTAR = ('ENERGY STAR: Basement and crawlspace sealing and insulation', 'https://www.energystar.gov/saveathome/seal_insulate/basement_crawlspace')
S_BASC = ('U.S. DOE Building America Solution Center: Unvented, insulated crawlspaces', 'https://basc.pnnl.gov/resource-guides/unvented-insulated-crawlspaces')
S_NERD = ('NerdWallet: Does home insurance cover foundation repair?', 'https://www.nerdwallet.com/article/insurance/does-home-insurance-cover-foundation-repair')


# ------------------------------------------------------------------ photo slots
# Keys are Wikimedia Commons file names in data/commons_images.json. None = no suitable photo yet (page renders without one).
IMG = {
    'hero': 'DOE weatherization services (677).jpg',
    'crawl': 'Crawlspace under house.jpg',
    'barrier': 'DOE weatherization services (677).jpg',
    'insulation': 'DOE weatherization services (677).jpg',
    'foundation': 'NIST 0237 (5832370265).jpg',
    'crack': 'Filled foundation cracks by subsidence in Baba, Kohoku.jpg',
    'slab': 'Filled foundation cracks by subsidence in Baba, Kohoku.jpg',
    'pier': None,
    'joist': 'Floor Joists with Railroad Boxcar Numbers (9000979286).jpg',
    'basement': 'NIST 0237 (5832370265).jpg',
    'sump': '2023-07-30 20 08 18 A newly-installed sump pump in the basement of a house along Aquetong Lane in the Mountainview section of Ewing Township, Mercer County, New Jersey.jpg',
    'drain': None,
    'mold': 'Mold on wall1.jpg',
    'dehumidifier': None,
    'excavation': None,
}


def img(name):
    return IMG.get(name)


# ------------------------------------------------------------------ html helpers
def ul(items):
    return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


def ol(items):
    return '<ol>' + ''.join(f'<li>{i}</li>' for i in items) + '</ol>'


def table(head, rows):
    h = ''.join(f'<th scope="col">{c}</th>' for c in head)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="tablewrap"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


def note(h, cls=''):
    return f'<div class="note {cls}"><p>{h}</p></div>'


def a(url, text):
    if url.startswith('/'):
        return f'<a href="{url}">{text}</a>'
    return f'<a href="{url}" target="_blank" rel="noopener">{text}</a>'


def src(s, text=None):
    """Inline citation link to a source tuple."""
    return a(s[1], text or s[0].split(':')[0])
