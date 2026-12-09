"""Batch 3 on method v2: Telok Blangah Road site, Dorset Gardens, Dover Drive site, Dairy Farm Walk (2026 site).
Imported by projects_v2.py."""

HDB3 = {  # C: our medians from HDB resale records (data.gov.sg), Nov 2025 to Oct 2026 [price, deals]
 'Bukit Merah': {'4-room': (938000, 403), '5-room': (1075000, 190)}, 'Queenstown': {'4-room': (1030000, 323), '5-room': (1235940, 94)},
 'Kallang/Whampoa': {'4-room': (900000, 316), '5-room': (951944, 124)}, 'Toa Payoh': {'4-room': (1000888, 428), '5-room': (1050000, 150)},
 'Clementi': {'4-room': (801500, 200), '5-room': (1150000, 86)}, 'Bukit Panjang': {'4-room': (570000, 378), '5-room': (696944, 226)},
 'Bukit Batok': {'4-room': (625000, 600), '5-room': (810000, 314)}}

ARC = "No developer cost published. Arcadis 2022 put above-average condos at S$2,550 to 3,350 per sq m of construction area; allowing for construction area above floor area and cost rises since 2022 gives about $380 psf of floor area."
SIZES_RCR = {'2-bed': 680, '3-bed': 950, '4-bed': 1250}
SIZES_OCR = {'2-bed': 700, '3-bed': 1000, '4-bed': 1300}
SIZES_NOTE = 'No unit mix released. Sizes are typical of 2025–2026 launches (our assumption).'
MP = ['URA, Master Plan 2025 gazetted, 1 Dec 2025', 'https://www.ura.gov.sg/Corporate/Media-Room/Media-Releases/pr25-64']
TL = "Buy at the 2027 launch. No completion date is published; we assume TOP around 2030 or 2031 (about 3.5 years after launch, typical for this size). Seller's Stamp Duty applies for 4 years, so we look at a sale in 2032 (5 years)."
FAQ_PRICE = 'Not announced. The developer has not released a price list, unit mix or project name. This analysis will be updated with the real prices and sizes.'

