"""Batch 6 on method v2: condos selling now (every launched file in NL.L, including nearly sold-out ones). Configs are generated from each file's
existing, sourced data (price, unit list, scores, pros and cons, sources) plus URA nearby data. Imported by projects_v2.py."""
import json, os, re, statistics, subprocess
from batch5_prime import district, NEAR, MP, ONEMAP, ARC, ARC_RCR

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC_HTML = open(os.path.join(ROOT, 'data', 'condo-analysis.html')).read()
NL = json.loads(re.search(r'^const NL = (.*?);$', SRC_HTML, re.M).group(1))
_js = r'''const fs=require("fs");const app=fs.readFileSync(process.argv[1],"utf8");const i=app.indexOf("const projects = [");const st=app.indexOf("[",i);let d=0,j=st;for(;j<app.length;j++){const c=app[j];if(c=="[")d++;else if(c=="]"){d--;if(d==0){j++;break}}}const P=eval(app.slice(st,j));console.log(JSON.stringify(P.map(p=>({name:p.name,mall:!!p.mall,psf:p.avgPSF,launchSort:p.launchSort}))))'''
APP = json.loads(subprocess.run(['node', '-e', _js, os.path.join(ROOT, 'assets', 'app.js')], capture_output=True, text=True, check=True).stdout)
NAME = {re.sub(r'^-|-$', '', re.sub(r'[^a-z0-9]+', '-', p['name'].lower())): p for p in APP}
norm = lambda t: re.sub(r'[^a-z0-9]', '', t.lower())
PSF = {norm(p['name']): p['psf'] for p in APP if p.get('psf')}

TOWNS = {'thomson-reserve': ['Bishan', 'Ang Mo Kio'], 'lucerne-grand': ['Jurong East', 'Jurong West'], 'dunearn-house': ['Queenstown', 'Clementi'],
         'amberwood-at-holland': ['Queenstown', 'Clementi'], 'vela-bay': ['Bedok', 'Tampines'], 'lentor-gardens-residences': ['Ang Mo Kio', 'Yishun'],
         'hudson-place-residences': ['Queenstown', 'Clementi'], 'narra-residences': ['Bukit Panjang', 'Bukit Batok'], 'promenade-peak': ['Bukit Merah', 'Queenstown'],
         'zyon-grand': ['Bukit Merah', 'Queenstown'], 'the-robertson-opus': ['Bukit Merah', 'Queenstown'], 'union-square-residences': ['Bukit Merah', 'Queenstown'],
         'coastal-cabana': ['Pasir Ris', 'Tampines'], 'one-marina-gardens': ['Bukit Merah', 'Kallang/Whampoa'], 'elta': ['Clementi', 'Queenstown'],
         'the-sen': ['Bukit Batok', 'Bukit Panjang'], 'sora': ['Jurong East', 'Jurong West'], 'w-residences-marina-view': ['Bukit Merah', 'Kallang/Whampoa'],
         'newport-residences': ['Bukit Merah', 'Queenstown'], 'aurea': ['Kallang/Whampoa', 'Geylang'], 'the-collective-at-one-sophia': ['Kallang/Whampoa', 'Toa Payoh'],
         'meyer-blue': ['Marine Parade', 'Bedok'], 'kassia': ['Pasir Ris', 'Tampines'], '8-bt': ['Bukit Batok', 'Bukit Panjang'],
         # 26 Nov 2026: nearly sold-out launches and Sophia Meadow now get the full analysis too
         'parktown-residence': ['Tampines', 'Pasir Ris'], 'springleaf-residence': ['Yishun', 'Ang Mo Kio'], 'the-orie': ['Toa Payoh', 'Bishan'],
         'pinery-residences': ['Tampines', 'Bedok'], 'river-modern': ['Bukit Merah', 'Queenstown'], 'norwood-grand': ['Woodlands', 'Sembawang'],
         'sophia-meadow': ['Kallang/Whampoa', 'Toa Payoh']}
HDB6 = {'Jurong East': {'4-room': (549444, 140), '5-room': (712500, 118)}, 'Jurong West': {'4-room': (534500, 592), '5-room': (635444, 460)},
        'Pasir Ris': {'4-room': (635000, 303), '5-room': (735000, 242)}}   # C: our medians, HDB resale records Nov 2025 to Oct 2026
