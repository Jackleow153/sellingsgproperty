"""Batch 2 analyses to docs/ANALYSIS-STANDARD.md: Upper Thomson Road Parcel A, Lentor Signature, Bedok Rise site.
Run: python3 scripts/analysis/batch2.py > /tmp/batch2.json, then merge into the STD line of data/condo-analysis.html."""
import json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from batch1 import build, MALL, UNITS_MALL, HDB, IDX
IDX['2025Q3'] = 208.5   # C: URA non-landed price index

# C: completed condos, yearly average psf from URA caveats via Stacked Homes (our completed-condo files); launch year = first sales year
MALL['Jadescape'] = (2018.7, 1669, 2022, {'2018': 1669, '2019': 1693, '2020': 1740, '2021': 1780, '2022': 1915, '2023': 2130, '2024': 2172, '2025': 2289, '2026': 2325})
MALL['AMO Residence'] = (2022.5, 2114, 2025, {'2022': 2114, '2023': 2288, '2024': 2328, '2025': 2480, '2026': 2517})
MALL['Lentor Modern'] = (2022.7, 2125, 2025, {'2022': 2125, '2023': 2087, '2024': 2250, '2025': 2343, '2026': 2387})
UNITS_MALL.update({'Jadescape': 1206, 'AMO Residence': 372, 'Lentor Modern': 605})
COMPLETED = {'jadescape': ['Our Jadescape file (URA caveats via Stacked Homes)', '/condo-analysis/jadescape/'],
             'amo': ['Our AMO Residence file (URA caveats via Stacked Homes)', '/condo-analysis/amo-residence/'],
             'lentormodern': ['Our Lentor Modern file (URA caveats via Stacked Homes)', '/condo-analysis/lentor-modern/']}
SIZES_LCR = ['Stacked Homes, Lentor Central Residences review (3-bed from 915 sq ft, 4-bed from 1,184 sq ft)', 'https://stackedhomes.com/editorial/is-lentor-central-residences-worth-a-look-with-3-bedders-priced-from-1-813m']