P = {}
P['telok-blangah-road-site'] = dict(
 name='Telok Blangah Road site', land=1326, land_src='URA tender: $918.3M, about $1,326 psf ppr, 3 bids', build=380, build_lab='E', build_src='arcadis', build_note=ARC,
 expected=(2700, 2800), expected_note='CBRE expects an average of $2,700 to $2,800 psf; PropNex expects above $2,800 (EdgeProp and CBRE, Nov 2025).',
 sizes=SIZES_RCR, sizes_note=SIZES_NOTE, bull_add=0.0,
 bull_why='No Confirmed catalyst near the site within the holding period: the Greater Southern Waterfront is a long-term plan, so the bull case equals the base case.',
 years=5, buy_year=2027, timeline=TL, towns=['Bukit Merah', 'Queenstown'],
 who='Most buyers at resale will be HDB upgraders from Bukit Merah and Queenstown, private-to-private movers in the Keppel Bay and HarbourFront area, and buyers who want the waterfront close to the city.',
 district=[['10-year price trend', 'URA non-landed index about 4.7% a year islandwide. The Keppel Bay condos nearby moved −4.9% to +0.6% a year over the past 4 years (Corals, Reflections; URA caveats), well behind the market.', 'C', 'caveats'],
           ['New vs older resale gap', 'Expected $2,700 to $2,800 psf against The Reef At King\'s Dock (completed 2024) at $2,462 and Reflections At Keppel Bay (2011) at $1,722 before the 5% area adjustment.', 'C', 'caveats'],
           ['Volume and liquidity', '7 resale condos within 1 km with 136 resales in the past 12 months; Reflections At Keppel Bay had 59. How fast units sell: Not available yet.', 'C', 'caveats'],
           ['Rents', 'Gross yields of nearby condos: Not available yet. URA: rents rose in Q3 2026.', 'C', 'ura'],
           ['Supply risk', 'The Island Residence at Keppel Bay (about 0.6 km) and the Berlayar Drive site (about 1.3 km, $1,515 psf ppr) are coming, and the Greater Southern Waterfront will add many more homes over time.', 'C', 'berlayar']],
 district_summary='Telok Blangah sits at the start of the Greater Southern Waterfront: a fine setting, but nearby waterfront condos have lagged the market and more supply is coming.',
 district_line='This district is entering a supply phase: the first private homes of the Greater Southern Waterfront, with Berlayar Drive and Keppel Bay launches close by, and older waterfront condos that have not grown.',
 plan=[['Greater Southern Waterfront (former Keppel Club and port land)', 'On the site\'s doorstep', 'Long term, over decades', 'New homes, offices and parks along the waterfront; also much more supply', 'Planned', 'gsw'],
       ['Berlayar Drive GLS (Hong Leong and GuocoLand, $1,515 psf ppr)', 'About 1.3 km', 'Awarded 2026, launch not announced', 'A direct competitor at the exit', 'Confirmed', 'berlayar'],
       ['Master Plan 2025 (gazetted 1 Dec 2025)', 'Islandwide', 'In force', 'Sets the land use around the site', 'Confirmed', 'mp']],
 plan_line='The Greater Southern Waterfront is a long-term plan, not a Confirmed catalyst within the holding period, so it adds nothing to the bull case.',
 score=[['Location', 7, 'City fringe beside Mount Faber and Keppel Bay, about 0.8 km from HarbourFront and VivoCity (OneMap). Few comparable new condos nearby.'],
        ['Entry price', None, 'entry'], ['Exit plan', None, 'exit'],
        ['Nearby food', 6, 'HarbourFront and VivoCity about 0.8 km away (HarbourFront MRT 762 m, OneMap). Hawker centres within a 5-minute walk: Not checked yet.'],
        ['MRT proximity', 7, 'Telok Blangah MRT (Circle Line) about 528 m in a straight line (OneMap): about a 7-minute walk.']],
 pros=['Waterfront and Mount Faber setting close to the city', 'HarbourFront and VivoCity nearby', 'Telok Blangah MRT within about 530 m', 'First private launch of the Greater Southern Waterfront'],
 cons=['Keppel Bay condos nearby have lagged the market for 4 years', 'Berlayar Drive and Keppel Bay launches compete at the exit', 'Expected price well above nearby resale', 'No published unit mix or name yet'],
 compare=[["The Reef At King's Dock", '$2,462 resale', 'Launched 2019, completed 2024', 'Keppel Bay waterfront', 'URA median, past 12 months'], ['Berlayar Drive site', 'Land $1,515 psf ppr', 'Not announced', 'About 1.3 km', 'Higher land cost than this site']],
 facts=[['Land price', '$918.3M, about $1,326 psf ppr', 'C', 'ura_tb', '20 Nov 2025'], ['Bids', '3; next bids about $1,271 (GuocoLand, Hong Leong) and $1,246 psf ppr', 'C', 'edgeprop_tb', '4 Nov 2025'],
        ['Developer', 'Kingsford Group (Kingsford Huray Development Pte Ltd)', 'C', 'ura_tb', '20 Nov 2025'], ['Homes', 'About 745 (estimate)', 'R', 'edgeprop_tb', 'Nov 2025'],
        ['Tenure', '99 years', 'C', 'ura_tb', 'Nov 2025'], ['Expected price', '$2,700 to $2,800 psf (CBRE); above $2,800 (PropNex)', 'E', 'cbre_tb', 'Nov 2025'],
        ['Price list, unit mix, name', 'Not available yet', 'C', 'ura_tb', '25 Nov 2026']],
 faq_extra=[['Is the Telok Blangah Road condo a good investment?', None], ['When will the price list be out?', FAQ_PRICE]],
 src_extra={'ura_tb': ['URA, tender award for the Telok Blangah Road site, 20 Nov 2025', 'https://www.ura.gov.sg/news/media/pr25-59/'],
            'edgeprop_tb': ['EdgeProp, Kingsford tops tender for Telok Blangah Road GLS site with $1,326 psf ppr bid, Nov 2025', 'https://www.edgeprop.sg/property-news/kingsford-tops-tender-telok-blangah-road-gls-site-1326-psf-ppr-bid'],
            'cbre_tb': ['CBRE, commentary on the Telok Blangah Road tender closing, Nov 2025', 'https://www.cbre.com.sg/press-releases/commentary-on-ura-tender-closing-at-telok-blangah-road-residential-site'],
            'berlayar': ['EdgeProp, Hong Leong-GuocoLand sole bid for Berlayar Drive at $1,515 psf ppr', 'https://www.edgeprop.sg/property-news/hong-leong-holdings-guocoland-jv-submits-sole-bid-berlayar-drive-gls-site-1515-psf-ppr'],
            'gsw': ['URA, Greater Southern Waterfront', 'https://www.ura.gov.sg/land-planning/planning-strategies/optimising-land/'],
            'mp': MP},
 confidence='Low')