AS_OF_FILE = '10 Nov 2026'
SALES_CHECKED = {'lucerne-grand': '2 Dec 2026', 'amberwood-at-holland': '3 Dec 2026', 'one-marina-gardens': '3 Dec 2026'}   # sales re-checked after AS_OF_FILE (Stacked Homes / LiveFree caveat counts)


def _num(t):
    m = re.search(r'\d[\d,]*', str(t)); return int(m.group().replace(',', '')) if m else None


def _sizes(fp):
    by = {}
    for r in fp:
        sz = _num(r[2]) if not isinstance(r[2], (int, float)) else r[2]
        if sz and isinstance(r[0], int) and 1 <= r[0] <= 5: by.setdefault(r[0], []).append(sz)
    out = {f'{b}-bed': int(round(statistics.median(v) / 5) * 5) for b, v in sorted(by.items()) if b in (2, 3, 4)}
    if not out: out = {f'{b}-bed': int(round(statistics.median(v) / 5) * 5) for b, v in sorted(by.items())}
    return out


def _lm(t):
    m = re.search(r'(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+(20\d\d)', str(t).lower())
    return int(m.group(2)) * 12 + ['jan','feb','mar','apr','may','jun','jul','aug','sep','oct','nov','dec'].index(m.group(1)) if m else None


def _top_year(t):
    ys = [int(y) for y in re.findall(r'20[2-3]\d', t)]
    return ys[0] if ys else 2030