P = {}
P['upper-thomson-road-parcel-a'] = dict(
 name='Upper Thomson Road Parcel A', land=1062, land_src='URA tender: $613.9M, about $1,062 psf ppr, 5 bids', build=380, build_lab='E', build_src='arcadis',
 build_note='No developer cost published. Arcadis 2022 put above-average condos at S$2,550 to 3,350 per sq m of construction area (about $237 to $311 psf); allowing for construction area above floor area and cost rises since 2022 gives about $380 psf of floor area.',
 route1=[('Springleaf Residence launch average (next door, Springleaf MRT)', 2175, '2025Q3', 'springleaf'), ('Lentor Gardens Residences launch average (about 2 km, Lentor MRT)', 2350, '2026Q3', 'lentorgardens')],
 route2=None,
 expected=(2200, 2400), expected_note='Knight Frank, SRI, ERA and PropNex expected about $2,200 to $2,400 psf or more at the tender (EdgeProp, Oct 2025).',
 sizes={'2-bed': 700, '3-bed': 950, '4-bed': 1250}, sizes_src='sizes_lcr', sizes_note='No unit mix released. Sizes follow Lentor Central Residences nearby (3-bed from 915 sq ft, 4-bed from 1,184 sq ft; Stacked Homes).',
 comps=['Jadescape', 'AMO Residence', 'Lentor Modern'], bull_add=0.0,
 bull_why='No new Confirmed catalyst near the site: Springleaf MRT on the Thomson-East Coast Line has been open since 28 Aug 2021, so the bull case equals the base case.',
 years=5, top_month=48, buy_year=2027, timeline="Buy at the launch Wee Hur targets for the first half of 2027. Wee Hur expects completion in the first half of 2031, subject to execution (1H2026 results, 14 Aug 2026). Seller's Stamp Duty applies for 4 years, so we test a sale about a year after TOP, in 2032 (5 years), and also 6 years.",
 towns=['Ang Mo Kio', 'Bishan', 'Yishun'],
 who='Most buyers at resale will be landed owners on Upper Thomson, Mandai and Sembawang Road who want to right-size, their grown-up children, and HDB upgraders from Ang Mo Kio, Bishan, Woodlands and Yishun who want the Thomson-East Coast Line: Lentor is one stop away and Caldecott five.',
 district=[['10-year price trend', 'URA non-landed index about 4.7% a year islandwide. Nearby completed launches grew 3.1% to 5.2% a year from launch to a year after completion (Lentor Modern, AMO Residence, Jadescape).', 'C', 'ppi'],
           ['New vs older resale gap', 'Expected $2,200 to $2,400 psf against The Essence (completed 2023, 84 homes) at $1,477 and Meadows @ Peirce (2012) at $1,704. Few comparable resale condos sit within walking distance.', 'C', 'caveats'],
           ['Volume and liquidity', 'Only 14 resale condos within 3 km and 5 within 1 km, with 16 resales in the past 12 months within 2 km (all of them within 1 km): a thin private resale market near Springleaf. How fast units sell: Not available yet.', 'C', 'caveats'],
           ['Rents', 'Gross yields of nearby comparables: Not available yet. URA: suburban (OCR) rents rose 3.1% in Q3 2026.', 'C', 'ura'],
           ['Supply risk', 'Springleaf Residence (941 homes) next door completes around the same time, Lentor estate projects are about 2 km away, and Thomson Reserve (1,268 homes) launched in Oct 2026. The next Lentor site drew a record $1,278 psf ppr in Mar 2026 (Lentor Signature).', 'C', 'springleaf']],
 district_summary='Springleaf is a quiet, green corner of Upper Thomson with a thin resale market, where two new projects next to each other will finish at about the same time.',
 district_line='This district is in a supply-heavy phase: Springleaf Residence (941 homes) and this site (about 595) complete side by side, with few older condos nearby to set resale prices.',
 plan=[['Springleaf MRT (Thomson-East Coast Line)', 'About 130 m in a straight line (about a 2-minute walk)', 'Open since 28 Aug 2021', 'Woodlands 2 stops, Caldecott (Circle Line) 5, Orchard 9; already in prices', 'Confirmed', 'lta_tel'],
       ['RTS Link to Johor Bahru at Woodlands North', 'Three stops on the Thomson-East Coast Line', 'Targeted for Feb 2027, subject to safety certification and final approvals', 'Easier trips to Johor Bahru; small effect on prices here', 'Planned', 'lta_rts'],
       ['Master Plan 2025 (gazetted 1 Dec 2025)', 'Islandwide', 'In force', 'Keeps the area low-rise residential beside the nature parks', 'Confirmed', 'mp']],
 plan_line='No major transformation is planned near this site. Any growth has to come from the project itself and the wider market.',
 score=[['Location', 6, 'Upper Thomson beside Springleaf Nature Park and Upper Seletar Reservoir Park; quiet, but few shops, no primary school within 1 km and a thin private resale market. Thomson Plaza and Junction 8 are about 15 minutes by car.'], ['Entry price', None, 'entry'], ['Exit plan', None, 'exit'],
        ['Nearby food', 4, 'A few shophouses along Upper Thomson Road; little else within a short walk. Hawker centres within a 10-minute walk: Not checked yet.'],
        ['MRT proximity', 9, 'Springleaf MRT about 130 m away (straight line): about a 2-minute walk. Woodlands 2 stops, Woodlands North and the RTS Link 3, Caldecott 5, Orchard 9 (Mount Pleasant station on the way is not open yet).']],
 pros=['Springleaf MRT about 130 m away (about a 2-minute walk)', 'Shops and a childcare centre (at least 1,000 m²) on the ground floor, required by URA', 'Green, quiet setting by Springleaf Nature Park', 'Comparables nearby grew well from launch to completion'],
 cons=['Springleaf Residence (941 homes) next door completes about 2 years earlier, with a lower cost base, and competes at the exit', 'No primary school within 1 km', 'Thin private resale market nearby', 'Little food within a short walk', 'Some stacks may face the expressway or Upper Thomson Road: check before booking'],
 compare=[['Springleaf Residence', '$2,175', 'Aug 2025', 'Next door, Springleaf MRT', 'Not tested'], ['Lentor Gardens Residences', '$2,350', 'Jul 2026', 'Lentor MRT', 'Not tested']],
 facts=[['Land price', '$613.9M, about $1,062 psf ppr', 'C', 'ura_ut', '31 Oct 2025'], ['Bids', '5: $1,062 (Wee Hur, GSC) · $1,040 (Frasers, Soilbuild) · $945 · $940 · $934 psf ppr', 'C', 'ura_ut_bids', '23 Oct 2025'],
        ['Developer', 'Wee Hur Property and GSC Holdings (URA); reported: Wee Hur holds 50%, and GSC is its largest shareholder', 'C', 'ura_ut', '31 Oct 2025'],
        ['Earlier tender', 'Closed 19 Jun 2024 with no bids, when long-stay serviced apartments were required; relaunched 24 Jun 2025 without that requirement', 'C', 'ura_ut24', 'Jun 2025'],
        ['Use', 'Homes with shops on the 1st storey; a childcare centre of at least 1,000 m² GFA', 'C', 'ura_ut_site', 'Jun 2025'],
        ['Homes', '596 (Wee Hur); URA estimated about 595', 'R', 'weehur_ut', '14 Aug 2026'],
        ['Tenure', '99 years', 'C', 'ura_ut', 'Oct 2025'], ['Launch', 'First half of 2027 (Wee Hur)', 'R', 'weehur_ut', '14 Aug 2026'],
        ['Completion', 'First half of 2031 (Wee Hur, subject to execution)', 'R', 'weehur_ut', '14 Aug 2026'],
        ['Price list, unit mix, name', 'Not available yet', 'C', 'ura_ut', '10 Dec 2026']],
 faq_extra=[['Is the Upper Thomson Road Parcel A condo a good investment?', None], ['How does it compare with Springleaf Residence?', 'Springleaf Residence, next door, launched at $2,175 psf in August 2025 and sold 870 of 941 homes that weekend (GuocoLand). This site paid more for its land ($1,062 against $905 psf ppr), so expect it to launch higher.']],
 src_extra={'springleaf': ['GuocoLand, Springleaf Residence 870 of 941 sold at $2,175 psf, Aug 2025 (as set out in our Springleaf Residence file)', '/condo-analysis/springleaf-residence/'],
            'lentorgardens': ['Lentor Gardens Residences launch at $2,350 psf, Jul 2026 (our Lentor Gardens Residences file)', '/condo-analysis/lentor-gardens-residences/'],
            'caveats': ['URA private residential transactions (caveats), Nov 2025 to Oct 2026', '/condo-analysis/upper-thomson-road-parcel-a/#near'],
            'lta_tel': ['LTA, Thomson-East Coast Line', 'https://www.lta.gov.sg/content/ltagov/en/upcoming_projects/rail_expansion/thomson_east_coast_line.html'],
            'mp': ['URA, Master Plan 2025 gazetted, 1 Dec 2025', 'https://www.ura.gov.sg/Corporate/Media-Room/Media-Releases/pr25-64'],
            'ura_ut': ['URA, tender award for Upper Thomson Road (Parcel A), 31 Oct 2025', 'https://www.ura.gov.sg/corporate/media-room/media-releases/pr25-56'],
            'ura_ut_bids': ['URA, tender closing for Upper Thomson Road (Parcel A), Annex A with all bids, 23 Oct 2025', 'https://www.ura.gov.sg/news/media/pr25-54/'],
            'ura_ut24': ['URA, tender closing for Upper Thomson Road (Parcel A) and River Valley Green (Parcel A), Jun 2024', 'https://www.ura.gov.sg/Corporate/Media-Room/Media-Releases/pr24-30'],
            'ura_ut_site': ['URA, release of the Upper Thomson Road (Parcel A) site, Annex A (childcare centre, serviced apartments not mandated), Jun 2025', 'https://www.ura.gov.sg/Corporate/Media-Room/Media-Releases/pr25-31'],
            'weehur_ut': ['Wee Hur 1H2026 results (SGX, 14 Aug 2026), as summarised by Growbeansprout and Quartr: 596 units, launch 1H 2027, completion 1H 2031', 'https://growbeansprout.com/wee-hur-1h26-dividend'],
            'lta_rts': ['LTA, RTS Link passenger service targeted for Feb 2027, Oct 2026', 'https://www.lta.gov.sg/content/ltagov/en/newsroom/2026/10/news-releases/grantors-informed-rts-link-service-targeted-feb-2027.html'],
            'springleaf_ura': ['URA caveats, Springleaf Residence developer sales by size (2-bed 527-646 sq ft, 3-bed 786-1,259, 4-bed 1,227), to Nov 2026', 'https://eservice.ura.gov.sg/property-market-information/pmiResidentialTransactionSearch'],
            'thomsonreserve': ['Our Thomson Reserve file (1,143 of 1,268 sold at $2,900 psf, developers, Oct 2026)', '/condo-analysis/thomson-reserve/'],
            'edgeprop_ut': ['EdgeProp, Wee Hur leads five-way tussle for Upper Thomson site at $1,062 psf ppr, Oct 2025', 'https://www.edgeprop.sg/property-news/wee-hur-holdings-leads-five-way-tussle-upper-thomson-gls-site-bid-1062-psf-ppr'],
            'sizes_lcr': SIZES_LCR, **COMPLETED},
 chart_comps=['Jadescape', 'AMO Residence', 'Lentor Modern'], confidence='Low',
)
P['lentor-signature'] = dict(
 name='Lentor Signature', land=1278, land_src='URA tender: $657.1M, about $1,278 psf ppr, 5 bids', build=380, build_lab='E', build_src='arcadis',
 build_note='No developer cost published. Arcadis 2022 put above-average condos at S$2,550 to 3,350 per sq m of construction area (about $237 to $311 psf); allowing for construction area above floor area and cost rises since 2022 gives about $380 psf of floor area.',
 route1=[('Lentor Gardens Residences launch average (Lentor estate)', 2350, '2026Q3', 'lentorgardens'), ('Springleaf Residence launch average (one stop away)', 2175, '2025Q3', 'springleaf')],
 route2=('Lentor Modern', 2387, 'Integrated with Lentor MRT and a mall, completed 2025. 2026 average from URA caveats.', 0.0, (0.0, 0.03), 'Lentor Modern is only about a year old and sits directly on the MRT, so a new lease adds little: 0% to 3%.'),
 route2_src='lentormodern',
 expected=(2600, 2800), exp_word='tested', expected_note='No analyst estimate we could verify (a reported Knight Frank "average above $2,700" could not be confirmed). We test $2,600 to $2,800, where its $1,278 psf ppr land cost points.',
 sizes={'3-bed': 950, '4-bed': 1250}, sizes_src='sizes_lcr', sizes_note='All homes are reported to be 3- and 4-bedroom units. Sizes follow Lentor Central Residences nearby (3-bed from 915 sq ft, 4-bed from 1,184 sq ft; Stacked Homes).',
 comps=['Jadescape', 'AMO Residence', 'Lentor Modern'], bull_add=0.0,
 bull_why='No new Confirmed catalyst: Lentor MRT has been open since 2021 and the estate is already planned, so the bull case equals the base case.',
 years=5, top_month=48, buy_year=2027, timeline="Buy at the reported mid-February 2027 preview. No completion date is published; we assume TOP around 2031. Seller's Stamp Duty applies for 4 years, so we test a sale in 2032 (5 years), and also 6 years.",
 towns=['Ang Mo Kio', 'Bishan', 'Yishun'],
 who='Most buyers at resale will be HDB upgraders from Ang Mo Kio, Bishan and Yishun, and families with children at schools along the Thomson-East Coast Line.',
 district=[['10-year price trend', 'URA non-landed index about 4.7% a year islandwide. Lentor Modern grew about 3.1% a year from its 2022 launch to 2026; AMO Residence about 4.5%.', 'C', 'ppi'],
           ['New vs older resale gap', 'Tested $2,600 to $2,800 psf against Lentor Modern (completed 2025, on the MRT) at about $2,387: 9% to 17% more.', 'C', 'lentormodern'],
           ['Volume and liquidity', '31 resale condos within 3 km and 8 within 1 km, mostly 1980s and 1990s condos. How fast units sell: Not available yet.', 'C', 'caveats'],
           ['Rents', 'Gross yields: Not available yet for the new Lentor projects. URA: suburban rents rose 3.1% in Q3 2026.', 'C', 'ura'],
           ['Supply risk', 'Lentor is a new private estate: Lentor Modern (605 homes) is complete, Lentor Gardens Residences (499) completes about 2029, and this site adds about 555 more, competing for the same buyers at the exit.', 'C', 'lentorgardens']],
 district_summary='Lentor is a brand-new private estate on the Thomson-East Coast Line, built out in a few years, so every project sells into competition from its neighbours.',
 district_line='This district is in a supply-heavy phase: several Lentor projects complete within a few years of each other, and this one paid the highest land price of them.',
 plan=[['Lentor MRT (Thomson-East Coast Line)', 'About 490 m', 'Open since 2021', 'Already in prices', 'Confirmed', 'lta_tel'],
       ['Lentor estate: new private homes around the MRT', 'Around the site', 'Completing through about 2030', 'Amenities fill in; also heavy competing supply', 'Confirmed', 'lentorgardens'],
       ['Master Plan 2025 (gazetted 1 Dec 2025)', 'Islandwide', 'In force', 'Sets the estate\'s land use', 'Confirmed', 'mp']],
 plan_line='No major transformation beyond the Lentor estate itself is planned near this site. The estate brings amenities and competing supply together.',
 score=[['Location', 6, 'A new private estate on the Thomson-East Coast Line, with Lentor Modern\'s mall nearby; few older amenities yet.'], ['Entry price', None, 'entry'], ['Exit plan', None, 'exit'],
        ['Nearby food', 6, 'Lentor Modern\'s mall and supermarket about 500 m away. Hawker centres within a 10-minute walk: Not checked yet.'],
        ['MRT proximity', 7, 'Lentor MRT about 490 m away (straight line): about a 6-minute walk.']],
 pros=['Family-sized 3- and 4-bedroom homes only', 'Lentor MRT about 490 m away', 'GuocoLand and Hong Leong have built most of the Lentor estate', 'Lentor Modern\'s mall nearby'],
 cons=['Highest land rate in Lentor ($1,278 psf ppr)', 'Several Lentor projects compete at the exit', 'Large family-size quanta narrow the resale pool', 'No verified analyst price estimate yet'],
 compare=[['Lentor Gardens Residences', '$2,350', 'Jul 2026', 'Lentor estate', 'Not tested'], ['Lentor Modern', '$2,125 at launch', 'Sep 2022', 'Integrated, Lentor MRT', 'Grew about 3.1% a year to 2026']],
 facts=[['Land price', '$657.1M, about $1,278 psf ppr', 'C', 'lentorsig', '3 Mar 2026'], ['Bids', '5', 'C', 'lentorsig', '3 Mar 2026'], ['Homes', 'About 553 to 562, all 3- and 4-bedroom (reported)', 'R', 'lentorsig', 'Mar 2026'],
        ['Tenure', '99 years', 'C', 'lentorsig', 'Mar 2026'], ['Launch', 'Preview reported for mid-February 2027', 'R', 'lentorsig', '2026'], ['Price list', 'Not available yet', 'C', 'lentorsig', '25 Nov 2026']],
 faq_extra=[['Is Lentor Signature a good investment?', None], ['How does it compare with Lentor Gardens Residences?', 'Lentor Gardens Residences launched at $2,350 psf in July 2026 on land that cost $920 psf ppr. Lentor Signature paid $1,278, so it is likely to launch well above that.']],
 src_extra={'springleaf': ['GuocoLand, Springleaf Residence 870 of 941 sold at $2,175 psf, Aug 2025 (our Springleaf Residence file)', '/condo-analysis/springleaf-residence/'],
            'lentorgardens': ['Lentor Gardens Residences launch at $2,350 psf, Jul 2026 (our Lentor Gardens Residences file)', '/condo-analysis/lentor-gardens-residences/'],
            'caveats': ['URA private residential transactions (caveats), Nov 2025 to Oct 2026', '/condo-analysis/lentor-central-gls-4th-site/#near'],
            'lta_tel': ['LTA, Thomson-East Coast Line', 'https://www.lta.gov.sg/content/ltagov/en/upcoming_projects/rail_expansion/thomson_east_coast_line.html'],
            'mp': ['URA, Master Plan 2025 gazetted, 1 Dec 2025', 'https://www.ura.gov.sg/Corporate/Media-Room/Media-Releases/pr25-64'],
            'lentorsig': ['Our Lentor Signature project page (URA tender result and sources)', '/project/lentor-central-gls-4th-site/'],
            'sizes_lcr': SIZES_LCR, **COMPLETED},
 chart_comps=['Lentor Modern', 'AMO Residence', 'Jadescape'], confidence='Low',
)
P['bedok-rise-site'] = dict(
 name='Bedok Rise site', land=1330, land_src='URA tender: $464.8M, about $1,330 psf ppr, 10 bids (awarded to Bellis Residential Pte. Ltd.)', build=380, build_lab='E', build_src='arcadis',
 build_note='No developer cost published. Arcadis 2022 put above-average condos at S$2,550 to 3,350 per sq m of construction area (about $237 to $311 psf); allowing for construction area above floor area and cost rises since 2022 gives about $380 psf of floor area.',
 route1=[('Vela Bay launch average (Bayshore, about 1.4 km)', 2886, '2026Q2', 'vela')],
 route2=('Grandeur Park Residences', 2034, 'Next to Tanah Merah MRT, completed 2020, about 420 m away. URA median, 36 resales in the past 12 months.', 0.0, (0.15, 0.20), 'About 9 more years of lease and a brand-new building against a 6-year-old condo.'),
 route2_src='caveats',
 expected=(2600, 2800), exp_word='tested', expected_note="No reputable analyst estimate found (a $2,300 to $2,700 range circulates only on listing sites). We test $2,600 to $2,800: Vela Bay's launch price was about 2.08 times its land cost, which points to about $2,770 here.",
 sizes={'2-bed': 650, '3-bed': 958, '4-bed': 1275}, sizes_src='vela_sizes', sizes_note='No unit mix released. Sizes borrowed from Vela Bay in the same district (developer-published sizes).',
 comps=['Bedok Residences', 'Waterfront Isle', 'Archipelago', 'Urban Vista', 'Parc Esta'], bull_add=0.0,
 bull_why='No new Confirmed catalyst near the site: Tanah Merah MRT is long open, and Bayshore\'s new station opens before you buy, so the bull case equals the base case.',
 years=5, top_month=48, buy_year=2027, timeline="Buy at an estimated 2027 launch (some material says the second half). No completion date is published; we assume TOP around 2031. Seller's Stamp Duty applies for 4 years, so we test a sale in 2032 (5 years), and also 6 years.",
 towns=['Bedok', 'Tampines'],
 who='Most buyers at resale will be HDB upgraders from Bedok and Tampines, and East Coast families; Tanah Merah MRT is one stop from Expo for the airport line.',
 district=[['10-year price trend', 'URA non-landed index about 4.7% a year islandwide. Bedok-area condos grew 2.0% to 4.0% a year from their 2011–2013 launches to 2026; Urban Vista, at Tanah Merah MRT, about 0.3%.', 'C', 'mall'],
           ['New vs older resale gap', 'Tested $2,600 to $2,800 psf against Grandeur Park Residences (completed 2020) at $2,034 and The Glades (2016) at $1,735 within 450 m: 28% to 61% more.', 'C', 'caveats'],
           ['Volume and liquidity', '78 resale condos within 3 km and 19 within 1 km: a deep resale market. How fast units sell: Not available yet.', 'C', 'caveats'],
           ['Rents', 'Gross yields: Bedok Residences 3.0%, Archipelago 2.7%, Parc Esta 2.9% (our study). URA: suburban rents rose 3.1% in Q3 2026.', 'C', 'ura'],
           ['Supply risk', 'Heavy within 2 km: Bayshore Drive (about 1,280 homes, 1.4 km), Vela Bay (515) and the New Upper Changi Road site (about 1,010 homes, about 2 km), on top of about 3,000 private homes planned in Bayshore.', 'C', 'edgeprop_nuc']],
 district_summary='Tanah Merah is a mature, liquid condo market by the MRT, but a wave of new supply in Bayshore and along New Upper Changi Road is coming.',
 district_line='This district is mature but entering a supply-heavy phase: about 2,800 new private homes are planned within 2 km, completing around the same years.',
 plan=[['Tanah Merah MRT (East-West Line)', 'About 130 m', 'Open', 'One stop to Expo for the Changi Airport line; already in prices', 'Confirmed', None],
       ['Bayshore precinct: about 10,000 homes, about 3,000 private, with a new MRT station and mall', 'About 1.4 km', 'Over the next decade', 'More amenities nearby, and more competing supply', 'Planned', 'era_b'],
       ['New Upper Changi Road site: about 1,010 homes', 'About 2 km', 'Awarded Sep 2026', 'Competing supply', 'Confirmed', 'edgeprop_nuc']],
 plan_line='No major transformation is planned within walking distance; the nearby plans add supply as much as amenities. Any growth has to come from the project and the wider market.',
 score=[['Location', 7, 'Mature Tanah Merah by the MRT, with East Coast Park, Changi Airport and schools nearby; deep resale market (78 condos within 3 km).'], ['Entry price', None, 'entry'], ['Exit plan', None, 'exit'],
        ['Nearby food', 6, 'Shops and food around Tanah Merah MRT and Bedok; hawker centres within a 10-minute walk: Not checked yet.'],
        ['MRT proximity', 9, 'Tanah Merah MRT about 130 m away (straight line): about a 2-minute walk.']],
 pros=['Tanah Merah MRT about 130 m away', 'Mature area with a deep resale market', 'Strong tender: 10 bids', 'Small project (about 380 homes)'],
 cons=['Record land price for the area ($1,330 psf ppr)', 'About 2,800 new private homes planned within 2 km', 'Urban Vista, at the same MRT, barely grew after launch', 'No verified analyst price estimate'],
 compare=[['Vela Bay', '$2,886', 'Apr 2026', 'Bayshore MRT', 'Not tested'], ['Grandeur Park Residences', 'about $2,034 resale', 'Completed 2020', 'Tanah Merah MRT', 'Not tested'], ['Urban Vista', '$1,494 at launch', 'Mar 2013', 'Tanah Merah MRT', 'Fell slightly to TOP+1']],
 facts=[['Land price', '$464.8M, about $1,330 psf ppr', 'C', 'ura_br', 'Nov 2025'], ['Bids', '10', 'C', 'edgeprop_br', '27 Nov 2025'], ['Homes', 'About 380 (URA estimate)', 'C', 'ura_br', '2025'],
        ['Buyer', 'Bellis Residential Pte. Ltd. (URA award); EdgeProp names Allgreen Properties as the bidder', 'C', 'ura_br', '2025'], ['Launch', 'Not announced; estimates range from Q1 to 2H 2027', 'R', 'edgeprop_br', '2026'], ['Price list, unit mix', 'Not available yet', 'C', 'ura_br', '25 Nov 2026']],
 faq_extra=[['Is the Bedok Rise condo a good investment?', None], ['How does it compare with Vela Bay?', 'Vela Bay launched at $2,886 psf in April 2026 next to East Coast Park and Bayshore MRT. Bedok Rise paid a similar land price ($1,330 against $1,388 psf ppr) for a smaller site next to Tanah Merah MRT, without the sea views.']],
 src_extra={'vela': ['EdgeProp, Vela Bay sells 72% on launch day at $2,886 psf, Apr 2026', 'https://www.edgeprop.sg/property-news/vela-bay-sells-72-launch-day-average-2886-psf'],
            'vela_sizes': ['Vela Bay unit sizes, as listed on our Vela Bay file', '/condo-analysis/vela-bay/'],
            'caveats': ['URA private residential transactions (caveats), Nov 2025 to Oct 2026', '/condo-analysis/bedok-rise-gls/#near'],
            'era_b': ['ERA, Bayshore Drive GLS site analysis, Jul 2026', 'https://www.era.com.sg/research-articles/bayshore-drive-government-land-sale-gls-site-analysis'],
            'edgeprop_nuc': ['EdgeProp, UOL-CapitaLand-SingLand tops New Upper Changi Road site at $1,537 psf ppr', 'https://edgeprop.sg/property-news/uol-capitaland-singland-jv-tops-four-bids-new-upper-changi-road-gls-site-1537-psf-ppr'],
            'ura_br': ['URA, tender award for Bedok Rise', 'https://www.ura.gov.sg/corporate/media-room/media-releases/pr25-66'],
            'edgeprop_br': ['EdgeProp, Allgreen tops ten bids for Bedok Rise at $1,330 psf ppr', 'https://www.edgeprop.sg/property-news/allgreen-tops-ten-bids-bedok-rise-gls-site-1330-psf-ppr']},
 chart_comps=['Urban Vista', 'Bedok Residences', 'Parc Esta'], confidence='Low',
)