P['dorset-gardens'] = dict(
 name='Dorset Gardens', land=1338, land_src='URA tender: $524.3M, about $1,338 psf ppr, 9 bids', build=380, build_lab='E', build_src='arcadis', build_note=ARC,
 expected=(2600, 2800), expected_note='EdgeProp reports prices from about $2,500 psf; CBRE expects an average of $2,700 to $2,800 psf (Oct 2025). We test $2,600 to $2,800.',
 exp_word='tested', sizes=SIZES_RCR, sizes_note=SIZES_NOTE, bull_add=0.0,
 bull_why='No new Confirmed catalyst near the site: Farrer Park MRT has been open since 2003, so the bull case equals the base case.',
 years=5, buy_year=2027, timeline="Buy at the launch, targeted for the first half of 2027 (UOL, 12 Aug 2026). No completion date is published; we assume TOP around 2030 or 2031. Seller's Stamp Duty applies for 4 years, so we look at a sale in 2032 (5 years).",
 towns=['Kallang/Whampoa', 'Toa Payoh'],
 who='Most buyers at resale will be HDB upgraders from Kallang/Whampoa and Toa Payoh, city workers who want a short commute, and families for Farrer Park Primary School about 100 m away. The 1,843 Prime Location HDB flats next door (Farrer Park Fields and Farrer Park Arena) carry a 10-year minimum occupation period, so their owners are unlikely to be buyers by 2032.',
 district=[['10-year price trend', 'URA non-landed index about 4.7% a year islandwide. Older 99-year condos nearby with a 4-year record: Kentish Green 4.4% a year (URA caveats).', 'C', 'caveats'],
           ['New vs older resale gap', 'Tested $2,600 to $2,800 psf against Piccadilly Grand (completed 2025) at $2,386 and Uptown @ Farrer (2021) at $1,958 before the 5% area adjustment.', 'C', 'caveats'],
           ['Volume and liquidity', 'At least 25 resale condos within 1 km, mostly small freehold blocks; 152 resales in the past 12 months. How fast units sell: Not available yet.', 'C', 'caveats'],
           ['Rents', 'Gross yields of nearby condos: Not available yet. URA: rents rose in Q3 2026.', 'C', 'ura'],
           ['Supply risk', 'Several city-fringe launches within 1 to 3 km (Sophia Meadow, The Collective at One Sophia, the Newton and Peck Hay Road sites), but few large 99-year condos right next to it.', 'C', 'caveats']],
 district_summary='Farrer Park is a mature city-fringe area of small freehold blocks, with very few large new 99-year condos.',
 district_line='This district is mature: little large-condo supply right here, though several city-fringe launches within 3 km compete for the same buyers.',
 plan=[['Farrer Park MRT (North East Line)', 'About 450 m on foot (5 to 6 minutes); about 300 m in a straight line', 'Open since 2003', 'Direct line to the city and Punggol; already in prices', 'Confirmed', 'lta_nel'],
       ['Master Plan 2025 (gazetted 1 Dec 2025)', 'Islandwide', 'In force', 'Keeps the area residential and mixed-use', 'Confirmed', 'mp']],
 plan_line='No major transformation is planned near this site. Any growth has to come from the location itself and the wider market.',
 score=[['Location', 8, 'City fringe next to Farrer Park MRT, Little India and Farrer Park Primary School (about 94 m, OneMap).'],
        ['Entry price', None, 'entry'], ['Exit plan', None, 'exit'],
        ['Nearby food', 8, 'Little India and the Tekka area about 0.6 km away (Little India MRT 615 m, OneMap). Hawker centres within a 5-minute walk: Not checked yet.'],
        ['MRT proximity', 9, 'Farrer Park MRT about 302 m in a straight line (OneMap) and about 450 m on foot: a 5- to 6-minute walk (walked by Jack Leow, 9 Dec 2026). No direct link, unlike Piccadilly Grand. Little India (Downtown Line) is one stop away and Dhoby Ghaut two.']],
 pros=['Farrer Park MRT about 450 m on foot (5 to 6 minutes)', 'Farrer Park Primary School about 100 m away', 'Close to the city and Little India', 'Few large new 99-year condos nearby'],
 cons=['Several city-fringe launches compete for the same buyers', 'Small site; fewer facilities than larger condos', 'Busy, older surroundings; Little India is crowded at weekends', 'No direct MRT link, unlike Piccadilly Grand next door; the North East Line is the only line until you change', 'No published unit mix yet'],
 compare=[['Piccadilly Grand', '$2,386 resale', 'Launched 2022 at $2,150, completed 2025', 'About 340 m', 'URA median, past 12 months; linked to Farrer Park MRT'], ['Sophia Meadow', '$2,802', 'Aug 2026', 'About 1.2 km', '103-year lease']],
 facts=[['Land price', '$524.3M, about $1,338 psf ppr', 'C', 'ura_dg', 'Oct 2025'], ['Bids', '9; lowest about $1,123 psf ppr', 'C', 'edgeprop_dg', '9 Oct 2025'],
        ['Developer', 'UOL Group 80%, Kheng Leong 20% (UOL holds its 80% as UOL 60% and its subsidiary Singapore Land 20%; United Venture Development (2022) Pte Ltd)', 'C', 'uol_dg', '12 Aug 2026'], ['Homes', 'About 428, in two 28-storey towers', 'C', 'uol_dg', '12 Aug 2026'],
        ['Tenure', '99 years', 'C', 'ura_dg', 'Oct 2025'], ['Launch', "First half of 2027 (developer's target)", 'C', 'uol_dg', '12 Aug 2026'],
        ['Prime Location HDB flats next door', '1,843: Farrer Park Fields (1,274) and Farrer Park Arena (569, on Dorset Road), both launched in 2023; 10-year minimum occupation period', 'R', 'hdb_fpa', '9 Dec 2026'],
        ['Expected price', 'From about $2,500 psf (EdgeProp); average $2,700 to $2,800 (CBRE)', 'E', 'cbre_dg', 'Oct 2025'], ['Price list, unit mix', 'Not available yet', 'C', 'ura_dg', '25 Nov 2026']],
 faq_extra=[['Is Dorset Gardens a good investment?', None], ['When will the price list be out?', 'Not announced. UOL targets a launch in the first half of 2027 (results presentation, 12 Aug 2026). This analysis will be updated with the real prices and sizes.']],
 src_extra={'ura_dg': ['URA, tender award for the Dorset Road site', 'https://www.ura.gov.sg/corporate/media-room/media-releases/pr25-52'],
            'edgeprop_dg': ['EdgeProp, UOL, Singapore Land and Kheng Leong top nine bids for Dorset Road at $1,338 psf ppr, Oct 2025', 'https://www.edgeprop.sg/property-news/uol-group-and-singapore-land-group-top-nine-bids-dorsett-road-site-1338-psf-ppr-offer'],
            'cbre_dg': ['CBRE, commentary on the Dorset Road tender closing, Oct 2025', 'https://www.cbre.com.sg/press-releases/commentary-on-ura-tender-closing-at-dorset-road-residential-site'],
            '99_dg': ['99.co, Dorset Gardens project page', 'https://www.99.co/singapore/condos-apartments/dorset-gardens'],
            'uol_dg': ['UOL Group, 1H2026 results presentation (SGX), 12 Aug 2026', 'https://www.uol.com.sg/wp-content/uploads/uol-financial-results/1H2026_Presentation.pdf'],
            'hdb_fpa': ['HDB, Farrer Park Arena sales brochure (569 flats), May 2023; Farrer Park Fields 1,274 flats (99.co)', 'https://assets.hdb.gov.sg/residential/buying-a-flat/finding-a-flat/sales-brochure/23MAYBTO_pdf_selection/farrer_park_arena.pdf'],
            'cdl_pg': ['CDL, 77% of units at Piccadilly Grand snapped up on launch weekend (315 of 407 at $2,150 psf), May 2022', 'https://cdl.com.sg/newsroom/77-of-units-at-piccadilly-grand-snapped-up-on-launch-weekend'],
            'lta_nel': ['LTA, North East Line', 'https://www.lta.gov.sg/content/ltagov/en/getting_around/public_transport/rail_network.html'],
            'mp': MP},
 confidence='Low')