def make(x):
    k = x['id']; ec = k == 'coastal-cabana' or bool(x.get('ec'))
    lh = not re.search(r'freehold|999', x['tenure'], re.I)
    homes = _num(x['units']); avg = x['avgPsf']
    app = NAME.get(k) or next((p for p in APP if norm(p['name']).startswith(norm(x['name'])[:10])), {})
    integ = bool(app.get('mall'))
    land = _num(x['land']) if re.match(r'\s*(About\s+)?\$[\d,]+ psf', x['land']) else None
    ccr = 'CCR' in x['region']
    top = _top_year(x['top'])
    n = (top + 5 - 2026) if ec else max(4, top + 1 - 2026)
    sale = 2026 + n
    towns = TOWNS[k]
    rows = NEAR[k]['r3']['rows']
    same = [r for r in rows if r[1] <= 1000 and (not any(w in r[2] for w in ('Freehold', '999', '947'))) == lh and bool(r[12]) == ec and (r[3] or 0) >= 2011]
    gap = (f"Current average ${avg:,} psf against " + ', '.join(f"{r[0]} (completed {r[3]}) at ${r[5]:,}" for r in same[:2]) + ' before the 5% area adjustment.'
           if same else f"Current average ${avg:,} psf; no {'executive condo' if ec else 'same-tenure condo'} completed since 2011 resells within 1 km.")
    names = {s: p['name'] for s, p in NAME.items()}
    near_l = [f"{names.get(s, s.replace('-', ' ').title())} ({d:.1f} km)" for s, d in NEAR[k].get('launches', []) if d <= 1.5 and s != k]
    supply = ('Other new projects within 1.5 km: ' + ', '.join(near_l[:5]) + '.') if near_l else 'No other new project within 1.5 km.'
    mrt = NEAR[k].get('mrt') or []
    m0 = mrt[0] if mrt else None
    sc = x['scores']
    s0 = {f's{i}': [a[0], a[1]] for i, a in enumerate(x['src'])}
    sold_line = x['sold'].rstrip('.')
    tl = (f"Buy now (November 2026) at the current average. Completion: {x['top']}. "
          + (f"The 5-year minimum occupation period then runs to about {sale}, when any Singaporean or PR can buy it. We look at a sale in {sale} ({n} years)." if ec
             else f"Seller's Stamp Duty applies for 4 years, so we look at a sale in {sale}, after the stamp duty ends and about a year after TOP ({n} years)."))
    c = dict(
        name=x['name'], selling=True, ec=ec, region=x['region'], fp_rows=x['fp'],
        absorb=(homes, x['soldPct'], max(1, 2026 * 12 + 10 - (_lm(x['launch']) or 2026 * 12 + 9))), leasehold=lh, land=land, land_src=x['land'],
        priceA_none=[['Land', x['land'], 'R', 's0', 'No land price per square foot of floor area was found, so no cost floor is worked out.'],
                     ['Developer floor price', 'Not available', 'C', None, 'Without a land price, no cost floor can be worked out.']],
        build=420 if ccr else 380, build_lab='E', build_src='arcadis', build_note=ARC if ccr else ARC_RCR,
        expected=(avg, avg), exp_word='current average', expected_note=x['avg'],
        conf_note=f"Real prices: {x['avg']}. Sales: {sold_line}. Sizes are the main layouts in the developer's unit list. Checked {AS_OF_FILE}; prices of the units left can differ from the average.",
        sizes=_sizes(x['fp']), sizes_note="Sizes are the main layouts in the developer's unit list.",
        bull_add=0.0, bull_why='No new Confirmed catalyst near the site in the holding period, so the bull case equals the base case.',
        years=n, buy_year=2026, timeline=tl, towns=towns,
        who=(f"At the {sale} resale, buyers are Singaporeans and PRs with no income ceiling, mostly HDB upgraders from {towns[0]} and {towns[1]}." if ec else
             f"Most buyers at resale will be HDB upgraders from {towns[0]} and {towns[1]} and private-condo owners nearby" + (", plus investors; foreign buyers pay 60% Additional Buyer's Stamp Duty." if ccr else '.')),
        district=district(k, lh, gap, supply, 'caveats') if not ec else district_ec(k, gap, supply),
        district_summary=f"{x['area']}, {x['district']}: {x['region']}.",
        district_line=('Several new projects nearby compete for the same buyers.' if len(near_l) >= 2 else 'Little new supply nearby competes for the same buyers.'),
        plan=([[f"{m0[0]} {'station' if 'LRT' in m0[0] else 'MRT'}", f"About {m0[1]:,} m", 'Open', 'Already in prices', 'Confirmed', 'onemap']] if m0 else [])
             + [['Master Plan 2025 (gazetted 1 Dec 2025)', 'Islandwide', 'In force', 'Sets the land use around the site', 'Confirmed', 'mp']],
        plan_line='No new Confirmed catalyst near the site in the holding period. Any growth has to come from the project itself and the wider market.',
        score=[['Location', sc['loc'][0], sc['loc'][1]], ['Entry price', None, 'entry'], ['Exit plan', None, 'exit'],
               ['Nearby food', sc['food'][0], sc['food'][1]], ['MRT proximity', sc['mrt'][0], sc['mrt'][1]]],
        pros=x['pros'][:4], cons=x['cons'][:4],
        compare=[[a[0], (f"${PSF[norm(a[0])]:,}" if PSF.get(norm(a[0])) else ''), '', '', a[1]] for a in x['alts'][:3]],
        facts=[['Sales so far', x['sold'], 'R', 's0', SALES_CHECKED.get(x['id'], AS_OF_FILE)], ['Price', x['avg'], 'R', 's0', AS_OF_FILE], ['Land cost', x['land'], 'R', 's0', AS_OF_FILE],
               ['Completion', x['top'], 'R', 's0', AS_OF_FILE], ['Tenure', x['tenure'], 'C', 's0', AS_OF_FILE], ['MRT', x['mrt'], 'C', 'onemap', AS_OF_FILE]],
        faq_extra=[[f"Is {x['name']} a good buy now?", None], ['How many units are left?', f"{sold_line} (checked {SALES_CHECKED.get(x['id'], AS_OF_FILE)}). Ask the sales team which stacks are still available before deciding."]],
        src_extra={**s0, 'onemap': ONEMAP, 'mp': MP}, confidence='Medium',
        self_slugs=tuple({k, re.sub(r'^-|-$', '', re.sub(r'[^a-z0-9]+', '-', x['name'].lower())), re.sub(r'^-|-$', '', re.sub(r'[^a-z0-9]+', '-', (app.get('name') or '').lower()))}))
    return c, (k, k, homes, integ, False)


