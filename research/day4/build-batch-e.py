#!/usr/bin/env python3
"""Hello Denver Day 4 Batch E: real-estate pages. Facts only from
research/day4/batch-e-realestate.md + batch-e-sources.csv.
Scope labels on every figure; secondary DMAR figures attributed; estimates labeled."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pagekit import hero, section, cards, faq, sources_note, build, BROKER, CTA, ROOT
import re

def normalize(slug):
    """denver-property-taxes skeleton is a full clone page with no <main> and
    wrong-county (Jeffco) figures. Keep its head/banner/header/footer, drop the
    cloned body, and give pagekit.build() the <main> it expects."""
    p = ROOT / slug / "index.html"
    text = p.read_text()
    # Cloned heads carry several JSON-LD blocks with stale figures; pagekit
    # replaces only the first. Drop every block after the first.
    blocks = list(re.finditer(r'\s*<script type="application/ld\+json">.*?</script>', text, flags=re.S))
    if len(blocks) > 1:
        for m in reversed(blocks[1:]):
            text = text[:m.start()] + text[m.end():]
        p.write_text(text)
    if "<main>" in text:
        return
    head = text.split("</header>", 1)[0] + "</header>\n"
    tail = "\n    " + text[text.index("<footer>"):]
    assert "noindex" in head and "PREVIEW" in head, slug
    p.write_text(head + "    <main>\n      placeholder\n    </main>" + tail)

def page(slug, kicker, rows, sub, ticker, body_sections, faqs, sources, desc, title):
    normalize(slug)
    main = hero(kicker, rows, sub, ticker) + "\n" + "\n".join(body_sections)
    main += "\n" + faq(faqs)
    main += "\n" + section("§", "Sources", "", sources_note(sources) + "\n" + BROKER, sid="sources-sec")
    main += "\n" + CTA
    # Replace cloned JSON-LD (stale Lakewood/Jeffco figures) with FAQ schema
    # built from this page's own visible FAQ copy.
    strip = lambda s: re.sub(r"<[^>]+>", "", s)
    jsonld = {"@context": "https://schema.org", "@type": "FAQPage",
              "name": title, "description": desc,
              "mainEntity": [{"@type": "Question", "name": q,
                              "acceptedAnswer": {"@type": "Answer", "text": strip(a)}}
                             for q, a in faqs]}
    build(slug, main, desc, title=title, jsonld=jsonld)

# ---------- 1. Real estate hub ----------
page(
 "real-estate", "Real estate · Denver",
 ["Denver, Colorado", "real estate", "plainly explained"],
 "The November 2026 numbers, what selling actually costs, how long it takes, property taxes, and downsizing, every figure labeled by whether it covers the City of Denver or the wider metro, and dated.",
 ["Metro median $560,000 · Nov 2026", "City median $575,000 · Redfin, Nov 2026", "No Denver transfer tax", "Sourced and dated figures"],
 [section("01", "Start with the numbers", "Latest complete month: November 2026. “Denver” means different geographies in different reports, so each figure on these pages says which one it is.",
   cards([
     ("Denver housing market", "Nov 2026 · DMAR metro + City of Denver figures",
      "The 11-county Denver metro median close price was <strong>$560,000 in Nov 2026</strong>, down 3.45% from a year earlier (DMAR, released Dec 3, 2026). Redfin put the <strong>City of Denver</strong> median at <strong>$575,000</strong> in Nov 2026. Why those differ, and what Zillow’s $509,559 city value index actually measures: <a href=\"/denver-housing-market/\">Denver housing market, Nov 2026</a>."),
     ("Selling your home in Denver", "Process · Colorado contract norms",
      "Pricing from closed sales, prep, negotiable brokerage compensation, the Colorado contract, inspection, and closing at a title company, step by step: <a href=\"/selling-your-home-in-denver/\">Selling your home in Denver</a>."),
     ("Cost to sell a house in Denver", "Estimates, labeled · worked example at $560,000",
      "Brokerage compensation, title, the $56 documentary fee on a $560,000 sale, tax proration, prep, and concessions, with a worked example you can re-run at your own numbers: <a href=\"/cost-to-sell-a-house-in-denver/\">Cost to sell a house in Denver</a>."),
     ("How long to sell a house in Denver", "Two clocks · Nov 2026 pace",
      "List to under contract, then under contract to closing, two different clocks that are often blurred together: <a href=\"/how-long-to-sell-a-house-in-denver/\">How long to sell a house in Denver</a>."),
     ("Denver property taxes", "Tax year 2025 levy · worked example",
      "How the bill is built, actual value, assessment rate, mill levy, plus the senior homestead exemption and where to look up your own home: <a href=\"/denver-property-taxes/\">Denver property taxes</a>."),
     ("Downsizing in Denver", "Options, presented neutrally",
      "Sell and buy smaller, sell and rent, or age in place with help, plus what moving does to the senior homestead exemption: <a href=\"/downsizing-in-denver/\">Downsizing in Denver</a>. See also <a href=\"/senior-downsizing/\">senior downsizing help</a>."),
     ("Sell your house fast", "Fast routes and cash-buyer caveats, in plain terms",
      "Pricing to sell, selling as-is, and cash buyers, including how to check a cash offer before you sign anything: <a href=\"/sell-your-house-fast/\">Sell your house fast in Denver</a>."),
   ])),
  section("02", "Where to live", "Neighborhood context before price context.",
   cards([
     ("Best neighborhoods in Denver", "Guide",
      "Start with the neighborhoods themselves, then check the numbers above against the area you are actually looking at: <a href=\"/best-neighborhoods/\">Best neighborhoods in Denver</a>."),
     ("Cherry Creek", "Neighborhood spotlight",
      "A closer look at one neighborhood: <a href=\"/cherry-creek/\">Cherry Creek</a>."),
     ("Senior downsizing", "Help for seniors and their families",
      "Move managers, estate sales, and the practical side of a smaller home: <a href=\"/senior-downsizing/\">Senior downsizing in Denver</a>."),
   ]), sid="where")],
 [("Is the $560,000 median the City of Denver or the metro?",
   "The metro. $560,000 is the Nov 2026 median close price for DMAR’s 11-county Denver metro (detached and attached homes together), released Dec 3, 2026. Redfin’s City of Denver median for Nov 2026 was $575,000. Different geography, different number; we label which is which everywhere."),
  ("How current are these pages?",
   " November 2026 is the latest complete month in the sources used. We update the market page when DMAR publishes its next monthly report."),
  ("Does Denver have a transfer tax?",
   "No. Colorado has no state transfer tax and Denver has no local transfer tax. There is a small state documentary fee, $0.01 per $100 of price over $500, which is $56 on a $560,000 sale, plus a $43 Denver recording fee per document.")],
 "Market figures: DMAR Market Trends Report, Nov 2026 (released Dec 3, 2026), 11-county Denver metro; Redfin City of Denver median, Nov 2026; Zillow ZHVI typical home value, City of Denver, Nov 2026 (a value index, not a sale price). Documentary fee and recording fee as detailed on the cost-to-sell page. Full source log: research/day4/batch-e-sources.csv in our working files.",
 "Denver real estate plainly explained: Nov 2026 metro median $560,000 (DMAR) and City of Denver median $575,000 (Redfin), selling costs, timelines, property taxes, and downsizing.",
 "Denver, Colorado Real Estate: Market, Selling Costs and Taxes | Hello Denver")

# ---------- 2. Housing market ----------
page(
 "denver-housing-market", "Housing market · Nov 2026",
 ["Denver, Colorado housing", "market", "Nov 2026"],
 "November 2026 was the slowest November for Denver metro closings since 2008: 2,063 sales and a metro median of $560,000, down 3.45% from a year earlier (DMAR). City-only figures are labeled separately below; they are not the same measurement.",
 ["Metro median $560,000 · Nov 2026", "2,063 metro closings", "City median $575,000 · Redfin", "Sourced and dated figures"],
 [section("01", "Read this first: which “Denver”?", "“Denver” figures differ by geography and by what is measured, and blending them produces a number that matches nothing. DMAR covers the 11-county Denver metro and reports closed sales. Redfin and Zillow city figures cover the City of Denver only. Realtor.com covers the Denver-Aurora-Centennial metro and reports asking (list) prices, not closed prices. Zillow’s ZHVI is a typical home <em>value</em> index for all homes, not a median sale price.",
   cards([
     ("DMAR metro median close price", "11-county metro · closed sales · Nov 2026",
      "<strong>$560,000</strong> in Nov 2026, down 3.45% year over year and down 5.08% from Oct 2026, the lowest metro median since Dec 2023. DMAR Market Trends Report, Nov 2026, released Dec 3, 2026. The 11 counties are Adams, Arapahoe, Boulder, Broomfield, Clear Creek, Denver, Douglas, Elbert, Gilpin, Jefferson, and Park."),
     ("City of Denver median (Redfin)", "City of Denver only · Nov 2026",
      "Redfin put the <strong>City of Denver median home price at $575,000 as of Nov 2026</strong>, with the median home going pending in 47 days. Redfin revises these figures, so treat the level as approximate."),
     ("City typical home value (Zillow ZHVI)", "City of Denver · value index, not a sale price · Nov 2026",
      "Zillow’s ZHVI for the City of Denver was <strong>$509,559 in Nov 2026</strong>, down 2.6% year over year and down 0.4% from Oct 2026, with homes going pending in around 42 days (updated Nov 30, 2026). This is a value index covering all homes, not the median of homes that sold; it will not match a median close price, and that is expected."),
   ])),
  section("02", "The metro in November 2026", "All figures in this section are DMAR, 11-county Denver metro, Nov 2026 (released Dec 3, 2026), unless a different source is named.",
   cards([
     ("Closed and pending sales", "11-county metro · Nov 2026 · DMAR",
      "<strong>2,063 closed sales</strong>, down 28.17% from Nov 2025, the fewest November closings since 2008. Pending sales were <strong>2,286</strong>, the lowest November total in more than 10 years."),
     ("Homes for sale", "11-county metro · end of Nov 2026 · DMAR",
      "<strong>11,223 active listings</strong> at month-end, down 13.52% from Oct 2026 but up 6.82% from Nov 2025, and the highest November level in more than a decade. Buyers had more to choose from than a year earlier, even as sales slowed."),
     ("Detached vs attached", "11-county metro · median close price · Nov 2026 · DMAR",
      "Detached (single-family) median: <strong>$615,000</strong>, down 3.15% year over year. Attached (condo/townhome) median: <strong>$350,000</strong>, down 6.87% year over year. Condos and townhomes were the softer part of the metro market in Nov 2026."),
     ("Days on market and close-to-list", "11-county metro · Nov 2026 · secondary reporting of the full DMAR report",
      "Secondary reporting of DMAR’s full Nov 2026 report put the median at <strong>36 days in the MLS</strong> (average 55 days), months of inventory at <strong>5.44</strong>, and the close-to-list price ratio at <strong>97.94%</strong>. DMAR’s public summary page does not print those three figures, so we attribute them as secondary reporting rather than presenting them as DMAR headline numbers. DMAR’s own report does say average days in the MLS ran more than 50."),
     ("The $1 million+ segment is not the whole market", "11-county metro · $1M+ homes only · Nov 2026 · DMAR",
      "Two figures you may see quoted as metro-wide are not: a median of <strong>28 days in the MLS</strong> and a <strong>96.88% close-to-list ratio</strong> in DMAR’s Nov 2026 report describe <strong>$1 million+ homes only</strong>. We do not present them as overall metro figures."),
     ("Seller concessions", "11-county metro · Oct 2026, the latest published · DMAR",
      "No November 2026 concession figure had been published as of Dec 26, 2026. The latest is <strong>Oct 2026: 65% of metro sales included a seller concession, averaging $12,557</strong> where one was given (DMAR Oct 2026 report, released Nov 4, 2026). That is an October figure; we label it that way wherever it appears."),
   ]), sid="metro"),
  section("03", "Cross-checks, and why they differ", "Other trackers cover different footprints, so their levels differ. The direction agrees; we do not average them into one number.",
   cards([
     ("REcolorado metro median", "Denver metro · Nov 2026 · via secondary reporting",
      "REcolorado’s Denver Metro report for Nov 2026 put the median at <strong>$557,000, down 4% year over year</strong>, close to DMAR’s $560,000 but not identical, because the two draw from the MLS on different days and slightly different areas."),
     ("Colorado Association of REALTORS median", "7-county metro · Nov 2026",
      "The Colorado Association of REALTORS, covering a 7-county metro, reported a Nov 2026 median of <strong>$550,000, down 2.8% year over year</strong>, with 2,646 sold (Dec 11, 2026). Different footprint, different level; same direction."),
     ("Asking prices (Realtor.com)", "Denver-Aurora-Centennial metro · list prices, not closed · Nov 2026",
      "Realtor.com put the metro <strong>median list price at $550,000 in Nov 2026</strong>, down 5.0% year over year, with a median of 70 days on market for active listings and 26.8% of listings taking a price cut (published Dec 4, 2026). Days on market for active listings is a different clock from DMAR’s days in MLS for closed sales, the two are not directly comparable."),
     ("Metro typical home value (Zillow ZHVI)", "Denver-Aurora-Centennial metro · value index · Nov 2026",
      "For comparison with the city index above, metro ZHVI was <strong>$544,524 in Nov 2026</strong>, down 2.2% year over year. Again: a value index for all homes, not a sale price."),
   ]), sid="crosschecks"),
  section("04", "What this page does not claim", "No forecast, and no single label for the whole market.",
   "<p>We do not forecast prices, and we do not stamp the whole metro with a “buyer’s market” or “seller’s market” label, conditions in Nov 2026 differed by property type and price band, with attached homes softer than detached houses. The next update to this page comes when DMAR publishes its next monthly report; as of Dec 26, 2026, November 2026 is the latest complete month. Planning a sale? See <a href=\"/selling-your-home-in-denver/\">selling your home in Denver</a>, <a href=\"/cost-to-sell-a-house-in-denver/\">what it costs</a>, and <a href=\"/how-long-to-sell-a-house-in-denver/\">how long it takes</a>. Back to the <a href=\"/real-estate/\">Denver real estate hub</a>.</p>",
   sid="framing")],
 [("What is the median home price in Denver right now?",
   "It depends which Denver you mean. For the 11-county metro, DMAR’s median close price was $560,000 in Nov 2026. For the City of Denver only, Redfin’s median was $575,000 in Nov 2026. Zillow’s $509,559 city figure is a typical home value index, not a sale price."),
  ("Are Denver home prices falling?",
   "In the sources, yes on a year-over-year basis: DMAR metro median down 3.45% in Nov 2026, REcolorado metro down 4%, Colorado Association of REALTORS 7-county median down 2.8%, and Zillow city ZHVI down 2.6%. Those are different geographies and measures that happen to agree on direction."),
  ("When will this page be updated?",
   "When DMAR publishes its next monthly Market Trends Report. November 2026, released Dec 3, 2026, was the latest complete month as of Dec 26, 2026.")],
 "DMAR Market Trends Report, Nov 2026 (released Dec 3, 2026) for 11-county metro closed sales; DMAR Oct 2026 report (released Nov 4, 2026) for concessions; Redfin City of Denver median and days to pending, Nov 2026; Zillow ZHVI City of Denver (updated Nov 30, 2026) and metro ZHVI, Nov 2026; Realtor.com Denver-Aurora-Centennial metro list-price data, Nov 2026 (published Dec 4, 2026); REcolorado and Colorado Association of REALTORS cross-checks as noted. Median days, months of inventory, and close-to-list are secondary reporting of DMAR’s full report and are labeled as such. Conflicting secondary City of Denver closed-sale medians were found and are not published here because neither could be verified against a primary source.",
 "Denver housing market, Nov 2026: 11-county metro median $560,000, down 3.45% year over year (DMAR); City of Denver median $575,000 (Redfin); Zillow city value index $509,559, labeled.",
 "Denver, Colorado Housing Market: Nov 2026 | Hello Denver")

# ---------- 3. Selling your home ----------
page(
 "selling-your-home-in-denver", "Selling · Denver",
 ["Selling your", "home in", "Denver, Colorado"],
 "The Colorado process in plain order: price from closed sales, prep, agree compensation in writing, list, judge offers on more than price, then inspection, appraisal, and closing at a title company.",
 ["Price from closed sales", "Compensation is negotiable", "No Denver transfer tax", "Sourced and dated figures"],
 [section("01", "The steps, in order", "Colorado norms below are customs, not mandates, the signed contract controls, and most money terms are negotiable.",
   cards([
     ("1. Price from closed sales", "Recent comparable sales, not asking prices",
      "Price from recent comparable <em>closed</em> sales in your neighborhood and price band, not from what neighbors are asking. Context from the latest data: secondary reporting of DMAR’s full report put metro homes closing at 97.94% of list in Nov 2026, and 65% of Oct 2026 metro sales included a seller concession averaging $12,557 (DMAR), so price and concession strategy are decided together, not one after the other. See the <a href=\"/denver-housing-market/\">Nov 2026 market page</a>."),
     ("2. Prep the house", "Declutter, clean, repair, photograph",
      "Declutter, deep clean, handle minor repairs, paint where needed, and photograph well. Budget ranges for prep and staging are on the <a href=\"/cost-to-sell-a-house-in-denver/\">cost-to-sell page</a>; they are estimates, and staging return-on-investment claims in marketing material are not facts we repeat."),
     ("3. Agree brokerage compensation in writing", "Negotiable · no set rate",
      "Brokerage compensation is negotiable; there is no fixed or legally required rate. Decide what, if anything, you will offer toward the buyer’s broker. Since Aug 17, 2024, buyer-broker offers are not shown in the MLS, and buyers sign a written agreement stating their broker’s compensation before touring."),
     ("4. List, show, and judge offers whole", "Price is one term among several",
      "Judge offers on price plus financing strength, earnest money, contingencies, and closing date, not price alone. A slightly lower offer with strong financing and few contingencies can be the safer money."),
     ("5. Go under contract on the Colorado form", "Contract to Buy and Sell, form CBS1",
      "Colorado sales use the Colorado Real Estate Commission Contract to Buy and Sell Real Estate (Residential), form CBS1, required from Jan 1, 2026. The contract’s Dates and Deadlines table controls inspection, appraisal, title, and loan deadlines, those dates are the deal’s clock."),
     ("6. Inspection, appraisal, title", "Negotiate repairs or credits",
      "The buyer inspects, the lender appraises, and a title commitment is issued. Repairs or credits are negotiated against the contract deadlines, not handled informally."),
     ("7. Close at a title company", "The usual Colorado route",
      "Closing usually happens at a title company, which prepares the settlement statement, disburses funds, pays off liens, and records the deed."),
     ("8. Possession, as the contract says", "Post-closing occupancy is possible",
      "Possession follows the contract. Colorado’s standard Post-Closing Occupancy Agreement can allow a seller to stay up to 60 days after closing when the buyer will occupy the home, useful when a downsizing move needs breathing room."),
   ])),
  section("02", "Timing and season", "Metro figures, REcolorado monthly reports compiled for Dec 2025–Nov 2026.",
   cards([
     ("Spring moves fastest", "Denver metro · REcolorado series",
      "Homes closing in Apr 2026 spent a median of <strong>15 days in the MLS</strong>, the fastest of the year, versus <strong>56 days in Jan 2026</strong> and <strong>38 days in Nov 2026</strong>. The metro median closed price in that series peaked in May 2026 at $615,000."),
     ("What that means practically", "Planning, not a promise",
      "A spring listing means prep in January and February. A winter listing means fewer competing homes but a slower pace and, in Nov 2026, heavier concessions. No season guarantees any individual home a premium, pricing and condition still do the work. Timelines in detail: <a href=\"/how-long-to-sell-a-house-in-denver/\">how long to sell in Denver</a>."),
   ]), sid="timing"),
  section("03", "Colorado money norms", "Local custom, all negotiable in the contract.",
   cards([
     ("Earnest money", "Denver-area custom · negotiable",
      "Colorado sets no required amount. Denver-area custom is reported at about <strong>1% of price</strong> in a balanced market and <strong>1–2%</strong> in many standard deals, higher when competitive. It is typically held by a title company (or broker trust account), due within 1–3 business days of acceptance, and credited to the buyer at closing."),
     ("Who pays for title and closing", "Custom · negotiable",
      "The seller customarily pays for the owner’s title insurance policy; the buyer generally pays the lender’s policy; the closing/settlement fee is often split. The Colorado Division of Insurance puts title insurance plus closing fees at roughly <strong>$1,000–$2,000</strong> depending on company and value."),
     ("No transfer tax · a small documentary fee instead", "Colorado and Denver",
      "Colorado has no state transfer tax and Denver has no local transfer tax, whatever some websites claim. Instead there is a state documentary fee of <strong>$0.01 per $100</strong> of price over $500, <strong>$56 on a $560,000 sale</strong>, plus a Denver recording fee of <strong>$43 per document</strong> (flat since Jul 2025). Who pays the documentary fee is set by the contract and closing practice, not assigned by statute."),
     ("Property taxes at closing", "Paid in arrears in Colorado",
      "Colorado property taxes are paid in arrears, payments in 2026 cover tax year 2025. At closing the seller credits the buyer for the seller’s share of the current tax year through the closing date. The amount depends on the closing date and the home’s bill; see <a href=\"/denver-property-taxes/\">Denver property taxes</a>."),
   ]), sid="norms")],
 [("When is the best time to sell a house in Denver?",
   "By pace, spring: in REcolorado’s metro series, homes closing in Apr 2026 spent a median 15 days in the MLS versus 56 days in Jan 2026 and 38 days in Nov 2026. That is a metro pattern, not a promise for any one home."),
  ("How much earnest money is normal in Denver?",
   "There is no state-mandated amount. Local custom is about 1% of price in a balanced market, 1–2% in many standard deals, more when competitive. The contract controls."),
  ("Is there a transfer tax when you sell in Denver?",
   "No, Colorado and Denver have no transfer tax. Expect a state documentary fee of $0.01 per $100 of price over $500 ($56 on $560,000) and a $43-per-document Denver recording fee.")],
 "Market context: DMAR Nov 2026 and Oct 2026 reports (11-county metro), with close-to-list as secondary reporting of DMAR’s full report, labeled as such. Seasonality: REcolorado Denver Metro monthly reports, Dec 2025–Nov 2026, as compiled in secondary reporting. Contract form, title-company closing, earnest-money custom, title/closing custom, documentary fee, and post-closing occupancy as sourced in our Dec 26, 2026 research log (batch-e-sources.csv).",
 "Selling a home in Denver: price from closed sales, negotiable compensation, the Colorado CBS1 contract, earnest-money custom, no transfer tax, and spring-vs-winter timing.",
 "Selling Your Home in Denver, Colorado: Process and Colorado Norms | Hello Denver")

# ---------- 4. Cost to sell ----------
page(
 "cost-to-sell-a-house-in-denver", "Selling costs · estimates",
 ["What it costs", "to sell a house in", "Denver, Colorado"],
 "Every figure here is an estimate or a survey average, not a quote. Compensation is negotiable and there is no fixed rate, the worked example at $560,000 shows the math so you can re-run it at your own negotiated numbers.",
 ["Estimates, labeled", "Each 1% of $560,000 is $5,600", "No transfer tax", "Sourced and dated figures"],
 [section("01", "The cost pieces", "Survey averages and ranges, each labeled. Your signed agreements set your actual costs.",
   cards([
     ("Brokerage compensation", "Negotiable · survey averages, not a Denver rate card",
      "No official national or Denver average exists. A Clever Real Estate survey in Aug 2026 (434 agents, self-reported typical rates, published Oct 1, 2026) averaged <strong>5.46% total, 2.76% listing side, 2.70% buyer side</strong>. A closed-sale sample from Paperless Pipeline (Oct 2026, 328,000 transactions, not nationally representative) found 2.54% listing side and 2.69% buyer side. Redfin’s closed sales averaged 2.42% on the buyer side in Q3 2025, the latest published. Since Aug 17, 2024, buyer-broker compensation is negotiated separately and stated in the buyer’s written agreement; a seller may offer some, none, or decide offer by offer. Plain budgeting line: <strong>roughly 5–5.5% if you pay both sides at typical surveyed rates, but the actual number is whatever you negotiate in writing.</strong>"),
     ("Title and closing (seller side)", "Custom · estimate range",
      "The seller customarily pays for the owner’s title policy, and the settlement fee is often split. Title insurance plus closing fees run roughly <strong>$1,000–$2,000</strong> (Colorado Division of Insurance range)."),
     ("Documentary fee and recording", "No transfer tax in Colorado or Denver",
      "State documentary fee <strong>$0.01 per $100</strong> over $500, <strong>$56 on $560,000</strong>, plus Denver recording at <strong>$43 per document</strong>. Small, but budget it so the settlement statement holds no surprises."),
     ("Property-tax proration", "Depends on closing date · estimate",
      "Taxes are paid in arrears, so at closing you credit the buyer your share of the current tax year. On an estimated $3,020 annual bill, a mid-year closing credits roughly <strong>$1,510</strong>. Your bill and closing date set the real number; see <a href=\"/denver-property-taxes/\">Denver property taxes</a>."),
     ("HOA paperwork, if applicable", "Varies by HOA · estimate",
      "HOA transfer and paperwork fees commonly run <strong>$200–$600</strong> in secondary Denver guides. Get your HOA’s actual figure, this one varies a lot."),
     ("Prep and staging", "Estimates · wide range",
      "Light prep, clean, paint, minor repairs, photos, is commonly budgeted at <strong>$2,000–$6,000</strong> in Denver guides. A staging consultation runs about <strong>$150–$600</strong>; full-service staging commonly <strong>$1,500–$4,000</strong> (vacant averaging around $3,000, occupied $1,800–$3,500), plus monthly rental of $750–$2,000 after the first month. Staging “sells X% faster” claims come from staging marketing; we do not present them as fact."),
     ("Seller concessions", "11-county metro · Oct 2026, latest published · DMAR",
      "In Oct 2026, <strong>65% of metro sales included a seller concession, averaging $12,557</strong> where given (DMAR, released Nov 4, 2026). No Nov 2026 figure had been published as of Dec 26, 2026. Budget a concession as a possibility, not a certainty, many sales have none."),
     ("All-in budgeting range", "Secondary Denver guides · not a guarantee",
      "Denver guides put total selling cost at roughly <strong>7–10% of price</strong> including compensation, closing, prep, and concessions. Treat that as a budgeting range. Where you land depends mostly on the compensation you negotiate and whether a concession is given."),
   ])),
  section("02", "Worked example: a $560,000 sale", "Estimate only. $560,000 is DMAR’s 11-county metro median close price for Nov 2026, used here just to make the math concrete. Each 1% of $560,000 is $5,600.",
   cards([
     ("Brokerage compensation, both sides", "Estimate · 5.46% survey average",
      "<strong>$30,576</strong> at the Clever Aug 2026 survey average of 5.46%. Negotiable, at 4% this line would be $22,400; at 6%, $33,600."),
     ("Owner’s title and closing, seller share", "Estimate · midpoint of the state range",
      "About <strong>$1,500</strong>, the midpoint of the Colorado Division of Insurance $1,000–$2,000 range for title insurance plus closing fees."),
     ("Documentary fee + recording", "Statutory fee + Denver flat fee",
      "<strong>$56 + $43 = $99</strong> on a $560,000 sale."),
     ("Property-tax proration, mid-year close", "Estimate",
      "About <strong>$1,510</strong>, half of an estimated $3,020 annual bill. Your closing date moves this."),
     ("Subtotal before prep and concessions", "Estimate",
      "About <strong>$33,685, roughly 6.0%</strong> of the $560,000 price."),
     ("Add prep and a concession, illustratively", "Estimate · many sales have no concession",
      "With $4,000 of prep and a $12,557 concession (the Oct 2026 metro average where given), the illustrative total is about <strong>$50,242, roughly 9.0%</strong>. Excludes mortgage payoff, liens, HOA fees, moving costs, and income taxes."),
   ]), sid="example")],
 [("How much does it cost to sell a house in Denver, all in?",
   "Yes, title, closing fees, and taxes are in there. As a budgeting range, secondary Denver guides put it at 7–10% of price including brokerage compensation, title and closing, tax proration, prep, and concessions. In our $560,000 worked example: brokerage about $30,576 at the 5.46% survey average (negotiable), owner's title and closing about $1,500, documentary fee and recording $99, and a mid-year property-tax proration credit of about $1,510, about $33,685 total (roughly 6.0%, estimate) before prep and concessions. Add $4,000 of prep and an average-sized $12,557 concession and it is about $50,242 (roughly 9.0%). Colorado has no transfer tax. Your mortgage payoff is separate; that is your loan balance, not a cost of selling."),
  ("Do I have to pay the buyer’s broker?",
   "No. Since Aug 17, 2024, buyer-broker compensation is negotiated separately and stated in the buyer’s written agreement. A seller may offer some, none, or decide offer by offer. Many Denver sellers still offer roughly 2–2.7% toward the buyer’s broker, per secondary reporting; that is a choice, not a requirement."),
  ("Is commission fixed in Colorado?",
   "No. There is no fixed or legally required rate, and no official Denver average. Survey averages (for example 5.46% total in Clever’s Aug 2026 survey of 434 agents) describe what others reported, not what you must pay.")],
 "Compensation: Clever Real Estate survey, Aug 2026 (published Oct 1, 2026); Paperless Pipeline closed-sale sample, Oct 2026; Redfin buyer-side average, Q3 2025, all survey/sample figures, labeled, none Denver-specific closed data. Title/closing: Colorado Division of Insurance range. Documentary fee C.R.S. 39-13-102 and Denver recording fee. Concessions: DMAR Oct 2026 (11-county metro), latest published as of Dec 26, 2026. Prep, staging, HOA, and all-in ranges: secondary Denver guides, 2026, presented as estimates.",
 "Cost to sell a house in Denver, with estimates labeled: negotiable compensation (5.46% survey average), title, $56 documentary fee, proration, prep, concessions, and a $560,000 worked example.",
 "Cost to Sell a House in Denver, Colorado: Worked Example | Hello Denver")

# ---------- 5. How long to sell ----------
page(
 "how-long-to-sell-a-house-in-denver", "Selling timeline",
 ["How long to", "sell a house", "in Denver, Colorado"],
 "Two clocks, not one: list to under contract, then under contract to closing. At the Nov 2026 metro pace, plan on roughly 2–4 months start to finish for a typical financed sale, a planning estimate, not a promise.",
 ["Two clocks", "Metro median 36 days to contract · Nov 2026", "30–45 days to close, financed", "Sourced and dated figures"],
 [section("01", "Clock 1: list to under contract", "How long until a buyer is under contract. Scope and source on every figure, these clocks measure different things.",
   cards([
     ("Denver metro median", "11-county metro · Nov 2026 · secondary reporting of DMAR’s full report",
      "Secondary reporting of DMAR’s full Nov 2026 report put the metro median at <strong>36 days in the MLS</strong>, with an average of 55 days. DMAR’s public summary does not print the median, so we attribute it. The same figure was 36 days in Nov 2025 and 30 days in Oct 2026 in that reporting."),
     ("City of Denver pace", "City of Denver only · Nov 2026",
      "Redfin put the City of Denver median at <strong>47 days</strong> to pending in Nov 2026; Zillow put city homes going pending in around <strong>42 days</strong>. City-only clocks, different methods, useful for a city listing, not interchangeable with the metro median."),
     ("A different clock entirely", "Denver-Aurora-Centennial metro · active listings · Nov 2026 · Realtor.com",
      "Realtor.com’s median of <strong>70 days on market</strong> in Nov 2026 measures the age of homes still listed for sale, not how long sold homes took. Do not compare it directly with DMAR’s days in MLS for closed sales."),
     ("Season swings the clock", "Denver metro · REcolorado series, Dec 2025–Nov 2026",
      "Homes closing in Apr 2026 spent a median <strong>15 days in the MLS</strong>; Jan 2026 closings took a median <strong>56 days</strong>; Nov 2026, <strong>38 days</strong> in the REcolorado series. Spring listings generally move fastest; late fall and winter slowest."),
     ("Property type matters", "11-county metro · Nov 2026 · DMAR",
      "Attached homes sat longer in Nov 2026. In the $500,000–$749,999 band, DMAR reported a median of 36 days overall, <strong>34 days detached versus 58 days attached</strong>. Condo and townhome sellers should budget more time than the headline median suggests."),
   ])),
  section("02", "Clock 2: under contract to closing", "Colorado norms; your contract deadlines control.",
   cards([
     ("Financed sales", "Colorado · typical range",
      "A financed sale typically takes <strong>30–45 days</strong> from contract to closing in Colorado, covering inspection, appraisal, title, and loan processing against the contract’s Dates and Deadlines table."),
     ("Cash sales", "Colorado · typical range",
      "A cash purchase can close in about <strong>2–3 weeks</strong>, with no lender appraisal or loan conditions. Faster is not automatically better, compare net proceeds, not just speed. See <a href=\"/sell-your-house-fast/\">sell your house fast</a> for cash-buyer checks."),
   ]), sid="clock2"),
  section("03", "Putting the clocks together", "A planning estimate built from the sourced pieces above.",
   "<p>Prep takes a few weeks. Add roughly 36 days to contract at the Nov 2026 metro pace, then 30–45 days to close, and a typical financed sale runs about <strong>2–4 months start to finish</strong> right now. Faster in spring; slower for condos, townhomes, and overpriced listings. What moves your number most: asking price versus recent closed sales, condition and prep, property type, price band, season, buyer financing, inspection or appraisal issues, and HOA documents on attached homes. Full process: <a href=\"/selling-your-home-in-denver/\">selling your home in Denver</a>. Costs: <a href=\"/cost-to-sell-a-house-in-denver/\">cost to sell</a>.</p>",
   sid="total")],
 [("How long does it take to sell a house in Denver right now?",
   "At the Nov 2026 pace: a metro median of about 36 days from list to under contract (secondary reporting of DMAR’s full report), plus 30–45 days to close a financed sale, plus prep, roughly 2–4 months total as a planning estimate. City of Denver medians ran longer, 42–47 days to pending depending on the tracker."),
  ("Do condos take longer to sell in Denver?",
   "In Nov 2026, yes. In DMAR’s $500,000–$749,999 metro band, attached homes took a median 58 days versus 34 days for detached houses."),
  ("How fast can a cash sale close in Colorado?",
   "About 2–3 weeks is typical for cash, versus 30–45 days for a financed sale. Compare the net proceeds of a cash offer against a realistic listing plan before choosing speed.")],
 "Clock 1: DMAR Nov 2026 (11-county metro; median/average days as secondary reporting of the full report, labeled); Redfin and Zillow City of Denver days to pending, Nov 2026; Realtor.com metro active-listing days on market, Nov 2026; REcolorado metro monthly series, Dec 2025–Nov 2026. Clock 2: Colorado closing timelines as sourced Dec 26, 2026. The 2–4 month total is a planning estimate assembled from those pieces, not a guarantee for any home.",
 "How long to sell a house in Denver: metro median about 36 days to contract in Nov 2026, 30–45 days to close financed, roughly 2–4 months total as a planning estimate.",
 "How Long to Sell a House in Denver, Colorado: Two Clocks | Hello Denver")

# ---------- 6. Downsizing ----------
page(
 "downsizing-in-denver", "Downsizing · Denver",
 ["Downsizing", "in Denver, Colorado", "without the rush"],
 "Sell and buy smaller, sell and rent, or age in place with help, presented neutrally, with the tax-exemption consequence of moving stated up front and no partner labels on anyone.",
 ["Attached median $350,000 · metro, Nov 2026", "Moving can reset the senior exemption", "Sorting is the long pole", "Sourced and dated figures"],
 [section("01", "The real options", "None of these is the “right” answer in general. The right one depends on health, stairs, maintenance appetite, family geography, and the math below.",
   cards([
     ("Sell, then buy smaller", "Condo, townhome, or ranch-style",
      "The price gap is real: in Nov 2026 the 11-county metro median was <strong>$615,000 detached versus $350,000 attached</strong> (DMAR). But a smaller purchase price is not the whole cost; check HOA dues, stairs versus elevator, and condo financing and insurance building by building before assuming the monthly math works."),
     ("Sell, then rent", "Trade maintenance for a lease",
      "Renting removes maintenance and the property-tax bill, and makes the next move easier. The trade-offs are lease terms and rent increases you do not control. Compare rent honestly against your current carrying costs, taxes, insurance, HOA if any, and upkeep, rather than against the mortgage alone."),
     ("Age in place, with help", "A real option, not a failure",
      "Staying put with hired help for the heavy work, yard, snow, cleaning, repairs, is a legitimate plan, especially while the house still fits your life. It also keeps the senior homestead exemption clock described below intact."),
   ])),
  section("02", "The exemption consequence of moving", "Read this before you list, not after.",
   cards([
     ("Senior homestead exemption", "Colorado · 65+ · 10 years in the same home",
      "Colorado’s senior homestead exemption removes <strong>50% of the first $200,000 of actual value</strong> (up to $100,000 of value) for a senior who is 65 or older on Jan 1 and has <strong>owned and occupied the home as a primary residence for 10 consecutive years</strong> before Jan 1. On a $560,000 Denver home at tax year 2025 rates and levy, that is worth roughly <strong>$540 a year</strong> (estimate). Moving generally resets that 10-year clock on the new home. A temporary Qualified Senior Primary Residence classification applied to tax years 2025–2026 for some seniors who moved and lost the exemption, per the Colorado Division of Property Taxation; check its current status with the Division or the Denver Assessor before counting on it. Details: <a href=\"/denver-property-taxes/\">Denver property taxes</a>."),
   ]), sid="exemption"),
  section("03", "Help with the move itself", "What the professionals do, and how to hire carefully. Nobody named here is a partner of Hello Denver, and no label on this page should be read as an endorsement.",
   cards([
     ("Senior move managers", "Planning, sorting, floor plans, setup",
      "Senior move managers plan the move end to end: sorting and downsizing, floor plans for the new home, arranging disposal by sale or donation, overseeing movers, and unpacking and setting up the new place. Members of NASMM, the National Association of Senior &amp; Specialty Move Managers, are insurance-reviewed and take core-competency courses. Fees vary by region and services, get the estimate in writing before paying anything. Local firms are listed, without partner labels, at <a href=\"/senior-move-managers/\">senior move managers in Denver</a>."),
     ("Belongings: estate sale, donation, cleanout", "Decide room by room",
      "Furniture and household goods that do not fit the next home can go through an estate sale, donation, or a cleanout service. Start with the floor plan of where you are going, then sort against it. See <a href=\"/estate-sales/\">estate sales in Denver</a> and the broader <a href=\"/senior-downsizing/\">senior downsizing guide</a>."),
   ]), sid="help"),
  section("04", "Sequencing and timeline", "Decide where you are going before you list, if you possibly can.",
   "<p>Knowing the destination makes every other decision, what to keep, when to list, what price you need, concrete. Colorado’s standard Post-Closing Occupancy Agreement can let a seller stay up to 60 days after closing when the buyer will occupy, and a rent-back can be negotiated in the contract; either can take the panic out of the gap between homes. On timing, a downsizing sale follows the same clocks as any Denver sale; see <a href=\"/how-long-to-sell-a-house-in-denver/\">how long to sell</a>, plus sorting time, which is usually the long pole. Start sorting months ahead, a room at a time.</p>",
   sid="sequencing")],
 [("Will moving cost me the senior homestead exemption?",
   "Generally, yes for a while: the exemption requires owning and occupying the same home as your primary residence for 10 consecutive years, so a move restarts that clock on the new home. A temporary classification covered some movers in tax years 2025–2026 per the Colorado Division of Property Taxation; verify its current status before relying on it."),
  ("Is a condo automatically cheaper than my house?",
   "Not automatically. The Nov 2026 metro attached median ($350,000, DMAR) is well below the detached median ($615,000), but HOA dues, insurance, and financing terms vary by building and can narrow the monthly gap. Run the full monthly math for the specific building."),
  ("Where do I start?",
   "With the destination and a floor plan, then sorting against it, months ahead if you can. The sale itself follows the normal Denver timeline; sorting is usually what takes longest.")],
 "Price gap: DMAR Nov 2026, 11-county metro medians (released Dec 3, 2026). Senior homestead exemption and Qualified Senior Primary Residence classification: Colorado Division of Property Taxation; dollar worth is an estimate at tax year 2025 Denver rates/levy. Senior move managers: NASMM. No Denver rent figure is used on this page because none was sourced with a date in this research batch. No firm named or linked here is a Hello Denver partner.",
 "Downsizing in Denver: buy smaller (metro attached median $350,000, Nov 2026), rent, or age in place, plus the senior homestead exemption consequence of moving.",
 "Downsizing in Denver, Colorado: Options, Exemption and Help | Hello Denver")

# ---------- 7. Property taxes ----------
page(
 "denver-property-taxes", "Property taxes · Denver",
 ["Denver, Colorado", "property taxes", "explained"],
 "Actual value times assessment rate times mill levy. At the tax year 2025 baseline levy, a $560,000 Denver home owes roughly $3,020 a year, here is the arithmetic, the senior exemption, and where to look up your own bill.",
 ["79.602 mills · tax year 2025", "About 0.54% of value, baseline", "Senior exemption: 50% of first $200,000", "Sourced and dated figures"],
 [section("01", "How the bill is built", "City and County of Denver. Extra metro or special district levies can add on top for some addresses.",
   cards([
     ("The formula", "Three numbers, multiplied",
      "<strong>Actual (market) value × residential assessment rate = assessed value; assessed value × mill levy = tax.</strong> One mill is $1 of tax per $1,000 of assessed value."),
     ("Mill levy", "Tax year 2025, the most recent finalized · City and County of Denver",
      "The combined general levy for tax year 2025 is <strong>79.602 mills</strong>: Denver Public Schools 52.274 mills, and city/other non-school 27.328 mills (including Urban Drainage at 1.000). Metro district and special district levies add on top at some addresses, so two homes at the same value can owe different amounts. The tax year 2026 levy, for bills paid in 2027, was not finalized in sources."),
     ("Assessment rates", "Colorado residential · two rates since 2025",
      "Tax year <strong>2025</strong> (bill paid in 2026): <strong>7.05%</strong> for school levies and <strong>6.25%</strong> for local-government levies. Tax year <strong>2026</strong> (bill paid in 2027): 7.05% for schools; 6.8% for local government, applied after reducing actual value by 10% of the first $700,000 (a maximum $70,000 reduction), per the Colorado Division of Property Taxation."),
     ("Reappraisal cycle and due dates", "Every two years, odd-numbered years",
      "Colorado reappraises real property every two years in odd-numbered years. Tax year 2025 values rest on sales from Jul 1, 2022 through Jun 30, 2024 and carry through tax year 2026; the next reappraisal is 2027, using sales through Jun 30, 2026. Value is as of Jan 1. Taxes are paid in arrears: due in two halves (end of February and Jun 15) or in full by Apr 30."),
   ])),
  section("02", "Worked example: a $560,000 home", "Estimate at the baseline levy, before any metro or special district levy. $560,000 matches DMAR’s Nov 2026 metro median, used here only as a round example value.",
   cards([
     ("Tax year 2025 bill (paid in 2026)", "Estimate · baseline 79.602-mill levy",
      "School: $560,000 × 7.05% = $39,480 assessed, × 52.274 mills ÷ 1,000 = <strong>$2,064</strong>. Non-school: $560,000 × 6.25% = $35,000 assessed, × 27.328 mills ÷ 1,000 = <strong>$956</strong>. <strong>Total about $3,020 a year</strong>, roughly $252 a month in escrow, and about <strong>0.54% of actual value</strong>. That 0.54% is arithmetic on the stated inputs, not an official rate."),
     ("Tax year 2026, same levy held constant", "Illustration only · the 2026 levy will differ",
      "Holding the 2025 levy constant just to show the rate change: non-school becomes ($560,000 − $56,000) × 6.8% = $34,272 assessed, × 27.328 ÷ 1,000 = <strong>$937</strong>; school stays $2,064; total about <strong>$3,000</strong>. The actual tax year 2026 levy had not been finalized in sources, so do not budget from this illustration."),
   ]), sid="example"),
  section("03", "Senior homestead exemption", "Worth real money, with a 10-year string attached.",
   cards([
     ("Who qualifies", "65+ · owned and occupied 10 consecutive years",
      "The exemption removes <strong>50% of the first $200,000 of actual value</strong>, up to $100,000 of value, for a senior who is 65 or older on Jan 1 and has owned and occupied the home as a primary residence for the 10 consecutive years before Jan 1. Surviving spouses of prior qualifiers may qualify. One property only. Apply to the county assessor by <strong>Jul 15</strong> (late applications through Aug 15, without appeal rights); once approved, there is no annual reapplication."),
     ("What it is worth on the example", "Estimate · tax year 2025 rates and levy",
      "On the $560,000 example, roughly <strong>$540 a year</strong>. Because eligibility is tied to 10 years in the same home, moving generally resets the clock, a real cost to weigh in any <a href=\"/downsizing-in-denver/\">downsizing</a> decision. A temporary Qualified Senior Primary Residence classification applied to tax years 2025–2026 for some seniors who moved and lost the exemption, per the Colorado Division of Property Taxation; verify its current status with the Division or the Denver Assessor."),
     ("Veterans and Gold Star spouses", "Separate exemption",
      "A separate exemption exists for veterans with a qualifying disability and for Gold Star spouses. The Colorado Division of Property Taxation and the Denver Assessor publish the details and deadlines; start there rather than with a summary."),
   ]), sid="senior"),
  section("04", "Look up your own home", "Official sources, not estimates.",
   "<p>Denver property search and tax statements live at <strong>denvergov.org/property</strong>, with the Treasury’s Property Taxes page explaining payment. Enter your address to download your statement by tax year and see your assessed value and any extra district levies. Questions about valuation go to the Denver Assessor through denvergov.org. Selling soon? How taxes are split at closing is covered in <a href=\"/selling-your-home-in-denver/\">selling your home in Denver</a> and the <a href=\"/cost-to-sell-a-house-in-denver/\">cost-to-sell worked example</a>.</p>",
   sid="lookup")],
 [("How much are property taxes on a $560,000 home in Denver?",
   "About $3,020 a year at the tax year 2025 baseline levy of 79.602 mills (estimate, before any metro or special district levy), roughly 0.54% of actual value. Your address may carry extra district levies; check your statement at denvergov.org/property."),
  ("Why did my assessed value change when I did not sell?",
   "Colorado reappraises every two years in odd-numbered years, based on a two-year sales window. Tax year 2025 values use sales from Jul 1, 2022 to Jun 30, 2024 and carry through tax year 2026; the next reappraisal is 2027."),
  ("When do I apply for the senior homestead exemption?",
   "By Jul 15 with the county assessor (late through Aug 15 without appeal rights), once you are 65 or older on Jan 1 and have owned and occupied the home as your primary residence for 10 consecutive years. Once approved, you do not reapply each year.")],
 "Denver Treasury and Assessor (denvergov.org) and Colorado Division of Property Taxation (dpt.colorado.gov): formula, tax year 2025 levy of 79.602 mills from the sample tax statement, assessment rates for tax years 2025–2026, reappraisal cycle, senior homestead exemption, and the temporary Qualified Senior Primary Residence classification. Worked examples are estimates on the stated inputs. The tax year 2026 Denver mill levy was not finalized in sources checked, and no figure for it is published here.",
 "Denver property taxes explained: 79.602-mill levy (tax year 2025), assessment rates, a $560,000 worked example at about $3,020 a year, and the senior homestead exemption.",
 "Denver, Colorado Property Taxes: Levy, Rates and Senior Exemption | Hello Denver")

# ---------- 8. Sell fast ----------
page(
 "sell-your-house-fast", "Selling fast · caveats in plain terms",
 ["Sell your house", "fast in Denver, Colorado", "eyes open"],
 "Three realistic fast routes, price to sell, sell as-is, or a cash buyer, and the checks that keep a fast sale from becoming an expensive one. No guaranteed price, no guaranteed timeline, from us or anyone.",
 ["Metro median 36 days to contract · Nov 2026", "Cash can close in about 2–3 weeks", "Get every offer in writing", "Sourced and dated figures"],
 [section("01", "The fastest realistic routes", "Speed has a price. The question is whether the price is one you chose with full information.",
   cards([
     ("Price at or below recent closed sales, and list", "Open market · usually the most money",
      "A home priced at or below recent comparable closed sales is the fastest open-market route. For pace context: the Denver metro median was 15 days to contract for Apr 2026 closings and about 36 days in Nov 2026 (REcolorado series and secondary reporting of DMAR’s full report, respectively). Pricing is the lever you control most."),
     ("Sell as-is on the open market", "Priced for condition",
      "Skip the prep, price honestly for the condition, and let buyers compete on a house they can see clearly. You trade some price for weeks of work and contractor scheduling you do not have to do."),
     ("Cash buyer or iBuyer", "About 1–3 weeks to close · lower price",
      "A cash buyer can close in roughly 1–3 weeks with little prep, in exchange for a lower price. That can be the right trade in the right circumstances, a relocation deadline, an estate, a house needing work you cannot take on. It is a trade, though, and the checks below are how you make it a fair one."),
   ])),
  section("02", "Cash-buyer caveats, plainly", "Read this section before signing anything with a cash buyer.",
   cards([
     ("Expect below open-market value, and know why", "Repairs, holding costs, and profit are priced in",
      "Cash offers are typically below what the open market would pay, because the buyer prices in repairs, holding costs, and their profit. Percentage-of-value claims you will see in cash-buyer marketing come from interested parties; we do not present them as fact. The only number that matters is your net, compared against a realistic listing plan."),
     ("Get the offer in writing, with all fees", "Compare net proceeds, not headline price",
      "Insist on the full written offer including every fee, then compare <strong>net proceeds</strong>, what actually lands in your account, against a realistic listing estimate like the <a href=\"/cost-to-sell-a-house-in-denver/\">cost-to-sell worked example</a>. Get more than one cash offer; a single offer tells you nothing about the market for your house."),
     ("Proof of funds and earnest money", "In the buyer’s name · held by a title company",
      "Ask for <strong>proof of funds in the buyer’s name</strong>, and earnest money held by a <strong>Colorado title company</strong>, not handed to the buyer or held in an account you cannot verify."),
     ("Read the assignment clause", "Wholesaling, explained",
      "Check whether the contract is <strong>assignable</strong>. Wholesalers tie up a home under contract and assign that contract to another buyer for a fee, without buying the home themselves. The Colorado Division of Real Estate’s Dec 2018 consumer advisory on wholesaling and assigning warns about non-comparable “comps,” undisclosed assignment intent and profit, and advises checking your home’s true value and the legal implications before signing an assignable contract."),
     ("Verify the company; never pay to sell", "Red flags",
      "Verify the company with the Colorado Secretary of State, and check the Division of Real Estate license lookup if they claim to be licensed. Never pay an upfront fee to sell your own home. Pressure, “this offer expires today”, is a red flag, not a reason to sign faster."),
   ]), sid="caveats"),
  section("03", "A fair comparison before you decide", "Educational page, honest math.",
   "<p>This page is educational. We are not a “we buy houses” operation, and nobody here will guarantee you a price or a closing date. If you are weighing a cash offer against listing, bring both numbers, the written cash offer with all fees, and a realistic listing plan priced from closed sales, and compare the nets side by side. That comparison is exactly the conversation the broker block below offers, with no obligation attached. More context: <a href=\"/how-long-to-sell-a-house-in-denver/\">how long selling takes</a> and <a href=\"/selling-your-home-in-denver/\">the full selling process</a>.</p>",
   sid="compare")],
 [("How fast can I sell my house in Denver?",
   "A cash sale can close in about 1–3 weeks. On the open market, the metro median was about 36 days to under contract in Nov 2026 (secondary reporting of DMAR’s full report), plus 30–45 days to close a financed sale, faster in spring, when Apr 2026 closings took a median 15 days to contract."),
  ("Are cash offers a scam?",
   "Not inherently; they are a trade of price for speed and certainty. The risks are specific: offers with hidden fees, no proof of funds, earnest money not held by a title company, and assignable contracts from wholesalers who never intend to buy. The checks on this page address each one."),
  ("Should I pay a fee to a company that says it will sell my house fast?",
   "No. Never pay an upfront fee to sell your own home, and treat expiring-offer pressure as a red flag.")],
 "Pace figures: DMAR Nov 2026 metro (median days as secondary reporting of the full report, labeled) and REcolorado metro series for Apr 2026. Cash closing range and caveats as sourced Dec 26, 2026, including the Colorado Division of Real Estate Dec 2018 wholesaling/assigning consumer advisory as summarized in secondary reporting. Percentage-of-value claims for cash offers are marketing claims from interested parties and are omitted as fact. No price or timeline is guaranteed on this page.",
 "Sell your house fast in Denver: price to sell, sell as-is, or a cash buyer, with plain caveats on fees, proof of funds, assignment clauses, and wholesaling.",
 "Sell Your House Fast in Denver, Colorado: Routes and Caveats | Hello Denver")

print("batch E done: 8 pages")