P['dover-drive-site'] = dict(
 name='Dover Drive site', land=1556, land_src='URA tender: $951M, about $1,556 psf ppr, 6 bids', build=380, build_lab='E', build_src='arcadis', build_note=ARC,
 expected=(2800, 2900), expected_note='CBRE expects an average of $2,800 to $2,900 psf; PropNex above $2,900; Knight Frank above $3,200 (EdgeProp, Mar 2026).',
 sizes=SIZES_RCR, sizes_note=SIZES_NOTE, bull_add=0.0,
 bull_why='The Dover-Medway precinct is Planned, not Confirmed, and one-north MRT is already open, so the bull case equals the base case.',
 years=5, buy_year=2027, timeline=TL, towns=['Queenstown', 'Clementi'],
 who='Most buyers at resale will be HDB upgraders from Queenstown and Clementi, one-north and NUS staff, and families for Fairfield Methodist School (primary) about 350 m away.',
 district=[['10-year price trend', 'URA non-landed index about 4.7% a year islandwide. Nearby 99-year condos grew 5.2% to 6.1% a year over the past 4 years (The Clement Canopy, The Rochester Residences; URA caveats).', 'C', 'caveats'],
           ['New vs older resale gap', 'Expected $2,800 to $2,900 psf against Hudson Place Residences (launched May 2026 at $2,458) and Clavon (completed 2024) at $2,159.', 'C', 'hudson'],
           ['Volume and liquidity', '5 resale condos within 1 km with 74 resales in the past 12 months. How fast units sell: Not available yet.', 'C', 'caveats'],
           ['Rents', 'Gross yields of nearby condos: Not available yet. URA: rents rose in Q3 2026.', 'C', 'ura'],
           ['Supply risk', 'Up to about 6,000 more homes are planned in the Dover-Medway precinct; Hudson Place Residences (about 1.6 km) launched in 2026 and Elta (about 1.8 km) is nearby.', 'R', 'propnex_dd']],
 district_summary='Dover sits between one-north and NUS, at the start of a planned new housing precinct.',
 district_line='This district is entering a supply phase: the land price set a city-fringe record, and up to about 6,000 more homes are planned in Dover-Medway.',
 plan=[['Dover-Medway precinct: up to about 6,000 new homes', 'Around the site', 'Over the next decade, not dated', 'More amenities; also much more supply', 'Planned', 'propnex_dd'],
       ['one-north MRT (Circle Line)', 'About 527 m', 'Open since 2011', 'Already in prices', 'Confirmed', 'onemap'],
       ['Master Plan 2025 (gazetted 1 Dec 2025)', 'Islandwide', 'In force', 'Sets the land use around the site', 'Confirmed', 'mp']],
 plan_line='The new precinct is Planned, not Confirmed, and it adds supply as well as amenities, so it adds nothing to the bull case.',
 score=[['Location', 7, 'Between one-north and NUS, about 350 m from Fairfield Methodist School (primary) (OneMap).'],
        ['Entry price', None, 'entry'], ['Exit plan', None, 'exit'],
        ['Nearby food', 5, 'Shops planned on the first storey (tender). Hawker centres within a 5-minute walk: Not checked yet.'],
        ['MRT proximity', 7, 'one-north MRT about 527 m in a straight line (OneMap): about a 7-minute walk. Kent Ridge MRT about 717 m.']],
 pros=['Between one-north and NUS: a deep rental and owner pool', 'Fairfield Methodist School (primary) about 350 m away', 'Nearby 99-year condos grew 5% to 6% a year over 4 years', 'Shops on the first storey'],
 cons=['Record city-fringe land price: the expected launch price is far above nearby condos', 'Up to about 6,000 more homes planned around it', 'MRT about 530 m away, not next door', 'No published unit mix or name yet'],
 compare=[['Hudson Place Residences', '$2,458', 'May 2026', 'About 1.6 km', 'Same developer group'], ['Clavon', '$2,159 resale', 'Completed 2024', 'About 1.9 km', 'URA median, past 12 months']],
 facts=[['Land price', '$951M, about $1,556 psf ppr', 'C', 'edgeprop_dd', '26 Mar 2026'], ['Bids', '6', 'C', 'edgeprop_dd', '26 Mar 2026'],
        ['Developer', 'Qingjian Realty, Forsea Holdings and Jianan Capital', 'C', 'edgeprop_dd', '26 Mar 2026'], ['Homes', 'About 625 (estimate), with shops on the first storey', 'R', 'edgeprop_dd', 'Mar 2026'],
        ['Tenure', '99 years', 'C', 'edgeprop_dd', 'Mar 2026'], ['Expected price', '$2,800 to $2,900 psf (CBRE); above $2,900 (PropNex)', 'E', 'cbre_dd', 'Mar 2026'],
        ['Price list, unit mix, name', 'Not available yet', 'C', 'edgeprop_dd', '25 Nov 2026']],
 faq_extra=[['Is the Dover Drive condo a good investment?', None], ['When will the price list be out?', FAQ_PRICE]],
 src_extra={'edgeprop_dd': ['EdgeProp, Forsea–Qingjian–Jianan JV sets new RCR benchmark with $1,556 psf ppr at Dover Drive, Mar 2026', 'https://www.edgeprop.sg/property-news/qingjian-led-jv-tops-dover-drive-gls-1556-psf-ppr-bid'],
            'cbre_dd': ['CBRE, commentary on the Dover Drive tender closing, Mar 2026', 'https://www.cbre.com.sg/press-releases/commentary-on-ura-tender-closing-at-dover-drive-residential-with-commercial-at-the-first-storey'],
            'propnex_dd': ['PropNex, new homes in Dover Drive first out of the gate in the Dover-Medway precinct', 'https://propnex.com/picks-details/1221/new-homes-in-dover-drive-to-be-first-out-of-the-gate-in-dover-medway-precinct'],
            'hudson': ['Our Hudson Place Residences file (launch $2,458 psf, May 2026)', '/condo-analysis/hudson-place-residences/'],
            'onemap': ['OneMap (SLA), straight-line distances', 'https://www.onemap.gov.sg/'],
            'mp': MP},
 confidence='Low')