def district_ec(k, gap, supply):
    rows = [r for r in NEAR[k]['r3']['rows'] if r[12]]
    g = [r for r in rows if r[10] is not None and (r[6] or 0) >= 10]
    w1 = [r for r in rows if r[1] <= 1000]
    gt = (f"Nearby ECs with a 3-bed record moved {min(r[10] for r in g):.1f}% to {max(r[10] for r in g):.1f}% a year over the past 4 years ({', '.join(r[0] for r in g[:3])}; URA caveats)." if len(g) > 1
          else f"Few nearby ECs have a 3-bed price record over 4 years with 10 or more resales a year.")
    return [['10-year price trend', 'URA non-landed index about 4.7% a year islandwide. ' + gt, 'C', 'caveats'], ['New vs older resale gap', gap, 'C', 'caveats'],
            ['Volume and liquidity', f"{len(w1)} resale ECs within 1 km with {sum(r[6] or 0 for r in w1)} resales in the past 12 months. How fast units sell: Not available yet.", 'C', 'caveats'],
            ['Rents', 'Gross yields of nearby ECs: Not available yet. URA: suburban (OCR) rents rose 3.1% in Q3 2026.', 'C', 'ura'], ['Supply risk', supply, 'C', 'caveats']]


SELLING = list(NL['L'])   # 26 Nov 2026: every launched file, including those 95% sold or more (few units left) and Sophia Meadow
P, META6 = {}, {}
for x in SELLING:
    P[x['id']], META6[x['id']] = make(x)


def _gain_labels(o):
    """Say which growth figure is before costs and which is after (11 Dec 2026)."""
    for r in o['gain']['scen']: r[1] = r[1] + ' price growth, before costs'
    o['strip'][3][2] = re.sub(r'\(([−-]?[\d.]+% a year)\)', r'(\1 after costs)', o['strip'][3][2])


def _amberwood(o):
    """Jack Leow's view from his Amberwood vs One Marina Gardens video (11 Dec 2026). Prices stay the standard's."""
    o['asOf'] = '11 Dec 2026'
    _gain_labels(o)
    o['verdict']['line'] += (' Against One Marina Gardens at about the same $2.8M for a 3-bed, Amberwood is the buy: its 3-bed at about $2,996 psf is about '
                             '$114 psf (about $105k on 925 sq ft) below the buy line.')
    o['exit']['who'] = ("Amberwood has only 3- to 5-bedroom homes, so the buyer at resale is a family: HDB upgraders from Queenstown and Clementi, landed owners in "
                        "District 10 who want to right-size, and parents who want Methodist Girls' School (primary, about 750 m). About 287 condo resales a year "
                        "within 2 km give a real market to sell into.")
    o['points'].insert(2, ['🏗️', 'The newest launches and land nearby', 'good',
                           "Dunearn House, about 870 m away, launched in July 2026 at $3,140 psf, and Skye at Holland sold 99% on its launch day in October 2025 at "
                           "$2,953. Amberwood at about $3,000 sits between the two, about $145 psf below Dunearn House. The next Holland Plain site cost Sim Lian "
                           "$1,491 psf ppr in May 2026, 4% more than Amberwood's land, so the next launch here should cost more, not less."])
    o['rec'].append(['🛏️', '4-bed', 'Buy at or below $3,200 psf (about $3.79M), walk away above $3,360. The current average is about $3,046.'])
    o['rec'].append(['⚠️', 'Risks', "Slow sales (29% sold about two months after launch), more Holland Plain supply (about 280 homes next door, and a third site of "
                                   "about 610 homes for tender in Dec 2026; Sim Lian controls the next one, so less risk of a price war but no rush to discount), and "
                                   "about 1 km to King Albert Park until the Cross Island Line interchange around 2032. What would change my mind: 3-beds above $3,270."])
    o['src']['skye'] = ['CapitaLand, UOL consortium and CapitaLand Development sold 99% of Skye at Holland on first day of launch (658 of 666, $2,953 psf), 11 Oct 2025',
                        'https://www.capitaland.com/en/about-capitaland/newsroom/news-releases/international/2025/october/cld-skye-at-holland-sales.html']
    o['src']['ura_gls26'] = ['URA, 2H2026 GLS Programme, Appendix 1 (Holland Plain, Confirmed List, about 610 homes, Dec 2026), 3 Jun 2026',
                             'https://isomer-user-content.by.gov.sg/467/ec6c37cd-d7c9-4d44-8f8f-74bb9dd316c1/pr26-41a.pdf']
    return o