if __name__ == '__main__':
    out = {pid: build(pid, c) for pid, c in P.items()}
    print(json.dumps(out, ensure_ascii=False, separators=(',', ':')))


def _ut_view(o):
    """Jack Leow's view from his Upper Thomson Parcel A video (10 Dec 2026). The buy-at and walk-away prices stay the standard's."""
    o['asOf'] = '10 Dec 2026'   # content last changed 10 Dec 2026 (other analyses keep the global AS_OF)
    o['strip'][0][1] = 'Wait for the price list'
    o['verdict']['line'] = ('Wait for the price list. The land price points to a launch around $2,300 psf or more, above the walk-away line, so at launch the most likely answer is walk away. '
                            + o['verdict']['line'] + ' If you missed Springleaf Residence, do not chase the next launch at $100k or more extra.')
    for r in o['comps']:   # launch competitors are priced from the developer's average for its main 3-bed layout (like for like by size)
        if r[13] == 'launch average': r[13] = '3-bed layout launch average'
    i = [r[0] for r in o['priceA']].index('Likely launch, from cost')
    o['priceA'].insert(i, ['Lowest likely launch', 'about $2,185 to $2,280 psf', 'E', None,
                           'Break-even plus a 15% to 20% margin, the low end of what developers aim for: roughly the lowest price they would want to launch at. '
                           'Launches since 2023 averaged 27%, which points higher (next row).'])
    o['priceDecide'] += (' Launch competitors are priced from the developer\'s average for their main 3-bed layout, so Springleaf Residence shows $2,195 '
                         '(its launch average across all units was $2,175) and Lentor Gardens Residences $2,317 ($2,350 across all units). Lentor Gardens is '
                         '2,105 m away, just outside the 2 km limit for launches, so it is shown but not counted. '
                         'Cross-checks (Jack Leow, 10 Dec 2026). Land anchor next door: Springleaf Residence paid $905 psf ppr for its land and launched at '
                         '$2,175 psf; this site paid $157 more, which with prices moving on since 2025 points to about $2,330 to $2,400. Lentor anchor: '
                         'Lentor Gardens Residences paid $920 and launched at $2,350 in July 2026; $142 more points to about $2,450 to $2,500, a ceiling '
                         'because a land-cost gap never carries over one for one between two estates. The land maths says the developer will want '
                         'about $2,300 or more; what it is worth to a buyer is $2,130 to $2,240. That gap is the whole story.')
    o['points'].insert(2, ['🏢', 'Springleaf Residence next door, like for like', 'bad',
                           'Springleaf buyers paid an average of $2,176 psf for a 2-bed, $2,178 for a 3-bed and $2,163 for a 4-bed (URA caveats, 340, 379 and 138 '
                           'sales); typical cheques were about $1.37M, $1.93M and $2.64M. At the expected $2,299 psf a 950 sq ft 3-bed here is about $2.18M: '
                           'about $115k more than the same size at Springleaf, and about $250k more than the typical Springleaf 3-bed. At the $2,240 walk-away '
                           'price the like-for-like gap drops to about $60k, but the cheque is still about $200k more. Springleaf has no 2-bed this big '
                           '(its largest is 646 sq ft), so the 2-bed comparison is hypothetical.'])
    yl = 'about 1.9% to 2.4% gross'
    rent_txt = ("A 950 sq ft 3-bed here should rent for roughly $3,500 to $4,450 a month: about $3,500 at the competitors' median $3.68 psf a month "
                "(URA rental contracts), up to $4,450, the median 3-bed rent at The Estuary, whose 3-beds are larger. At $2.18M that is about 1.9% to 2.4% gross, "
                "below the 2.5% the CPF Ordinary Account pays.")
    for r in o['checks']:
        if r[0] == 'Rental yield at this price': r[1], r[2] = yl, rent_txt
    for r in o['district']['rows']:
        if r[0] == 'Rents': r[1] = yl[0].upper() + yl[1:] + ' at this price. ' + rent_txt
    i = [r[1] for r in o['rec']].index('Walk away')
    o['rec'].insert(i + 1, ['⏸️', 'Wait', 'Wait for the price list. If the 3-bed is above $2,240 psf, walk away: there will be other launches. '
                                          'At or below $2,240 the like-for-like gap to Springleaf is about $60k, and it becomes a buy for own stay.'])
    o['rec'].append(['🛏️', '4-bed', 'Buy at or below $2,080 psf (about $2.60M), walk away above $2,180 (about $2.73M). At the expected price, skip the 4-beds.'])
    o['rec'].append(['⚖️', 'Compare like with like', 'Thomson Reserve sold 90% at $2,900 psf in October, but it is in the city fringe (RCR), a different market. '
                                                     'Compare this site with Springleaf and Lentor, not with Bright Hill.'])
    o['faq'].append(['Does Thomson Reserve at $2,900 psf make this site look cheap?',
                     'No. Thomson Reserve sold 1,143 of 1,268 homes at an average of $2,900 psf in October 2026 (developers), but it is in the city fringe (RCR, D20), '
                     'a different market. The right comparisons are Springleaf Residence next door ($2,175 psf at launch) and Lentor Gardens Residences ($2,350).'])
    o['faq'].append(['Who is the developer and when will it be completed?',
                     'Wee Hur Property and GSC Holdings won the site at $1,062 psf ppr in October 2025 (URA). Wee Hur plans 596 homes with shops and a childcare centre on the '
                     'ground floor, a sales launch in the first half of 2027 and completion in the first half of 2031 (1H2026 results, 14 Aug 2026).'])
    return o

POST2 = {'upper-thomson-road-parcel-a': _ut_view}