P['impressions-at-dairy-farm'] = dict(
 name='Dairy Farm Walk site (2026)', land=962, land_src='URA tender: $427M, about $962 psf ppr, 5 bids', build=380, build_lab='E', build_src='arcadis', build_note=ARC,
 expected=(2150, 2300), expected_note='PropNex expects above $2,150 psf; 99.co above $2,100; a listing-site analysis $2,200 to $2,300 (Jan 2026).',
 sizes=SIZES_OCR, sizes_note=SIZES_NOTE, bull_add=0.0,
 bull_why='No new Confirmed catalyst near the site: Hillview MRT on the Downtown Line has been open since 2015, so the bull case equals the base case.',
 years=5, buy_year=2027, timeline=TL, towns=['Bukit Panjang', 'Bukit Batok'],
 who='Most buyers at resale will be HDB upgraders from Bukit Panjang and Bukit Batok, and families who want a quiet, green setting by the Bukit Timah and Dairy Farm nature parks.',
 district=[['10-year price trend', 'URA non-landed index about 4.7% a year islandwide. Nearby 99-year condos grew 4.7% to 5.9% a year over the past 4 years (The Skywoods, Foresque Residences; URA caveats).', 'C', 'caveats'],
           ['New vs older resale gap', 'Expected $2,150 to $2,300 psf against Narra Residences next door (launched Jan 2026 at $2,180) and Dairy Farm Residences (completed 2023) at $1,731.', 'C', 'narra'],
           ['Volume and liquidity', '8 resale condos within 1 km with 80 resales in the past 12 months. How fast units sell: Not available yet.', 'C', 'caveats'],
           ['Rents', 'Gross yields of nearby condos: Not available yet. URA: suburban (OCR) rents rose 3.1% in Q3 2026.', 'C', 'ura'],
           ['Supply risk', 'Narra Residences (540 homes) next door completes around the same time; The Sen and Solano Grand (EC) are within 3 km.', 'C', 'narra']],
 district_summary='Dairy Farm is a quiet, green, low-density corner of Bukit Panjang where two new condos will finish side by side.',
 district_line='This district is in a supply phase: Narra Residences and this site (about 1,020 homes together) complete at about the same time, next to several mid-2010s condos.',
 plan=[['Hillview MRT (Downtown Line)', 'About 837 m', 'Open since 2015', 'Already in prices', 'Confirmed', 'onemap'],
       ['Master Plan 2025 (gazetted 1 Dec 2025)', 'Islandwide', 'In force', 'Keeps the area low-density residential beside the nature parks', 'Confirmed', 'mp']],
 plan_line='No major transformation is planned near this site. Any growth has to come from the project itself and the wider market.',
 score=[['Location', 6, 'Quiet, green and low-density next to the Dairy Farm and Bukit Timah nature parks; CHIJ Our Lady Queen of Peace about 685 m (OneMap).'],
        ['Entry price', None, 'entry'], ['Exit plan', None, 'exit'],
        ['Nearby food', 4, 'Little within a short walk. Hawker centres within a 10-minute walk: Not checked yet.'],
        ['MRT proximity', 5, 'Hillview MRT about 837 m in a straight line (OneMap): about a 12-minute walk.']],
 pros=['Lowest land rate in this batch ($962 psf ppr)', 'Green, low-density setting by the nature parks', 'Nearby 99-year condos grew about 5% a year over 4 years', 'Can launch near Narra Residences\' price'],
 cons=['Narra Residences next door competes at the exit', 'MRT about 12 minutes\' walk away', 'Little food within a short walk', 'No published unit mix or name yet'],
 compare=[['Narra Residences', '$2,180', 'Jan 2026', 'Next door', 'Land $1,020 psf ppr'], ['Dairy Farm Residences', '$1,731 resale', 'Completed 2023', 'About 170 m', 'URA median, past 12 months']],
 facts=[['Land price', '$427M, about $962 psf ppr', 'C', 'ura_df', '22 Jan 2026'], ['Bids', '5', 'C', 'edgeprop_df', '22 Jan 2026'],
        ['Developer', 'Roxy-Pacific, Macly, LWH Holdings and ABR Holdings', 'C', 'edgeprop_df', 'Jan 2026'], ['Homes', 'About 480 (estimate)', 'R', 'edgeprop_df', 'Jan 2026'],
        ['Tenure', '99 years', 'C', 'ura_df', 'Jan 2026'], ['Expected price', 'Above $2,150 psf (PropNex)', 'E', 'edgeprop_df', 'Jan 2026'],
        ['Price list, unit mix, name', 'Not available yet', 'C', 'ura_df', '25 Nov 2026']],
 faq_extra=[['Is the Dairy Farm Walk condo a good investment?', None], ['How does it compare with Narra Residences?', 'Narra Residences, next door, launched at $2,180 psf in January 2026 on land that cost $1,020 psf ppr, about 6% more than this site. This site can launch near or below Narra\'s price, which keeps it competitive at the exit.']],
 src_extra={'ura_df': ['URA, tender award for the Dairy Farm Walk site', 'https://www.ura.gov.sg/Corporate/Media-Room/Media-Releases/pr26-07'],
            'edgeprop_df': ['EdgeProp, Roxy-Pacific-led consortium tops Dairy Farm Walk at $962 psf ppr, Jan 2026', 'https://www.edgeprop.sg/property-news/abr-holdings-led-consortium-submits-top-bid-962-psf-ppr-dairy-farm-walk-gls-site'],
            'narra': ['Our Narra Residences file (launch $2,180 psf, Jan 2026)', '/condo-analysis/narra-residences/'],
            'onemap': ['OneMap (SLA), straight-line distances', 'https://www.onemap.gov.sg/'],
            'mp': MP},
 confidence='Low')