def _omg(o):
    """Jack Leow's view from his Amberwood vs One Marina Gardens video (11 Dec 2026). Prices stay the standard's."""
    o['asOf'] = '11 Dec 2026'
    _gain_labels(o)
    o['plan'] = [r for r in o['plan'] if not r[0].startswith('Marina South MRT')]
    o['plan'][:0] = [['Marina South MRT (Thomson-East Coast Line)', 'Entrance on the ground floor', 'Built, not open; LTA will open it with the developments in the area, date to be advised',
                      'Not counted: no opening date', 'Planned', 'lta_ms'],
                     ['Marina South Pier MRT (North-South Line)', 'About 491 m', 'Open', 'Nearest open station; already in prices', 'Confirmed', 'onemap'],
                     ['Gardens by the Bay MRT (Thomson-East Coast Line)', 'About 546 m', 'Open', 'Already in prices', 'Confirmed', 'onemap']]
    o['verdict']['line'] += (' Same money as an Amberwood at Holland 3-bed (about $2.8M), opposite answer: here the 3-bed at about $2,935 psf is about $25 psf above '
                             'the walk-away line. You are also paying for a doorstep MRT station that is built but has no opening date.')
    o['points'].insert(2, ['🏗️', 'Cheaper land next door', 'bad',
                           "In October 2026 the Marina Gardens Lane site next door sold for $1,243 psf ppr (URA), 11% below this site's $1,402, and can yield about "
                           "390 homes. It breaks even at about $2,150 psf. If its developer keeps One Marina Gardens' margin, Jack Leow's estimate is a launch around "
                           "$2,650 to $2,700 psf (the standard's estimate, at the average launch margin, is about $2,730): roughly $250k less for a 970 sq ft 3-bed, "
                           "right next door. A bigger white site across the road, Marina Gardens Crescent (about 775 homes), drew a single bid in 2024 that was not "
                           "awarded and is now on URA's Reserve List, so a tender can be triggered at any time."])
    o['supply']['risk'] = 'High'
    for r in o['district']['rows']:
        if r[0] == 'Supply risk':
            r[1] = ("Marina Gardens Lane next door (about 390 homes) sold for 11% less land cost in Oct 2026; Marina Gardens Crescent across the road (about 775 homes) "
                    "is on URA's Reserve List; W Residences Marina View is about 1.5 km away.")
    o['district']['line'] = 'Cheaper land next door and more Marina South sites to come: your resale will compete with newer, cheaper launches.'
    o['rec'].append(['💼', 'Investors (2-bed)', 'The 2-bed at about $2,965 psf is above the $2,850 walk-away line. Wait to see the price of the launch next door.'])
    o['rec'].append(['🔄', 'What would change my mind', 'A 3-bed at or below $2,770 psf (about $2.69M), or LTA giving Marina South station an opening date.'])
    o['faq'].append(['Is Marina South MRT station open?',
                     'No. The station is built, with an entrance on the ground floor of One Marina Gardens, but LTA will open it together with the developments in the area '
                     'and has not given a date. The nearest open stations are Marina South Pier, about 491 m away, and Gardens by the Bay, about 546 m (straight line).'])
    o['src']['lta_ms'] = ['LTA, Thomson-East Coast Line: Marina South and Mount Pleasant open in tandem with developments in the area, date to be advised',
                          'https://lta.gov.sg/content/ltagov/en/upcoming_projects/rail_expansion/thomson_east_coast_line.html']
    o['src']['ura_gls26'] = ['URA, 2H2026 GLS Programme, Appendix 1 (Marina Gardens Crescent, Reserve List, about 775 homes), 3 Jun 2026',
                             'https://isomer-user-content.by.gov.sg/467/ec6c37cd-d7c9-4d44-8f8f-74bb9dd316c1/pr26-41a.pdf']
    return o


POST6 = {'amberwood-at-holland': _amberwood, 'one-marina-gardens': _omg}
