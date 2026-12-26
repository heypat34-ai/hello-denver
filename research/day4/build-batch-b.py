#!/usr/bin/env python3
"""Hello Denver Day 4, Batch B: best-neighborhoods, best-schools, cherry-creek.

Source of truth: research/day4/batch-b-neighborhoods-schools-cherrycreek.md
+ batch-b-sources.csv (checked Dec 26, 2026). Only facts from that file are
used. Every UNVERIFIED flag is honored: unverified ratings/grades are omitted
or explicitly labeled not verified, conflicting figures (Northfield Niche
grade, Cherry Creek Trail length) are not published as settled fact, and
every median keeps its source, window, and home-type scope label.
No photos. Preview banner + noindex asserted by pagekit.build().
"""
import json, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pagekit import ROOT, CTA, build, cards, faq, hero, itemlist, section, sources_note


def strip_tags(s):
    return re.sub(r"<[^>]+>", "", s).replace("&amp;", "&")


def clean_jsonld(slug, item_list, faq_pairs, crumb_name):
    """pagekit replaces only the first JSON-LD block; the skeleton heads carry
    extra FAQPage/Breadcrumb blocks with Lakewood placeholder content.
    Replace ALL JSON-LD with clean Denver blocks."""
    path = ROOT / slug / "index.html"
    page = path.read_text()
    blocks = [
        item_list,
        {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [
             {"@type": "Question", "name": q,
              "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}}
             for q, a in faq_pairs]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList",
         "itemListElement": [
             {"@type": "ListItem", "position": 1, "name": "Home",
              "item": "https://hellodenver.co/"},
             {"@type": "ListItem", "position": 2, "name": crumb_name,
              "item": f"https://hellodenver.co/{slug}/"}]},
    ]
    html_blocks = "\n    ".join(
        '<script type="application/ld+json">\n    '
        + json.dumps(b, indent=2, ensure_ascii=False) + "\n    </script>"
        for b in blocks)
    page, n = re.subn(r'(<script type="application/ld\+json">.*?</script>\s*)+',
                      lambda m: html_blocks + "\n    ", page, count=1, flags=re.S)
    assert n == 1, slug
    assert "noindex" in page and "PREVIEW" in page, slug
    path.write_text(page)


# ---------------------------------------------------------------- neighborhoods
NEIGHBORHOODS = [
    ("Cherry Creek", "Polished, walkable luxury",
     "Denver's upscale shopping-and-dining neighborhood southeast of downtown. Suits buyers who want lock-and-leave condos or townhomes, or high-end single-family streets near retail: Cherry Creek North is a 16-block open-air district of boutiques, galleries, and restaurants, with the enclosed Cherry Creek Shopping Center across 1st Avenue. Highly walkable in the Cherry Creek North core; RTD service is by bus rather than rail. <strong>Price:</strong> median sale price about $1,649,537 across all home types for the three months ending Sep 2026, up 35.2% year over year, with 42 sales in September and a median 67 days on market (Redfin, checked Oct 13, 2026). <strong>Caveat:</strong> that median blends two markets — entry condos roughly $500,000–$900,000 and detached homes roughly $1.5 million–$4 million+ — so one number misleads, and small sales volume makes it swing. See our <a href=\"/cherry-creek/\">Cherry Creek spotlight</a>."),
    ("Washington Park (Wash Park)", "Classic park-side Denver",
     "Historic bungalows, Denver Squares, and Tudors ringing Washington Park. Suits families and park-first buyers who can pay a premium. Redfin-reported Walk Score 76, Transit Score 58, Bike Score 88 (April–May 2026 data). <strong>Price:</strong> median sale price $1,786,645, all home types, three months ending Oct 2026, down 18.8% year over year (Redfin). <strong>Caveat:</strong> east-side Wash Park and Washington Park West are different price worlds — the Washington Park West median was about $881,000 over the three months through Jul 2026 (Redfin)."),
    ("Highlands / LoHi", "Walkable dining, close to downtown",
     "Victorians and bungalows mixed with newer builds northwest of downtown. Suits younger professionals who want restaurants and walkability; Walk Score around 90 (approximate, spring 2026). <strong>Price:</strong> Highland (including LoHi) single-family median $1,061,325 on 103 sales over the 12 months ending Nov 2026, up 15.0%; condos/townhomes (including most LoHi townhomes) median $705,000 on 71 sales (REcolorado InfoSparks, pulled Dec 18, 2026). <strong>Caveat:</strong> \"Highlands\" medians vary widely by source and boundary — published estimates run from the mid-$600,000s to about $1.08 million — so always ask which boundary and home type a number covers."),
    ("RiNo (River North)", "Art, food, nightlife",
     "A former warehouse district along Larimer, Walnut, and Brighton Boulevard, now lofts, condos, townhomes, murals, breweries, and restaurants. Suits creatives and nightlife-first buyers and renters; the 38th and Blake commuter rail station on the line to Denver International Airport serves the district. <strong>Price:</strong> Five Points (which includes RiNo south of the rail yards — a Five Points boundary, not RiNo-only) condos/townhomes median $435,000 on 102 sales, down 19.4%, median 63 days on market; single-family median $730,000 on 46 sales, 12 months ending Nov 2026 (REcolorado InfoSparks, pulled Dec 18, 2026). <strong>Caveat:</strong> condo/townhome prices fell and homes sat longer, so buyers may have more negotiating room — and resale values have been softer."),
    ("Capitol Hill", "Urban living on a lower entry price",
     "Dense, historic, condo-heavy central Denver near Cheesman Park and downtown. Suits first-time buyers and renters who want walkability over space; Walk Score around 93 (approximate, spring 2026). <strong>Price:</strong> median sale price $383,000 across all home types for the 12 months ending May 31, 2026 (Redfin data via a local guide); condos can start around $300,000 (spring 2026). <strong>Caveat:</strong> older condo buildings can carry HOA and special-assessment risk — check building finances before buying."),
    ("Park Hill", "Space, trees, history",
     "Mature trees, larger lots, and three- and four-bedroom homes near City Park, the Denver Zoo, and the Museum of Nature &amp; Science. Suits families wanting space per dollar; the A Line commuter rail runs along Park Hill's eastern edge. <strong>Price:</strong> single-family median $993,750 in South Park Hill and $695,000 in North Park Hill, 12 months ending Nov 2026 (REcolorado InfoSparks, pulled Dec 18, 2026). <strong>Caveat:</strong> North and South Park Hill are materially different price markets; a single \"Park Hill median\" hides a roughly $300,000 gap in the figures above."),
    ("University Park / Observatory Park", "Quiet, established, near DU",
     "Modest midcentury ranches and cottages mixed with large newer custom homes near the University of Denver. Suits buyers wanting quiet residential streets in south Denver. <strong>Price:</strong> Zillow Home Value Index (typical home value, not a sale median) $1,005,577, up 1.8% year over year, data through Nov 30, 2026; for contrast, Homes.com reported a $1,400,000 all-home median sale price over the prior 12 months as published Oct 21, 2026 — the gap shows how much method matters. No walk/transit score was verified for this guide, so none is published. <strong>Caveat:</strong> original homes and new custom builds are effectively two markets; compare them separately."),
    ("Central Park (formerly Stapleton)", "Planned, family-first, newer homes",
     "A master-planned northeast Denver community on the former Stapleton International Airport site, renamed Central Park in 2020. Suits families wanting newer homes, parks, trails, and town centers, planned with rail transit in one community. <strong>Price:</strong> single-family median $865,000 on 309 sales and condos/townhomes median $490,000 on 183 sales, 12 months ending Nov 2026 (REcolorado InfoSparks, pulled Dec 18, 2026); Redfin's all-home-types median was $582,221 for the three months ending Oct 2026 — lower because it blends in condos/townhomes. <strong>Caveat:</strong> extra carrying costs — a metro district mill levy (68.514 mills certified for 2026) plus a Master Community Association assessment of $58/month for most for-sale homes as of Jan 1, 2026."),
    ("Baker", "Historic, eclectic, South Broadway",
     "1880s–1900s Victorians, Queen Annes, and Denver Squares in a landmark historic district just south of downtown, anchored by the South Broadway (Antique Row / SoBo) corridor. Suits buyers who want character and independent shops; the RTD I-25 &amp; Broadway light rail station is the neighborhood's main transit hub. <strong>Price:</strong> median sale price $530,000 across 311 sales over the prior 12 months, all home types including condos, townhomes, and houses (Naked Denver compilation from Denver assessor and recorded-sales data, updated Aug 29, 2026). <strong>Caveat:</strong> historic-district rules can constrain exterior changes and renovations, and older homes can mean older systems — verify rules and condition per property."),
    ("Platt Park", "Old South Pearl, bungalows, light rail",
     "Victorian houses, Denver Squares, Craftsman bungalows, and newer townhomes near Old South Pearl Street. Suits buyers wanting a walkable main street in south Denver; proximity to Old South Pearl Street and the Broadway/Old South Pearl RTD light rail stop drives demand. <strong>Price:</strong> Zillow Home Value Index (typical home value) $820,877, up 0.4% year over year, updated Oct 31, 2026; Homes.com all-home median sale price $963,500 over the prior 12 months as published Oct 21, 2026. <strong>Caveat:</strong> small lots (the median lot was among the smallest of Denver's higher-priced neighborhoods in the Homes.com comparison) and low sales volume make medians jump month to month."),
]

NB_FAQ = [
    ("What is the best neighborhood in Denver?",
     "There is no single best one, which is why this page is an unranked shortlist of ten, matched to lifestyles. The right answer depends on budget, housing type, and whether you want walkable-urban or space-and-yard. Capitol Hill had the lowest median in this check ($383,000, all home types, 12 months ending May 31, 2026, Redfin data via a local guide); Washington Park had the highest ($1,786,645, all home types, three months ending Oct 2026, Redfin)."),
    ("Why do neighborhood median prices disagree between websites?",
     "Boundaries and home-type mix. A median that blends condos with detached houses, or draws a wider boundary, can differ by hundreds of thousands of dollars from a single-family-only median for the same name. That is why every price on this page keeps its source, time window, and home-type scope attached — compare like with like."),
    ("Which of these neighborhoods are most walkable?",
     "On the scores verified for this guide: Capitol Hill around 93 and Highlands/LoHi around 90 (both approximate, spring 2026), and Washington Park at 76 with a Bike Score of 88 (Redfin-reported, April–May 2026 data). Cherry Creek is highly walkable in its North core. No score was verified for University Park, so none is listed."),
    ("Does buying in a neighborhood guarantee a specific school?",
     "No. In Denver Public Schools, your address guarantees a seat, but it may be a boundary school, one of several schools in an enrollment zone, or a choice-only school you apply to through SchoolChoice. Verify assignment by exact address in the DPS School Finder before buying or renting for a school. See our <a href=\"/best-schools/\">Denver schools guide</a>."),
]

nb_main = (
    hero("Best neighborhoods",
         ["Best neighborhoods", "in Denver"],
         "Ten Denver neighborhoods worth a serious look — presented as an <strong>unranked, guided shortlist</strong>, not a league table. Each one lists who it suits, a sourced price with its window and home-type scope, and the caveat that matters most.",
         ["Cherry Creek", "Washington Park", "Highlands / LoHi", "RiNo", "Capitol Hill",
          "Park Hill", "Central Park"])
    + section("01", "The shortlist — no ranking, on purpose",
              "There is no single \"best\" Denver neighborhood. Read these as matches for a budget and a lifestyle, in no ranked order. Prices were checked Dec 26, 2026, and each keeps its source, window, and scope because medians swing hard with boundary definitions and the mix of condos versus detached homes that happened to close.",
              cards(NEIGHBORHOODS))
    + faq(NB_FAQ)
    + '<div class="wrap">' + sources_note(
        "Neighborhood prices come from Redfin, REcolorado InfoSparks (pulled Dec 18, 2026), Zillow's Home Value Index (a typical-home-value estimate, not a sale median), Homes.com, and a Naked Denver compilation of Denver assessor and recorded-sales data, as labeled on each card. Walk and transit scores are labeled with their source and date; where no score was verified (University Park), none is published. Full source log: research/day4/batch-b-sources.csv in our working files.")
    + "</div>" + CTA)

nb_desc = ("Ten Denver neighborhoods as an unranked guided shortlist — Cherry Creek, Washington Park, "
           "Highlands/LoHi, RiNo, Capitol Hill, Park Hill, University Park, Central Park, Baker, and "
           "Platt Park — with sourced prices, who each suits, and honest caveats. Checked Dec 26, 2026.")
nb_list = itemlist("Best neighborhoods in Denver — guided shortlist", nb_desc,
                   [n for n, _, _ in NEIGHBORHOODS], schema_type="Place")
build("best-neighborhoods", nb_main, nb_desc,
      title="Best Neighborhoods in Denver, CO — Prices & Who Each One Suits | Hello Denver",
      jsonld=nb_list)
clean_jsonld("best-neighborhoods", nb_list, NB_FAQ, "Best Neighborhoods in Denver")

# ---------------------------------------------------------------- schools
ELEMENTARY = [
    ("Polaris Elementary", "Grades 1–5 · Five Points · magnet",
     "<strong>GreatSchools 10/10</strong> (checked Dec 26, 2026). A magnet school solely for highly gifted and talented (HGT) students: enrollment requires a Magnet Eligible designation or formal HGT identification, and there is no kindergarten. Its Niche grade was not verified in this check, so none is published."),
    ("Park Hill Elementary", "Pre-K–5 · 5050 E 19th Ave",
     "<strong>Niche A− · GreatSchools 10/10</strong> (via Homes.com's republication, checked Dec 26, 2026). Reading proficiency 77% and math 75% as republished."),
    ("Steele Elementary", "K–5 · 320 S Marion Parkway · Wash Park area",
     "<strong>Niche A−</strong> (via Homes.com's republication, checked Dec 26, 2026); reading proficiency 75% and math 79% as republished. Its GreatSchools rating was not verified in this check, so none is published."),
    ("Bromwell Elementary", "Pre-K–5 · 2500 E 4th Ave · Cherry Creek",
     "<strong>Niche A−</strong> (via Homes.com's republication, checked Dec 26, 2026); reading proficiency 68% and math 60% as republished. Its GreatSchools rating was not verified from a direct source in this check, so none is published."),
    ("Slavens K-8", "K–8 · 3000 S Clayton St",
     "<strong>Niche A− overall (Academics A)</strong>, checked Dec 26, 2026; state test proficiency 87% reading and 86% math (Colorado 2024–25 testing via Niche). Its GreatSchools rating was not verified in this check, so none is published."),
    ("Willow Elementary", "Pre-K–5 · 8499 Stoll Plz · Central Park",
     "<strong>Niche A− · GreatSchools 9/10</strong> (via Homes.com's republication, checked Dec 26, 2026). Reading proficiency 65% and math 61% as republished."),
]

MIDDLE = [
    ("Morey Middle School", "Grades 6–8 · 840 E 14th Ave · Capitol Hill area",
     "<strong>Niche A · GreatSchools 10/10</strong> (checked Dec 26, 2026). Reading proficiency 86% and math 77% as republished."),
    ("McAuliffe International School", "Grades 6–8 · 2540 Holly St · Park Hill",
     "<strong>Niche A · GreatSchools 10/10</strong> (via Homes.com's republication, checked Dec 26, 2026); reading proficiency 74% and math 73% as republished. It received a 2020 Exemplary High Performing National Blue Ribbon Award."),
    ("Denver School of the Arts (middle grades)", "Grades 6–12 · 7111 Montview Blvd · audition admission",
     "<strong>Niche A</strong> (checked Dec 26, 2026). Admission is by audition into an arts major plus DPS SchoolChoice; it is a choice school with no boundary. Its GreatSchools rating was not verified in this check, so none is published."),
    ("Skinner Middle School", "Grades 6–8 · 3435 W 40th Ave · Highlands area",
     "<strong>Niche A−</strong> (via Homes.com's republication, checked Dec 26, 2026); reading proficiency 64% and math 51% as republished. Its GreatSchools rating was not verified in this check, so none is published."),
    ("DSST: Cedar Middle School", "Charter · grades 6–8 · 150 S Pearl St",
     "Rated <strong>A overall by Local School Directory</strong> (a third-party directory using 2025–26 public data; 65% English and 58% math proficiency) — that is that directory's grade, not a Niche or GreatSchools rating. Its Niche grade and GreatSchools rating were not verified in this check, so neither is published."),
    ("Denver Green School Northfield", "Grades 6–8 · Central Park",
     "<strong>Niche A</strong> as republished by Homes.com (checked Dec 26, 2026). Its GreatSchools rating was not verified in this check, so none is published."),
]

HIGH = [
    ("East High School", "Grades 9–12 · 1600 City Park Esplanade",
     "<strong>Niche A</strong> (via Homes.com's republication, checked Dec 26, 2026); average SAT 1240 and graduation rate 96% as republished. Its GreatSchools rating was not verified in this check, so none is published."),
    ("Northfield High School", "Grades 9–12 · 5500 Central Park Blvd · Central Park · IB",
     "An International Baccalaureate school. <strong>GreatSchools 9/10</strong> as republished by Homes.com (checked Dec 26, 2026). Its Niche grade is reported inconsistently — A in Homes.com's republication versus A+ in a list using Niche's 2027 rankings — so no Niche grade is published here until that conflict is resolved."),
    ("Denver School of the Arts (high grades)", "Grades 6–12 · 7111 Montview Blvd · audition admission",
     "<strong>Niche A</strong> (checked Dec 26, 2026); average SAT 1270 and graduation rate 95% as republished. Admission is by audition. Its GreatSchools rating was not verified in this check, so none is published."),
    ("DSST: Conservatory Green High School", "Charter · grades 9–12 · Central Park",
     "<strong>Niche A overall (Academics A−, Teachers A+)</strong>, checked Dec 26, 2026. Its GreatSchools rating was not verified in this check, so none is published."),
    ("DSST: Cedar High School", "Charter · grades 9–12",
     "<strong>Niche A</strong> per Stacker's list using Niche's 2027 rankings (checked Dec 26, 2026). Its GreatSchools rating was not verified in this check, so none is published."),
    ("DSST: Montview High School", "Charter · grades 9–12",
     "<strong>Niche A</strong> per Stacker's list using Niche's 2027 rankings (checked Dec 26, 2026). Its GreatSchools rating was not verified in this check, so none is published."),
]

SCHOOL_FAQ = [
    ("Are Niche grades and GreatSchools ratings official?",
     "No. Both are third-party composites, not official state ratings. On this page each rating is labeled with its source, and where a rating could not be verified from an accessible source on Dec 26, 2026, it is omitted and the card says so — we do not publish a guessed number."),
    ("Does my Denver address guarantee a specific school?",
     "It guarantees a seat at a Denver Public Schools school, but the form depends on the address: a boundary school assigned to your home, an enrollment zone (a guaranteed spot at one of several schools in the zone), or a choice-only school with no boundary where everyone applies through SchoolChoice. Verify your assignment by exact address and grade in the DPS School Finder before buying or renting for a school."),
    ("How does DPS SchoolChoice work, and when is Round 1?",
     "SchoolChoice lets families apply to any DPS school in the district, not just their boundary or zone school. For 2027–28, Round 1 opened Dec 1, 2026 at 10 a.m. and closes Jan 19, 2027 at 4 p.m.; applications submitted any time in Round 1 are treated identically, with no early-submission priority (Denver Public Schools, checked Dec 26, 2026)."),
    ("Why isn't Challenge School on this list?",
     "Challenge School has a Denver mailing address and is frequently ranked among Colorado's top elementary/middle schools, but it belongs to Cherry Creek School District, not Denver Public Schools — so it is excluded from this DPS list."),
]

schools_main = (
    hero("Best schools",
         ["Best schools", "in Denver"],
         "Top-rated <strong>Denver Public Schools</strong> at each level — six elementary, six middle, and six high schools — with Niche grades and GreatSchools ratings labeled by source, and omitted where they could not be verified.",
         ["Polaris Elementary", "Park Hill Elementary", "Morey Middle School",
          "McAuliffe International", "East High School", "Northfield High School"])
    + section("01", "Elementary schools",
              "Niche grades and GreatSchools ratings are third-party composites, not official state ratings. Ratings were checked Dec 26, 2026 via Homes.com school pages (which republish Niche grades and GreatSchools ratings), Niche, GreatSchools, or Zillow's GreatSchools display, as noted on each card.",
              cards(ELEMENTARY))
    + section("02", "Middle schools", "", cards(MIDDLE), sid="middle")
    + section("03", "High schools", "", cards(HIGH), sid="high")
    + section("04", "How enrollment actually works in Denver",
              "",
              "<p>Every K–12 student in Denver is guaranteed a seat at a Denver Public Schools school, but the guarantee works differently by address: a <strong>boundary school</strong> (one neighborhood school assigned to the home address), an <strong>enrollment zone</strong> (a guaranteed spot at one of several schools in the zone), or a <strong>choice-only school</strong> (no boundary or zone; everyone applies via SchoolChoice). SchoolChoice lets families apply to any DPS school in the district, not just their boundary or zone school.</p>"
              "<p>For 2027–28, Round 1 of SchoolChoice opened <strong>Dec 1, 2026 at 10 a.m.</strong> and closes <strong>Jan 19, 2027 at 4 p.m.</strong>; applications submitted any time in Round 1 are treated identically, with no early-submission priority. Families find their assigned boundary school or enrollment zone by entering their home address and grade in the DPS School Finder.</p>"
              "<p><strong>Verify by exact address before you buy or rent for a school.</strong> In Denver, an address guarantees a seat, but the specific school is often an application decision — especially in enrollment zones and for magnet and charter schools. Pair this page with our <a href=\"/best-neighborhoods/\">Denver neighborhoods shortlist</a>.</p>",
              sid="enrollment")
    + faq(SCHOOL_FAQ)
    + '<div class="wrap">' + sources_note(
        "Ratings checked Dec 26, 2026 via Homes.com (republishing Niche grades and GreatSchools ratings), Niche, GreatSchools, and Zillow's GreatSchools display, as labeled per school; DSST: Cedar Middle School's A is from Local School Directory (2025–26 public data), not Niche or GreatSchools. Enrollment and SchoolChoice details are from Denver Public Schools. Where a rating was not verified — including Northfield High School's conflicting Niche grade (A versus A+) — it is omitted rather than guessed. Full source log: research/day4/batch-b-sources.csv in our working files.")
    + "</div>" + CTA)

sc_desc = ("Top-rated Denver Public Schools: six elementary, six middle, and six high schools with "
           "source-labeled Niche grades and GreatSchools ratings, plus how DPS boundary, enrollment-zone, "
           "and SchoolChoice enrollment works. Checked Dec 26, 2026.")
sc_names = [n for n, _, _ in ELEMENTARY + MIDDLE + HIGH]
sc_list = itemlist("Best schools in Denver (Denver Public Schools)", sc_desc, sc_names,
                   schema_type="School")
build("best-schools", schools_main, sc_desc,
      title="Best Schools in Denver, CO — Elementary, Middle & High School Ratings | Hello Denver",
      jsonld=sc_list)
clean_jsonld("best-schools", sc_list, SCHOOL_FAQ, "Best Schools in Denver")

# ---------------------------------------------------------------- cherry creek
CC_CARDS = [
    ("Cherry Creek North", "The 16-block open-air district",
     "Cherry Creek North is the 16-block open-air shopping and dining district roughly bounded by University Boulevard, Steele Street, 1st Avenue, and 3rd Avenue: curated boutiques, galleries, jewelers, home-goods stores, spas and salons, and destination restaurants in a tree-lined, walkable grid, maintained by a business improvement district."),
    ("Cherry Creek Shopping Center", "The enclosed mall, across 1st Avenue",
     "Across 1st Avenue from Cherry Creek North sits the Cherry Creek Shopping Center, the enclosed mall anchored by Nordstrom, Neiman Marcus, and Macy's, with luxury brands such as Louis Vuitton, Tiffany &amp; Co., and Burberry. On scale, treat counts as guide estimates, not official totals: one guide puts Cherry Creek North plus the shopping center at over 400 shops, galleries, and restaurants combined; another counts 300+ in Cherry Creek North alone and 160+ stores in the mall."),
    ("Homes and prices", "Two markets under one median",
     "Upscale condos and townhomes concentrate near the retail core, with detached single-family homes on residential streets south and east of the core. <strong>Median sale price about $1,649,537, all home types, three months ending Sep 2026</strong>, up 35.2% year over year, with 42 sales in September and a median 67 days on market (Redfin, checked Oct 13, 2026). The 2026 price bands tell the real story: entry-level Cherry Creek North condos roughly $500,000–$900,000, move-up condos/townhomes $900,000–$2 million, and detached single-family $1.5 million–$4 million+ for renovated pre-war homes and new custom builds. Small sales volume means the median swings with the condo/house mix each quarter, and Redfin draws its own Cherry Creek boundary. Compare with the wider <a href=\"/denver-housing-market/\">Denver housing market</a> and our <a href=\"/real-estate/\">Denver real estate section</a>."),
    ("Cherry Creek Trail", "Paved path along the southern edge",
     "The Cherry Creek Trail is a paved multi-use path following the creek along the neighborhood's southern edge, connecting to Confluence Park downtown (about 3 miles) in one direction and southeast toward Cherry Creek State Park in the other, and it doubles as a bike commute option to downtown. Guides disagree on the trail's total length because they measure different segments, so no single total is stated here. Downtown is about 10–15 minutes by car without traffic; RTD serves the area by bus rather than rail."),
    ("Schools", "Denver Public Schools — verify by address",
     "The neighborhood is in <strong>Denver Public Schools</strong> — not Cherry Creek School District. Bromwell Elementary (2500 E 4th Ave, Niche A−, checked Dec 26, 2026) sits inside the neighborhood. Middle and high school assignments follow DPS boundaries and enrollment zones and vary by exact address; guides name different schools as relevant, which is exactly why you should <strong>verify by exact address in the DPS School Finder</strong> rather than rely on one promised feeder path. See our <a href=\"/best-schools/\">Denver schools guide</a>."),
    ("The honest caveats", "Price, parking, construction, name confusion",
     "Price first: this is among Denver's most expensive neighborhoods. Expect traffic and parking pressure around the retail core and mall (a general caveat — no sourced traffic count was verified for this guide), ongoing infill construction in Cherry Creek North since 2020 with more in review as of Apr 2026, and the three-way name confusion explained below."),
]

CC_DISTINCTION = [
    ("Cherry Creek, the neighborhood (Denver)", "This spotlight",
     "A City and County of Denver neighborhood roughly three miles southeast of downtown, generally bounded by East 6th Avenue (north), Colorado Boulevard (east), the Cherry Creek channel (south), and University Boulevard (west). Its students attend Denver Public Schools."),
    ("Cherry Creek State Park (Aurora)", "Not in the neighborhood",
     "A 4,200-acre state park at 4201 South Parker Road, Aurora, CO 80014, anchored around an 880 surface-acre reservoir with 35 miles of trails (Colorado Parks and Wildlife). It sits southeast of the neighborhood, reached via the Cherry Creek Trail — but it is not in the neighborhood."),
    ("Cherry Creek School District (not Denver)", "A different district entirely",
     "Cherry Creek School District 5, headquartered at 4700 South Yosemite Street, Greenwood Village, serves portions of Aurora and Centennial (its majority), plus Foxfield, Glendale, most of Cherry Hills Village, and portions of Greenwood Village and Englewood in western Arapahoe County. A Cherry Creek neighborhood address in Denver does <strong>not</strong> put a student in Cherry Creek School District."),
]

CC_FAQ = [
    ("Is Cherry Creek in Denver, and which school district serves it?",
     "Yes — Cherry Creek is a City and County of Denver neighborhood about three miles southeast of downtown, and it is served by Denver Public Schools, not Cherry Creek School District. Bromwell Elementary sits inside the neighborhood; verify middle and high school assignment by exact address in the DPS School Finder."),
    ("What is the difference between Cherry Creek North and the Cherry Creek mall?",
     "Cherry Creek North is the 16-block open-air district of boutiques, galleries, and restaurants roughly bounded by University Boulevard, Steele Street, 1st Avenue, and 3rd Avenue. Across 1st Avenue is the Cherry Creek Shopping Center, the enclosed mall anchored by Nordstrom, Neiman Marcus, and Macy's."),
    ("How much do homes cost in Cherry Creek?",
     "The median sale price was about $1,649,537 across all home types for the three months ending Sep 2026 (Redfin, checked Oct 13, 2026), but that blends entry condos at roughly $500,000–$900,000 with detached homes at roughly $1.5 million–$4 million+. Small sales volume makes the median swing, so shop by segment, not by the headline number."),
    ("Is Cherry Creek State Park in the Cherry Creek neighborhood?",
     "No. Cherry Creek State Park is a 4,200-acre park at 4201 South Parker Road in Aurora, southeast of the neighborhood and reached via the Cherry Creek Trail. It shares the creek's name, not the neighborhood's location."),
]

cc_main = (
    hero("Neighborhood spotlight",
         ["Cherry Creek,", "Denver"],
         "Denver's polished shopping-and-dining neighborhood, three miles southeast of downtown — Cherry Creek North's 16 open-air blocks, the enclosed mall across 1st Avenue, and homes from entry condos to $4 million+ custom builds. Part of our <a href=\"/best-neighborhoods/\">Denver neighborhoods shortlist</a>.",
         ["Cherry Creek North", "Cherry Creek Shopping Center", "Cherry Creek Trail",
          "Bromwell Elementary", "Denver Public Schools"])
    + section("01", "Cherry Creek, up close",
              "Generally bounded by East 6th Avenue (north), Colorado Boulevard (east), the Cherry Creek channel (south), and University Boulevard (west). Prices checked Dec 26, 2026, with source, window, and scope kept on every number.",
              cards(CC_CARDS))
    + section("02", "Do not confuse: three different \"Cherry Creeks\"",
              "The name does triple duty around Denver, and mixing them up leads to wrong assumptions — especially about schools.",
              cards(CC_DISTINCTION), sid="distinction")
    + faq(CC_FAQ)
    + '<div class="wrap">' + sources_note(
        "Boundaries, retail, trail, and transit details are from Denver neighborhood guides checked Dec 26, 2026, as logged in research/day4/batch-b-sources.csv; retail counts are guide estimates, presented as approximate and attributed, not official totals. The median is Redfin's (all home types, three months ending Sep 2026, checked Oct 13, 2026); price bands are 2026 reporting. Trail total-length figures conflict by segment definition, so no single total is published. State park facts are from Colorado Parks and Wildlife; Bromwell Elementary's Niche A− was checked Dec 26, 2026.")
    + "</div>" + CTA)

cc_desc = ("Cherry Creek, Denver: Cherry Creek North vs. the Cherry Creek Shopping Center, sourced home "
           "prices and housing types, the Cherry Creek Trail, Denver Public Schools (Bromwell Elementary), "
           "and how the neighborhood differs from Cherry Creek State Park and Cherry Creek School District. "
           "Checked Dec 26, 2026.")
cc_list = itemlist("Cherry Creek, Denver — neighborhood spotlight", cc_desc,
                   ["Cherry Creek North", "Cherry Creek Shopping Center", "Cherry Creek Trail",
                    "Bromwell Elementary"], schema_type="Place")
build("cherry-creek", cc_main, cc_desc,
      title="Cherry Creek, Denver, CO — Homes, Prices & Neighborhood Guide | Hello Denver",
      jsonld=cc_list)
clean_jsonld("cherry-creek", cc_list, CC_FAQ, "Cherry Creek, Denver")

print("counts: neighborhoods", len(NEIGHBORHOODS),
      "| schools", len(ELEMENTARY), "+", len(MIDDLE), "+", len(HIGH),
      "| cherry-creek cards", len(CC_CARDS), "+", len(CC_DISTINCTION))