META3 = {'telok-blangah-road-site': ('telok-blangah-road-gls', 745), 'dorset-gardens': ('dorset-gardens', 428),
         'dover-drive-site': ('dover-drive-gls', 625), 'impressions-at-dairy-farm': ('dairy-farm-walk-2026-gls-site', 480)}


def _dorset_view(o):
    """Jack Leow's view from his Dorset Gardens video (9 Dec 2026). The buy-at and walk-away prices stay the standard's."""
    o['asOf'] = '9 Dec 2026'   # content last changed 9 Dec 2026 (other analyses keep the global AS_OF)
    o['verdict']['line'] += (' Below about $2,700 psf for a 3-bed (about $2.57M for 950 sq ft) it is a strong buy. If the new lease matters little to you, '
                             'a Piccadilly Grand resale next door gives a bigger 3-bed linked to the MRT for about the same money (a 1,087 sq ft 3-bed sold '
                             'for about $2.74M in the last 6 months, URA).')
    i = [r[0] for r in o['priceA']].index('Likely launch, from cost')
    o['priceA'].insert(i, ['Lowest likely launch', 'about $2,610 to $2,720 psf', 'E', None,
                           'Break-even plus a 15% to 20% margin, the low end of what developers aim for: roughly the lowest price they would want to launch at. '
                           'Launches since 2023 averaged 27%, which points higher (next row).'])
    o['priceDecide'] += (' Cross-checks (Jack Leow, 9 Dec 2026). Land anchor: The Orie in Toa Payoh paid $1,360 psf ppr for its land and launched at an average '
                         '$2,704 psf in January 2025; this site cost $22 less, and two more years of costs and prices point to about $2,650 to $2,750. '
                         'Age rule: Piccadilly Grand\'s 3-bed-size resales ($2,450, plus 5% for the old area rules, $2,573) plus $45 to $50 psf for each of '
                         'the 5 to 6 years Dorset will be newer give about $2,800 to $2,870, a ceiling because Piccadilly is linked to the MRT and this site '
                         'is not. Without Soleil @ Sinaran (completed 2011, in Novena, D11) the competitors\' average would be about $2,760.')
    o['points'].insert(2, ['🔁', 'The resale next door', 'info',
                           'Piccadilly Grand launched in May 2022 at an average $2,150 psf (CDL: 315 of 407 sold on the launch weekend) and obtained TOP in September 2025. '
                           'Its resales over the last 6 months had a median of $2,386 psf (URA): about +11% in four and a half years, before costs. '
                           'At $2,850 psf a Dorset 3-bed is about $2.71M for about 950 sq ft; a 1,087 sq ft Piccadilly 3-bed sold for about $2.74M. '
                           'At $2,700 the Dorset 3-bed is about $2.57M, and the new lease is then clearly worth it.'])
    i = [r[1] for r in o['rec']].index('Walk away')
    o['rec'].insert(i, ['💡', 'Strong buy', 'A 3-bed at or below about $2,700 psf (about $2.57M): then Dorset beats the Piccadilly Grand resale next door on price as well as age.'])
    o['rec'].append(['🔁', 'If you want space now', 'A Piccadilly Grand resale gets you a bigger 3-bed, linked to the MRT, for about the same money. If the new lease does not matter much to you, that is the better buy.'])
    o['faq'].append(['Is Dorset Gardens better than a Piccadilly Grand resale?',
                     'Only at the right price. At $2,850 psf a 3-bed is about $2.71M, about what a bigger 1,087 sq ft Piccadilly Grand 3-bed sold for (about $2.74M, URA), '
                     'and Piccadilly is linked to Farrer Park MRT today. Below about $2,700 psf (about $2.57M) Dorset wins on price as well as a lease about 5 years newer.'])
    return o

POST3 = {'dorset-gardens': _dorset_view}
