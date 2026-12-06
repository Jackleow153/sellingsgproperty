# ANALYSIS-STANDARD.md — sellingsgproperty.com condo analysis

> ## Amendment, 6 Dec 2026 (Jack): competitors capped at 2 km
> Replaces "widen to 2 km, then 3 km, only if fewer than 3 qualify" in rules 2 and 9. Fill within 1 km until 3 qualify; if fewer, widen to 2 km and **stop once 2 qualify within 2 km**; widen to 3 km only if fewer than 2 qualify within 2 km. Reason: condos 2 to 3 km away, often far from an MRT, were outweighing the closest evidence (Chencharu Central Residences: Skies Miltonia and The Miltonia Residences, about $1,950 psf as a new launch, against The Estuary and North Park Residences at $2,209 and $2,542). Tested on all 69 analyses with the same data before publishing: competitor sets changed in 3 (Chencharu Central Residences, Lentor Signature, Lentor Gardens Residences), four verdicts moved (Chencharu, Lentor Signature, Tanjong Rhu Road site, The Sen), and the rest moved by about $10 to $40 psf because the age premium is refitted.
> The integration premium stays at +10%: measured on launches selling now against the same age-premium fit, integrated launches priced about 5% above non-integrated ones (Parktown Residence +12%, Pinery Residences +4.5%, Lucerne Grand -2%; three launches, thin), so the evidence does not support 15% to 20%. Re-measure when more integrated launches sell.
>
> ## Amendment, 25 Nov 2026 (Jack): overrides every mention below of the 5% test, the 5% ceiling, the 5% path and medians
> 1. **No 5% test.** Show the **potential gain**: total % made (and % a year) after Buyer's Stamp Duty, about $6,000 legal and a 2% + GST selling fee, at the buy-at, expected and walk-away prices, in bear / base / bull cases. The hero strip's fourth tile is "Potential gain".
> 2. **Competitors:** closest first, **within 1 km**; widen to 2 km, then 3 km, only if fewer than 3 qualify. Same tenure (99-year with 99-year, freehold with freehold), similar size (0.4x to 2.5x the homes), completed 2011 or later or launched in the past 24 months where possible; no ECs.
> 3. **Harmonised areas:** a competitor launched before June 2023 measured its area under the old rules (including AC ledges): **add 5%** to its psf and say so in the table.
> 4. **Buy at or below** = the plain average (never the median) of the competitors' new-launch equivalents: resale psf +5% (old area rules) + the regional new-launch premium (26 Nov 2026: the average premium that launches selling now in the same region, OCR / RCR / CCR, carry over their own closest resale, leaving the condo itself out; ECs use the OCR figure; this replaced the flat 15%) +10% if this project is integrated and the competitor is not; recent launches are moved to today with URA's non-landed index instead of the new-launch premium. **Walk away above** = buy-at + 5%. Show the developer's floor price as a check.
> 5. **Growth:** base = the average (not the median) of the competitors' URA 3-bed yearly price change over 4 years, counting only records with at least 10 resales in the past 12 months. If fewer than 2 competitors qualify, add the nearest suitable same-tenure condos within 2 km (then further); if none, use URA's non-landed index (4.7% a year, 2016–2026) and say so. Bear = half (1.5x the fall if the base is negative); bull adds a premium only for a Confirmed catalyst.
> 6. **Verdict:** Buy if the expected price is at or below buy-at; "Buy only below [walk-away]" if between; "Walk away above [walk-away]" if above; Walk away for a unit type whose resale quantum needs over 1.8x the median household income.
> 7. **Executive condos:** compare only with ECs (resale ECs and EC launches), same rules and the same new-launch premium as private condos in the OCR (rules 4 and 21). The sale is after the 5-year minimum occupation period (10 years for EC sites whose tender closed on or after 8 May 2026), so no Seller's Stamp Duty. Show launch affordability under the 30% mortgage servicing ratio and the $16,000 income ceiling, and resale affordability under the 55% TDSR.
> 8. **Condos selling now:** test the developer's current average psf (not an estimate). Buy today; sale at the later of 4 years (Seller's Stamp Duty) or a year after TOP (ECs: 5 years after TOP). Sizes from the developer's unit list. Competitors exclude the project itself.
> 9. **Selection order:** fill from within 1 km first (similar size and completed 2011+ first, then any completed 2000+), and only then widen to 2 km and 3 km.
> 10. **Near-twins (26 Nov 2026):** up to two condos within 1.5 km with a similar number of homes (half to double) and completed in 2016 or later are always competitors (e.g. Jadescape for Thomson Reserve), before the within-1 km fill.
> 11. **Latest transactions:** competitor prices use URA resale caveats for the last 6 months when there are 5 or more, otherwise the last 12 months (median psf per condo). Every page shows, per competitor, the 6- and 12-month psf and counts, the 6-month range, the 3-bed psf and price, the latest month, and the $ psf and % gap to this project's price.
> 12. **Land bids nearby:** list every land site within 2 km (land psf ppr, date, status, estimated cost floor, launch or expected price). Say when a newer nearby bid is well above this site's land cost (e.g. Lorong Puntong $1,612 vs Thomson Reserve $1,178) and what the next launch needs to charge. A price at or below that next launch's cost floor adds 1 to the entry score.
> 13. **Master Plan and rail:** an existing station within 1 km that gains a Confirmed new line (Cross Island Line, Jurong Region Line) or a Confirmed new station next to the site adds 1 point a year to the bull case. Precinct plans (Jurong Lake District, Greater Southern Waterfront) are shown as Planned and add nothing.
> 14. **Other checks on every page:** premium over the closest resale against the average premium of launches selling now (overall and by region); gross rental yield at this price from the competitors' URA rental contracts (last 4 quarters); new supply within 2 km; sales pace for condos selling now; price-to-land-cost multiple.
> 15. **Data refresh:** run `node scripts/ura-comps.cjs` (URA key needed) before `python3 scripts/analysis/projects_v2.py`; it writes data/comp-tx.json.
> 16. **Future buyers (26 Nov 2026, replaces the 1.8x-median-income rule; no unit type is skipped on income alone):** classify the area (own-stay family / mixed / rental and investment) from rental contracts per home within 1 km against the islandwide rate, landed sales within 1.5 km in 5 years, distance to the nearest office hub and primary schools within 1 km. Own-stay areas: 3- and 4-bedders are the most wanted sizes (Thomson Reserve's sold out at launch; its 2-bedders were slowest), 2-bedders are investor or small-family sizes, and a 3-bed under about 1,000 sq ft is flagged as compact (Jack: most own-stay buyers now want 1,000 sq ft or more). Rental areas: 1- and 2-bedders lead. For each unit type, test in today's money who can fund the 25% down payment and stamp duty: HDB 5-room and 4-room upgraders from the source towns (median resale price minus an illustrative $150k loan; within 85% = with some savings), landed owners right-sizing (100+ landed sales within 1.5 km in 5 years), condo owners nearby (a nearby 3-bed's resale value minus an illustrative 40% owed; 30+ resales a year within 1 km), and investors for 1–2 bedders. Show the income the loan needs against SingStat's 2025 averages by home type (excluding employer CPF), HDB flats reaching MOP by the sale year in the source towns, and the 20% ABSD-upfront rule for upgraders who buy before selling. Resale pool: wide / good / narrow / very thin; only a very thin pool turns a unit into 'own stay only'.
> 17. **Like for like by unit size (26 Nov 2026):** never compare a unit with a competitor's all-sizes median. For each unit type, use each competitor's average psf (not the median) of resales within about 15% of that size (25% if too few), from the last 6 months if there are 3 or more, otherwise 12 or 24 months. Each unit type gets its own buy-at and walk-away. This project's price by unit type: the developer's caveats by layout where published, else its launch 'from' prices, else the competitors' own price-by-size pattern. The regional new-launch premium is measured the same size-matched way. Example: Jadescape's 3-bed-size resales averaged $2,600 psf in the last 6 months, against $2,291 for all sizes.
> 18. **Break-even and likely launch, not 'cost floor' (26 Nov 2026):** a land site's cost is shown as the developer's break-even using EdgeProp's method (1.357 x land psf ppr + $459 psf; matches all EdgeProp break-evens in our data) and is never put on the price gauge as if it were a launch price. The likely launch of a nearby land site is the analysts' published estimate where there is one (e.g. Lorong Puntong $3,000 to $3,100, Stacked Homes), otherwise break-even plus the average margin launches since 2023 priced above theirs (27%, range 15% to 42%). The gauge groups launch prices, resale prices, our new-launch prices and cost separately.
> 19. **Floor plans compared (26 Nov 2026):** for each bedroom type, show this project's main layout (if released) against the competitors' main layouts from data/floorplans.json: score out of 10 (same rules for every plan), shape, dumbbell, kitchen (closable, window), corridor, storage (store, household shelter, utility), efficiency (area not taken by AC ledges, planters, bay windows and corridors), balcony share, and the same-size price and quantum. Note which plans follow the 2023 rules (AC ledges excluded from the area).
> 20. **Supply and land prices: should you worry? (26 Nov 2026):** every analysis answers five buyer concerns with a Low / Moderate / High rating: (1) too many new condos nearby: other new homes within 2 km launching within about 30 months (they complete within about 2 years of each other), against condo resales within 2 km and our islandwide test of 79 condos completed 2016 to 2022 (middle ring 6 to 11 km from the CBD: 1.9% a year with heavy nearby completions vs 3.6% without; outer suburbs and the city: no clear drag); (2) a dearer land bid: this site's land and break-even against the earlier nearby site, and this price against that launch after the market's move since (URA index), plus our test of 16 launches since 2023 (prices rose about dollar for dollar with break-even, margins shrank from 31% to 22% on land of $1,200 psf ppr or more); (3) price cuts later: the developers' 5-year ABSD clock and sales so far; (4) waiting for the next launch: its likely price; (5) islandwide supply: URA pipeline by completion year. Show the new projects within 2 km and the land-price ladder including this project.
> 21. **Common-sense review (26 Nov 2026)**, after One Chuan Grove's 4-bed walk-away came out at $2,550 psf against $2,900 for its 3-bed: (a) every unit type is judged against the same competitors: where a competitor has too few resales of a size, that size is estimated from its own nearest size (never let a competitor count for one unit type only; Cardiff Residence, an older boutique at about $1,300 psf, had counted only for the 4-bed); (b) skip boutiques with under a quarter of this project's homes unless nothing else is within 3 km, prefer condos completed 2005 or later, and match leaseholds only with leases of 90 years or more (The Hillford's 60-year lease is not a match); (c) the new-launch premium rises with each competitor's age (replaces one premium per region in rule 4): fitted on launches selling now against their own resale competitors, one level per region (OCR / RCR / CCR; ECs use OCR) and one slope of about 2.6 points per year of age, leaving this condo out and refitting without pairs more than 2 standard deviations away, ages capped at 20 years; tested leaving each launch out, launch prices sit within about 1% of it on average and typically 8% either side; (d) a launch within 2 km from the last 24 months counts for half of the buy-at, the resale competitors for the other half; (e) a project without its own prices by layout follows the developers' caveats of launches selling now for price by unit size (psf changes little with size), not the competitors' resale curve; (f) growth base case kept between 0% and the URA non-landed index's 10-year pace (4.7% a year); where the competitors fell, the bear case keeps their fall.
> 22. **Every condo gets the full analysis (26 Nov 2026):** (a) selling-now condos at any sales level, including those 95% sold or more, use the selling-now rules; (b) post-launch condos are tested on their launch average; for sold-out ones the verdict reads as a launch-price check (fair value / near the limit / high) with the walk-away price as the most to pay for a sub-sale or resale; an EC cannot be sold on before completion and is resold only after its 5-year minimum occupation period; (c) completed condos use resale mode: the price tested is the condo's own average resale psf for each unit size (URA, last 6 to 24 months); only resale competitors count, each converted to a condo of this one's age with the same age pattern as the new-launch premium; hold 4 years (Seller's Stamp Duty); the year-by-year profit section stays on the page; condos with no resales yet in URA's data (AMO Residence, Lentor Modern) keep their deep dive; (d) EC cap: EC launch prices are held down by the $16,000 income ceiling and the 30% mortgage limit, so an EC's buy-at is capped at the highest EC launch of the past 24 months moved to today, plus 5%.


Mandatory for every condo analysis page (new launch or resale). Read it before writing or updating any analysis.

**The one rule:** facts are the evidence, not the product. Every page must reach a clear, opinionated conclusion and show the reasoning that got there, the way a top advisor would talk to a client they respect. Plain words. Explain every technical term the first time it appears (e.g. "psf ppr = land price per square foot of buildable floor area").

---

## 1. The verdict (top of the page, always)

Pick ONE verdict per unit type. A 2-bed and a 4-bed in the same project can deserve different answers.

| Verdict | When to use it |
|---|---|
| **Buy** | At the expected price, the base case clears 5% a year net (section 3), and the scorecard is 7.5 or more. |
| **Buy only below $X psf** | Good project, but the price is the problem. Name the number. |
| **Own-stay only** | Good to live in, but the maths won't deliver 5% a year. Say who it suits. |
| **Walk away** | Base case below about 3% a year net, or a structural flaw (exit buyers can't afford it, heavy competing supply at exit, poor layout efficiency, etc.). |

The verdict card must contain:
- the verdict in one sentence, with the number ("Buy the 3-bed only at or below $2,450 psf; walk away above $2,600 psf")
- the **3 reasons** that decide it (the strongest evidence, not a list of everything)
- **who it suits** and **who should skip it**
- **what would change my mind**: 2–3 specific triggers (e.g. "if the 3-bed launches above $2,600 psf", "if the CRL station date slips past 2032")

"It depends" is not a verdict. If the data is thin, still give the verdict, mark its confidence (High / Medium / Low) and say what data would raise it.

---

## 2. Buy-at and walk-away prices (even before prices are out)

Work out three numbers, show the working, then decide.

**A. Developer floor price** (the lowest the developer can realistically sell at)
- Land cost psf ppr + construction cost + finance, fees and marketing + a normal developer margin.
- Use the construction cost from a current Singapore cost report (e.g. Rider Levett Bucknall or Arcadis) and analysts' breakeven estimates where published. Label it Estimate.
- Below this price, a launch is unrealistic.

**B. Fair value today** (what the market pays for comparable new homes)
- Start from recent new launches and the newest resale condos nearby, then adjust for:
  - age and remaining lease
  - distance to the MRT (measured walking time)
  - whether it's an integrated development
  - project size, unit size and layout efficiency
- Show each adjustment as a line with its reasoning.

**C. The 5% ceiling** (the highest price at which the base case still earns 5% a year net)
- Work backwards from the base-case exit price (section 3).

**How to decide**
- **Buy-at price** = the lower of B and C.
- **Walk-away price** = the entry price at which the base-case net return drops to about 3% a year.
  - Around the cost of a mortgage, the investment stops paying for its own borrowing.
  - Never set it above B plus a justified premium.
- **If C is below A,** the developer will almost certainly price above the level that earns 5%. Say so plainly: "At any realistic launch price, this won't deliver 5% a year. Buy it only to live in."

State both prices in psf AND as quantum (total price) for each main unit type.

---

## 3. The 5% test (show the maths, every time)

**Timeline**
- From purchase at launch, to TOP (about 4–5 years), to the earliest sale without Seller's Stamp Duty.
- For homes bought on or after 4 July 2025, SSD applies for 4 years. Verify the current rules before each update.

**Costs included**
- Buyer's Stamp Duty
- legal fees
- selling agent fee + GST
- interest paid during progressive payments
- property tax and maintenance after TOP
- rental income, if rented

**Two returns, always shown side by side**
1. **Price return:** psf growth per year, net of buying and selling costs.
2. **Return on your cash:** annualised return on the cash and CPF actually put in, with the loan. Leverage magnifies both gains and losses; say so.

**The key fact to tell readers:** because of stamp duty and selling costs, a 5% net return needs roughly **6.1–6.3% a year in price growth**.

Worked example: 1,000 sq ft unit, BSD at current rates, 2% + GST selling fee, about $6k legal fees, no interest or rent.

| Entry psf | BSD | Exit psf needed after 5 yrs | Exit psf needed after 6 yrs |
|---|---|---|---|
| $2,300 | $84,600 | $3,118 | $3,274 |
| $2,400 | $89,600 | $3,255 | $3,418 |
| $2,500 | $94,600 | $3,392 | $3,562 |
| $2,600 | $99,600 | $3,529 | $3,706 |

Recalculate for the real project. Then ask the only question that matters: **will a 4–6-year-old condo here realistically trade at that psf?** Answer it with the evidence in sections 4–6.

**Scenarios**
- **Base case growth** = what comparable projects actually achieved (section 5). Not a guess, and not the developer's story.
- **Bear case** = about half the base case, or flat if supply is heavy.
- **Bull case** = base case plus a premium, ONLY for a catalyst that is Confirmed (section 7).

**Result:** Pass / Borderline / Fail, plus the entry price that would turn it into a Pass.

---

## 4. District deep dive

Give a summary first, then the detail.

**Price trend:** 10-year condo resale psf trend for the district and planning area (annualised). Also the gap between new-launch psf and 5–10-year-old resale psf. A wide gap means new buyers are paying a premium that has to be earned back.

**Volume and liquidity:** transactions per year, and how fast resale units sell.

**Rents:** rent trend and gross yield for comparable units.

**Supply risk:** units launching within about 2 km in the next 3 years, and units reaching TOP around the same exit year. These are your competition when you sell.

**Verdict line:** "This district is in a rising / maturing / oversupplied phase, because…"

---

## 5. Competitor performance (similar size, similar age)

- Pick **3–5 condos** with a similar number of units, a similar unit mix and similar MRT access, within about 2 km or in the same planning area.
- Add **1–2 "best analogs"** elsewhere, e.g. other integrated developments, for an integrated project.

| What to show for each | |
|---|---|
| Basics | launch year and launch psf, TOP year, units |
| Performance | resale psf today, annualised gain from launch to today, and from launch to TOP + 1 year |
| Track record | % of resale transactions that made a profit, typical holding period |
| Layout | efficiency (strata area vs usable area, wasted space) |

Then explain **what drove the winners and the losers**: entry price, MRT opening, supply, size, layout. Finally, the bottom line for our project: "Comparable projects made X% a year. To earn 5%, this project must beat them by Y, which is likely / unlikely because…"

Side-by-side floor plans of the subject project vs the 2–3 closest competitors, wherever plans are available.

---

## 6. Future buyers and affordability (the exit test)

**Who buys from you at TOP + 1–2 years?**
- HDB upgraders (which towns, and their MOP waves: flats reaching Minimum Occupation Period near the exit year)
- private-to-private movers, PRs, investors, families chasing schools

**The affordability check**
- Exit quantum = base-case exit psf × size, for each main unit type.
- Household income needed:
  - TDSR (Total Debt Servicing Ratio) 55%
  - MAS medium-term interest rate floor (verify current; it was 4%)
  - 75% loan, tenure per current rules
- Compare that income with the median household income of the likely buyer group.
- Typical upgrader capital = median 4-room / 5-room HDB resale price in the source towns − typical outstanding loan, plus CPF refund. Is it enough for the 25% down payment plus BSD?

**Conclusion:** what share of the natural buyer pool can afford your exit price. If the exit quantum outruns local upgraders, flag **exit risk** clearly.

---

## 7. URA Master Plan and transformation

- List every relevant plan within about 2 km, with distance, timeline and expected impact on value:
  - Master Plan 2019 (gazetted)
  - Draft Master Plan 2025
  - announced MRT lines and stations
  - regional and town centres, business parks, major malls, hospitals, schools
- **Label each:**
  - **Confirmed** (gazetted, or with a firm date)
  - **Planned** (in the Draft Master Plan, no date)
  - **Speculative** (talked about, not committed)
- Only Confirmed items may lift the base case. Planned items may go in the bull case.
- **If there is nothing significant, say so plainly:** "No major transformation is planned near this site. Any growth has to come from the project itself and the wider market."

---

## 8. Scorecard (supports the verdict, doesn't replace it)

Jack's five scores, each out of 10; overall = plain average.

| Score | 3/10 looks like | 7/10 looks like | 10/10 looks like |
|---|---|---|---|
| Location | Fringe area, few amenities, limited upgrade pool | Mature town, good amenities, solid upgrader pool | Town centre / regional hub, deep buyer pool, Confirmed catalyst |
| Entry price | Above fair value (2B) | At fair value | Clearly below fair value and near the developer floor |
| Exit plan | Exit quantum beyond the local buyer pool, heavy supply at exit | Affordable to most upgraders, moderate supply | Wide, affordable buyer pool and little competing supply |
| Nearby food | Mostly a drive away | Hawker centre / food court within about 10 min walk | Hawker + mall food options within about 5 min walk |
| MRT proximity | > 12 min walk | 6–9 min walk | Directly connected / ≤ 3 min walk |

- Any score of 8 or more must cite its evidence.
- If the scorecard and the price test point different ways, the price test wins for investment buyers. Explain the difference in one line.

---

## 9. Evidence rules

- **Labels:** Confirmed / Reported / Estimate on every figure, with source and date.
- **Sources:** URA, HDB, IRAS, MAS, SingStat, developer and listed-company filings, then reputable research and press.
- **Portal listings and agent ads are not sources.**
- **Missing data:** say "Not available yet" and state how it would change the verdict. Never fill a gap with a guess presented as fact.
- **Opinions are welcome; invented numbers are not.** Every opinion must point to the evidence behind it.
- **No promises:** never write "guaranteed", "confirm profit" or similar. Projections are scenarios with stated assumptions.

---

## 10. Page layout (fits the canonical deep-analysis template)

1. **Hero 4-stat strip:** Verdict · Buy at or below · Walk away above · 5% test (Pass / Borderline / Fail).
2. **Verdict-first brass card:** section 1.
3. **Chart.js "Price path" chart:**
   - brass = the subject project's entry price and its base-case exit
   - navy = comparables' actual launch-to-today paths
   - dashed brass line = the 5% path
   - verified data only
4. Price section (section 2), then the 5% test (section 3), district (4), competitors (5), future buyers (6), Master Plan (7).
5. Scorecard (section 8), Quick Facts ledger, pros and cons, comparison row, FAQ, CTA.

Each section opens with a one-line summary, then the detail.
