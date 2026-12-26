#!/usr/bin/env python3
"""Batch D (Day 4, Dec 26, 2026): build 5 living-in-Denver pages from
research/day4/batch-d-living.md + batch-d-sources.csv only.
Secondary/conflicted facts are labeled in copy or omitted, per research flags."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pagekit import ROOT, BROKER, CTA, hero, section, cards, faq, sources_note, build, itemlist

def preclean(slug):
    """Skeleton pages carry extra Lakewood JSON-LD blocks after the first
    (pagekit replaces only the first); drop the extras. moving-to-denver
    skeleton has no <main> wrapper; add one around hero..footer."""
    p = ROOT / slug / "index.html"
    t = p.read_text()
    blocks = list(re.finditer(r'\s*<script type="application/ld\+json">.*?</script>', t, flags=re.S))
    for m in reversed(blocks[1:]):
        t = t[:m.start()] + t[m.end():]
    if "<main>" not in t:
        t = t.replace("</header>", "</header>\n<main>", 1)
        t = t.replace("<footer>", "</main>\n<footer>", 1)
    p.write_text(t)

def faq_jsonld(pairs):
    strip = lambda s: re.sub(r"<[^>]+>", "", s)
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": strip(a)}}
                           for q, a in pairs]}

def note(text):
    return f'<div class="race-box">{text}</div>'

# ---------------------------------------------------------------- things to do
def things():
    museums = cards([
        ("Denver Art Museum", "Golden Triangle / downtown",
         "Open six days a week, closed Wednesdays, Thanksgiving, and Christmas Day: Sun/Mon/Thu/Fri/Sat 10 a.m.–5 p.m., Tue 10 a.m.–8 p.m. Members get in free, and visitors 18 and under are free every day. SCFD Free Days run several times a year but do not include ticketed exhibitions. Adult prices: secondary listings checked Sep–Dec 2026 reported Colorado-resident adult $22 weekday / $25 peak and non-resident $27 / $30 — confirm on the museum site before you go."),
        ("Denver Museum of Nature & Science", "City Park · 2001 Colorado Blvd",
         "Open daily 9 a.m.–5 p.m. and most Fridays until 9 p.m.; last entry 60 minutes before close; closed Dec 25. Ages 0–2 need no ticket and members are free. Prices: secondary sources citing the museum pricing page in Dec 2026 reported adult $27.95, youth 3–18 $20.95, senior 65+ $23.95 — confirm before buying."),
        ("Downtown Aquarium Denver", "700 Water Street, near the South Platte River",
         "Exhibits Mon–Thu 10 a.m.–8 p.m., Fri–Sat 10 a.m.–9 p.m., Sun 10 a.m.–8 p.m.; the restaurant opens at 11 a.m. The aquarium's own pages we checked do not print admission; a secondary source checked Dec 4, 2026 said CityPASS listed box-office adult $29.99 and child $23.99, age 2 and under free — treat that as a listing, not an official price."),
        ("Molly Brown House Museum", "Capitol Hill · 1340 Pennsylvania Street",
         "A Victorian home built in 1889 telling Margaret “Molly” Brown's story. Ticket and plan pages list hours Wed–Sun 10 a.m.–5 p.m., Thu until 7 p.m., last entry one hour before closing (one FAQ snippet said Tue–Sun, so check the day you plan). Guided tours including taxes/fees: Colorado resident adult 19–69 $19.84, CO senior 70+ $17.63, CO junior 6–18 $13.23, non-resident adult $22.04, non-resident senior $19.84, age 5 and under free. Advance purchase is encouraged; tours often sell out."),
        ("Meow Wolf Denver — Convergence Station", "1338 1st Street",
         "An immersive art experience by 350+ artists across four floors, open 7 days a week with varying hours. Official tickets page: General Admission starting at $37, kids $30 and up; Anytime Admission starting at $51, kids $44 and up. Prices are date- and time-based."),
    ])
    outdoors = cards([
        ("Denver Botanic Gardens, York Street", "1007 York Street, near Cheesman/Congress Park",
         "Timed entry — reserve in advance. Official ticket prices: adults $16.25; seniors 65+ and military with ID $12.50; children 3–15 and students with ID $12; age 2 and under free; members free. Public events such as Blossoms of Light are ticketed separately."),
        ("Denver Zoo Conservation Alliance", "City Park · 2300 Steele St",
         "The zoo in City Park. Daytime details here are from secondary sources citing zoo pages Oct–Dec 2026, so recheck denverzoo.org before you go: 80 acres, 2,500+ animals, typically 9 a.m.–4 p.m. daily, closed Thanksgiving and Christmas Day, online timed tickets required, free parking, adult 16–64 $27, senior 65+ $24, youth 3–15 $19, age 2 and under free with a complimentary ticket."),
        ("Coors Field and Ball Arena", "LoDo / downtown",
         "Coors Field (2001 Blake St), home of the Colorado Rockies: Visit Denver says public tours run year-round at roughly 80 minutes. Tour prices and times from secondary sources citing Rockies/MLB in Sep–Nov 2026: Mon–Sat tours, about one mile from Gate D, offseason noon and 2 p.m., adult $36, senior 55+ $21, child under 17 $11, age 2 and under free — confirm before booking. Ball Arena (1000 Chopper Circle) is home to the Nuggets and Avalanche; ticketed events only, and parking pricing is dynamic on event nights."),
        ("Red Rocks Park and Amphitheatre — nearby, not in Denver", "Morrison · 18300 W. Alameda Parkway",
         "Worth the drive, but label it honestly: this is in Morrison, west of Denver. The park is open one hour before sunrise to one hour after sunset daily; admission and parking are free to visit the park, amphitheatre, Visitor Center, and Trading Post, though event days may require a ticket and amphitheatre access depends on scheduled events. Visitor Center 7 a.m.–7 p.m. Mar–Oct, 8 a.m.–4 p.m. Nov–Feb; Trading Post 9 a.m.–6 p.m. Mar–Oct, 9 a.m.–5 p.m. Nov–Feb; on event days both open until approximately 2 p.m., subject to change."),
    ])
    downtown = cards([
        ("Denver Union Station", "LoDo · 1701 Wynkoop Street",
         "A working RTD/Amtrak hub with the Great Hall, restaurants, bars, shops, Tattered Cover, and the Crawford Hotel upstairs; the current building opened in 1914 and reopened in its current form in 2014. Secondary guides say the Great Hall is free to walk into; shops and restaurants charge separately."),
        ("16th Street and the 16th Street FreeRide", "Downtown, Union Station to Wade Blank Civic Center Station",
         "Downtown's spine, and the easiest free ride in the city: RTD's FreeRide is free, no ticket or fare, fully electric, running early morning to late night every 4–12 minutes depending on the time of day. RTD renamed the Free MallRide to the 16th Street FreeRide on Jun 6, 2025, matching the city's rebranding of the 16th Street Mall to “16th Street.”"),
        ("Larimer Square", "1400 block of Larimer Street, downtown/LoDo edge",
         "Victorian buildings housing specialty boutiques and chef-driven restaurants — Visit Denver examples included Rioja, Osteria Marco, Tamayo, Ocean Prime, Comedy Works Downtown, and Little Blue Pigeon Bookstore. Free to stroll; dining, shopping, and entertainment cost extra."),
        ("RiNo Art District murals", "River North, northeast of downtown",
         "Outdoor mural alleys near Larimer/Walnut/Blake and Denver Central Market. A secondary guide citing district pages in Dec 2026 said the RiNo mural map numbers 112 murals, with more being inventoried. Outdoor murals are street and alley viewing; exhibitions and events vary in price."),
        ("Colorado State Capitol", "Capitol Hill / Civic Center · 200 E. Colfax Ave",
         "Free guided tours Mon–Fri on the hour 10 a.m.–3 p.m., first-come first-served, limited to 30 people, about one hour including the dome observation area. The building is open Mon–Fri 7:30 a.m.–5 p.m. and closed weekends and most federal/state holidays; self-guided dome tours are not permitted. Plan this one on a weekday — it is not a weekend interior option."),
        ("Cherry Creek", "Southeast of downtown",
         "Cherry Creek North, the outdoor boutique/gallery/restaurant district, plus the enclosed Cherry Creek Shopping Center across 1st Avenue: together 300+ stores, 75 cafes/restaurants, 50 spas/salons, and five hotels per Visit Denver. Free to browse; parking, dining, and shopping cost extra. More in our <a href=\"/cherry-creek/\">Cherry Creek guide</a>."),
    ])
    faqs = [
        ("What can you do in Denver for free?",
         "Walk into Denver Union Station's Great Hall (per secondary guides), ride the 16th Street FreeRide, stroll Larimer Square and Cherry Creek, view RiNo's outdoor murals, and take a free weekday Capitol tour. Red Rocks park admission and parking are free too — but it is nearby in Morrison, not in Denver."),
        ("Which Denver attractions need tickets booked ahead?",
         "Denver Botanic Gardens uses timed entry and advises reserving in advance. Secondary sources say the zoo requires online timed tickets. Molly Brown House tours often sell out, so advance purchase is encouraged there as well."),
        ("Are Denver museum prices on this page official?",
         "Some are and some are labeled. Botanic Gardens, Molly Brown House, and Meow Wolf prices come from official pages. Denver Art Museum, Museum of Nature & Science, zoo, aquarium, and Coors Field tour prices are labeled as secondary listings in the cards above — confirm on the venue's own site before you go."),
        ("Is Red Rocks in Denver?",
         "No. Red Rocks Park and Amphitheatre is in Morrison, west of Denver. It earns its place on this list, but we label it nearby rather than pretending it is in the city."),
        ("What is on this weekend?",
         "See <a href=\"/things-to-do-this-weekend/\">things to do in Denver this weekend</a> for dated listings; this page is the evergreen list."),
    ]
    main = "\n".join([
        hero("Guide · Things to do", ["Things to do", "in Denver"],
             "Fifteen evergreen Denver attractions — museums, the zoo and gardens, free downtown strolls, and one famous neighbor in Morrison, labeled as nearby. Hours and prices checked Dec 26, 2026; secondary prices are labeled as secondary.",
             ["Denver Art Museum", "Botanic Gardens", "Union Station", "16th Street FreeRide", "RiNo murals", "Red Rocks (nearby)", "Cherry Creek"]),
        section("01", "Museums and indoor days", "Five indoor picks, from the Golden Triangle to Convergence Station.", museums),
        section("02", "Gardens, zoo, ballparks — and Red Rocks", "City Park anchors plus the Morrison amphitheatre everyone asks about.", outdoors, sid="outdoors"),
        section("03", "Downtown, mostly free", "The stroll-and-look list: station, square, murals, Capitol, Cherry Creek.", downtown, sid="downtown"),
        faq(faqs),
        '<section class="block wrap">' + sources_note(
            "Sources checked Dec 26, 2026: denverartmuseum.org, dmns.org, botanicgardens.org, denverzoo.org, downtownaquariumdenver.com, rtd-denver.com, visitdenver.com, redrocksonline.com, ballarena.com, content.leg.colorado.gov, mollybrown.org, and meowwolf.com. Where an official page did not print a price or hours, the card says so and labels the figure as a secondary listing (Denver Art Museum and Museum of Nature &amp; Science adult prices, zoo daytime hours/prices, aquarium admission via a CityPASS listing, Coors Field tour prices, the RiNo mural count, and Union Station details). Molly Brown House hours conflict between its ticket pages (Wed–Sun) and one FAQ snippet (Tue–Sun); we follow the ticket pages and say so. Full source log: research/day4/batch-d-sources.csv in the preview repo.") + "</section>",
        CTA,
    ])
    names = ["Denver Art Museum", "Denver Museum of Nature & Science", "Downtown Aquarium Denver",
             "Molly Brown House Museum", "Meow Wolf Denver", "Denver Botanic Gardens York Street",
             "Denver Zoo Conservation Alliance", "Coors Field and Ball Arena",
             "Red Rocks Park and Amphitheatre", "Denver Union Station", "16th Street FreeRide",
             "Larimer Square", "RiNo Art District", "Colorado State Capitol", "Cherry Creek"]
    preclean("things-to-do-in-denver")
    build("things-to-do-in-denver", main,
          "15 evergreen things to do in Denver, CO, checked Dec 26, 2026: Denver Art Museum, Museum of Nature & Science, Botanic Gardens, zoo, Union Station, 16th Street FreeRide, RiNo murals, Capitol tours, Cherry Creek, and Red Rocks nearby in Morrison. Secondary prices labeled.",
          title="Things to Do in Denver, CO — Museums, Zoo, Gardens & Free Downtown | Hello Denver",
          jsonld=itemlist("Things to do in Denver", "15 evergreen Denver attractions checked Dec 26, 2026.", names))

# ---------------------------------------------------------------- weekend
def weekend():
    both = cards([
        ("Zoo Lights — Denver Zoo", "Sat Dec 26, 4:30–10 p.m. · Sun Dec 27, 4:30–9 p.m. · 2300 Steele St, City Park",
         "Select nights Nov 23, 2026–Jan 3, 2027, closed Thanksgiving and Christmas Day, so both weekend nights are covered. A timed ticket is required for every guest. Price flag: earlier secondary lists put Dec 26–30 at a standard $29.95 adult/senior, but multiple later Dec 2026 sources citing the zoo calendar put Dec 26–27 at peak pricing — $32.95 adult/senior, $22.95 youth, age 2 and under free, members save 10%. Recheck the official zoo calendar before buying; do not count on the lower figure."),
        ("Blossoms of Light — Denver Botanic Gardens, York Street", "Sat–Sun Dec 26–27, 4:30–9 p.m. · 1007 York Street",
         "Runs Nov 20, 2026–Jan 10, 2027, closed Nov 26 and Dec 25, 2026. Plan-ahead pricing varies by date and time; the Gardens' Nov 3, 2026 press release said adult tickets start at $20.50 for members / $24 for nonmembers, with senior/child discounts and age 2 and under free."),
        ("Trail of Lights — Chatfield Farms (nearby in Littleton)", "Sat–Sun Dec 26–27, 5–8:30 p.m. · Denver Botanic Gardens Chatfield Farms, Littleton",
         "Nearby, not in Denver — plan the drive. Runs Nov 21, 2026–Jan 3, 2027, closed Nov 26, Nov 30, Dec 1, Dec 7, Dec 8, and Dec 25, 2026. Per the Gardens' press release, adult tickets start at $14.50 for members / $17 for nonmembers."),
        ("Mile High Tree and Mile High Drone Shows", "Sat–Sun Dec 26–27 · Tivoli Quad, Auraria Campus",
         "Note the 2026 location: Tivoli Quad on the Auraria Campus, not Civic Center Park. Tree admission is free, with light/music shows every 15 minutes during open hours; Visit Denver's blog (updated Nov 30, 2026) lists tree hours 5–10 p.m. Nov 20–Dec 31, 2026. Drone shows run nightly at 7 p.m. Nov 20–Dec 31, 2026 with about 600 drones; prime viewing is Tivoli Quad and Sculpture Park, and weather may affect the schedule."),
        ("City and County Building Holiday Lights", "Sat–Sun Dec 26–27 · 1437 Bannock St, Civic Center",
         "The city's official events listing explicitly included Dec 26, 2026: 8-minute light/music shows at 5:45 p.m. and 6:45 p.m., with static lights between shows and until 10:45 p.m. through the end of Stock Show on Jan 24, 2027. There are no music/light shows on Monday evenings (static only); Sunday Dec 27 falls under the nightly wording."),
        ("McGregor Skate — McGregor Square", "Sat Dec 26, 11 a.m.–9 p.m. · Sun Dec 27, 11 a.m.–6 p.m. · 1901 Wazee Street, LoDo",
         "Open Nov 27, 2026–Jan 31, 2027, closed Dec 24–25, so both days are covered. Official pricing: adult skate rental + admission $16, child $10, admission only $7, senior 65+ free, child under 2 free, military rental + admission $7 with ID. One honest flag: the same official page's FAQ says admission-only is $6, while its pricing section says $7 — confirm at booking. Reservations are encouraged; walk-ups are limited."),
        ("Magical Winter Nights and Mythic Creatures — Museum of Nature & Science", "Sat–Sun Dec 26–27 · City Park",
         "An after-hours, self-guided winter experience running Nov 25, 2026–Jan 2, 2027; the museum was closed Dec 25, so both weekend days are covered. One ticket includes Magical Winter Nights plus admission to <em>Mythic Creatures: Dragons, Unicorns &amp; Mermaids</em>; members save $5. Price is secondary-sourced: adult $24.95, youth $19.95, senior $21.95 — confirm on dmns.org. Note adjusted hall hours through Jan 2027; some halls are closed all day or close at 3 p.m."),
    ])
    stage = cards([
        ("The Nutcracker — Colorado Ballet", "Sat Dec 26, 1 p.m. and 6:30 p.m. · Sun Dec 27, 1 p.m. · Ellie Caulkins Opera House, 1385 Curtis Street",
         "The official Colorado Ballet release (Oct 21, 2026) lists the run Nov 28–Dec 27, 2026, with these exact weekend performances; Sunday is closing day. Tickets start at $40."),
        ("A Christmas Carol — Denver Center Theatre Company", "Sat–Sun Dec 26–27 · Wolf Theatre, 14th and Curtis",
         "Official DCPA pages confirm the run Nov 25–Dec 27, 2026 at the Wolf Theatre — closing weekend. Performance times and prices are secondary-sourced: Sat Dec 26 and Sun Dec 27 at 1:30 p.m. and 7 p.m., tickets $41–$195 plus an 18% service fee, about 2 hours with intermission, recommended ages 6+. Verify on the official show page, and do not use resale prices."),
        ("ELF The Musical — Buell Theatre", "Sat–Sun Dec 26–27 · 1350 Curtis Street",
         "The official DCPA show page lists Dec 22–27, 2026 at the Buell Theatre. Estimated run time 2 hours 30 minutes including a 15-minute intermission; ticket prices $53.00–$165.00 base (inclusive of 10% city seat tax) plus an 18% service fee. A Sun Dec 27, 1 p.m. performance with ASL, audio description, and open captioning was listed on DCPA's events system."),
    ])
    sunday = cards([
        ("Denver Nuggets vs Indiana Pacers — Ball Arena", "Sun Dec 27, 6 p.m. MT · 1000 Chopper Circle",
         "Sunday only — there is no Nuggets home game on Sat Dec 26. The time and venue come from a Ticketmaster listing rather than an official team page, so confirm before you plan around it; we are not listing a price, since the only prices found were resale."),
    ])
    faqs = [
        ("What weekend is this page for?",
         "Only the weekend of Sat Dec 26, 2026–Sun Dec 27, 2026. It goes stale after Dec 27, 2026 — several listings above close that Sunday. For any other weekend, start from <a href=\"/things-to-do-in-denver/\">things to do in Denver</a> and check the venue."),
        ("Is the Denver Christkindlmarket still open?",
         "No. It ended Dec 23, 2026, so it is not on this weekend's list."),
        ("Can we skate at Skyline Park?",
         "No. The Downtown Denver Rink at Skyline Park is closed for 2026–27 redevelopment. McGregor Skate in LoDo is the skating option verified for this weekend."),
        ("Where is the Mile High Tree in 2026?",
         "Tivoli Quad on the Auraria Campus — not Civic Center Park. Admission is free, and the drone show is at 7 p.m. nightly through Dec 31, 2026, weather permitting."),
        ("Why do some prices have flags?",
         "Because the official page did not confirm them. Zoo Lights peak pricing and the Magical Winter Nights and A Christmas Carol figures come from secondary sources, and McGregor Skate's own page disagrees with itself on admission-only ($7 pricing section vs $6 FAQ). Each card says so plainly."),
    ]
    main = "\n".join([
        hero("Weekend of Dec 26, 2026–Dec 27, 2026", ["Things to do", "this weekend"],
             "For the weekend of <strong>Sat Dec 26, 2026–Sun Dec 27, 2026</strong> only: 11 verified listings — holiday lights both nights, three closing-weekend stage shows, Sunday Nuggets, and LoDo skating. This page goes stale after Dec 27, 2026.",
             ["Zoo Lights", "Blossoms of Light", "Mile High Tree", "The Nutcracker", "ELF The Musical", "Nuggets Sun 6 p.m.", "McGregor Skate"]),
        section("01", "Both days: lights, skating, and the museum at night",
                "Seven listings covering Sat Dec 26 and Sun Dec 27, 2026. Trail of Lights is nearby in Littleton and labeled that way.", both),
        section("02", "Both days: closing-weekend stage",
                "All three productions end Sun Dec 27, 2026.", stage, sid="stage"),
        section("03", "Sunday only", "One game, Sun Dec 27, 2026.", sunday, sid="sunday"),
        section("04", "Not this weekend — save the trip",
                "Two popular stops are done or closed, and two more are not options this weekend.",
                cards([
                    ("Denver Christkindlmarket — ended", "Closed for the season",
                     "The Christkindlmarket ended Dec 23, 2026. It will not be open Dec 26–27."),
                    ("Downtown Denver Rink at Skyline Park — closed", "Closed for 2026–27 redevelopment",
                     "No skating at Skyline Park this season. McGregor Skate (above) is the verified alternative for this weekend."),
                    ("Also not on the list", "Avalanche and the Capitol",
                     "The Avalanche are away at Anaheim on Sun Dec 27, 2026, so there is no home game; and Colorado State Capitol interior tours are weekday-only, so no weekend tour."),
                ]), sid="not-this-weekend"),
        faq(faqs),
        '<section class="block wrap">' + sources_note(
            "Dated page: every listing was verified for Sat Dec 26, 2026–Sun Dec 27, 2026 and checked Dec 26, 2026; treat it as expired after Dec 27, 2026. Sources: denverzoo.org, botanicgardens.org (including its Nov 3, 2026 holiday press release), visitdenver.com, denvergov.org events, coloradoballet.org, denvercenter.org, mcgregorsquare.com, dmns.org, and a Ticketmaster listing for the Nuggets game time. Flagged in the cards: Zoo Lights peak pricing (secondary sources citing the zoo calendar, conflicting with earlier standard-price lists), A Christmas Carol times/prices and Magical Winter Nights prices (secondary), McGregor Skate admission-only price ($7 vs $6 on the same official page), and the Nuggets time (Ticketmaster, not a team page; no price listed). Full source log: research/day4/batch-d-sources.csv in the preview repo.") + "</section>",
        CTA,
    ])
    names = ["Zoo Lights", "Blossoms of Light", "Trail of Lights at Chatfield Farms",
             "Mile High Tree and Mile High Drone Shows", "City and County Building Holiday Lights",
             "McGregor Skate", "Magical Winter Nights and Mythic Creatures",
             "The Nutcracker (Colorado Ballet)", "A Christmas Carol (Denver Center Theatre Company)",
             "ELF The Musical", "Denver Nuggets vs Indiana Pacers"]
    preclean("things-to-do-this-weekend")
    build("things-to-do-this-weekend", main,
          "Things to do in Denver this weekend, Dec 26, 2026–Dec 27, 2026: 11 verified listings — Zoo Lights, Blossoms of Light, Trail of Lights (Littleton), Mile High Tree, Nutcracker, ELF, Nuggets Sunday, McGregor Skate. Christkindlmarket ended Dec 23; Skyline rink closed.",
          title="Things to Do in Denver This Weekend — Dec 26, 2026–Dec 27, 2026 | Hello Denver",
          jsonld=itemlist("Things to do in Denver this weekend, Dec 26, 2026–Dec 27, 2026",
                          "11 verified listings for Sat Dec 26, 2026–Sun Dec 27, 2026.", names, schema_type="Event"))

# ---------------------------------------------------------------- moving
def moving():
    glance = cards([
        ("Population", "U.S. Census Bureau QuickFacts",
         "Denver city's population estimate was 740,613 on Jul 1, 2025, up from 715,522 in the 2020 Census (Apr 1, 2020). That is the city, not the wider metro."),
        ("Elevation", "The Mile High City, with a caveat",
         "Denver is commonly cited as exactly 5,280 feet above sea level at a benchmark on the State Capitol steps, with city elevation ranging roughly 5,130–5,690 feet. Our source for that figure was secondary, so treat the exact benchmark number as commonly cited rather than officially confirmed here — either way, plan on the altitude tips below."),
        ("Where people land", "Neighborhoods pointer",
         "This page does not rank neighborhoods. Start with our <a href=\"/best-neighborhoods/\">best Denver neighborhoods guide</a> and <a href=\"/best-schools/\">best schools guide</a>; names you will hear early include LoDo, RiNo, Capitol Hill, City Park, Golden Triangle, and Cherry Creek."),
    ])
    climate = cards([
        ("Temperature normals (1991–2020)", "NOAA/NWS, Denver International Airport unless noted",
         "Average high: 44.0°F in December and 44.6°F in January, up to 89.9°F in July. Average low: 18.4°F in December and 18.7°F in January, up to 60.2°F in July. Cold nights, mild-ish winter days, hot summer afternoons."),
        ("Precipitation and snow normals", "Observing sites differ — read the fine print",
         "Annual precipitation normal is 14.48 inches. Annual snowfall normal is 49.0 inches in the Stapleton/Central Park series; observing sites differ, and west-side neighborhoods can get more. For scale, one recent single year (not a normal): the NWS 2025 summary, issued Jan 1, 2026, put mean temperature at 52.8°F vs a 51.2°F normal, precipitation at 15.42 inches, and snowfall at 29.8 inches."),
        ("About that sunshine slogan", "Why we do not print it unqualified",
         "You will hear “300 days of sunshine.” We do not repeat it as a fact on this page: the claim depends on how a “sunny day” is defined, and our research did not verify a definition behind the number. The normals above are the honest version."),
    ])
    housing = cards([
        ("Home prices — Nov 2026, metro (not city)", "DMAR November 2026 Market Trends, reported Dec 3, 2026",
         "Across the 11-county metro, the median close price was $560,000 in Nov 2026, down 3.45% year over year; detached median $615,000, attached median $350,000, with 2,063 closings and 11,223 active listings. That is a metro figure, not a Denver-city figure, and other datasets using different geography or method will differ — we do not blend them."),
        ("Rent — Q3 2026, metro average", "Apartment Association of Metro Denver",
         "Average listed apartment rent was $1,788 in Q3 2026. That is an average of listed apartments across the metro, not a median and not city-only; other rent datasets will give different numbers. Date and geography matter more than the headline."),
    ])
    getting = cards([
        ("RTD fares", "rtd-denver.com",
         "3-Hour Pass $2.75 standard / $1.35 discount; Day Pass $5.50 / $2.70; Airport Day Pass $10 standard (no additional charge for discount fares); Monthly Pass $88 / $27. Discount fares include seniors 65+, people with disabilities, Medicare recipients, and LiVE enrollees; youth 19 and under and active-duty military ride free. Downtown, the 16th Street FreeRide is free."),
        ("Airport train — check the schedule", "Flagged, not stated as fact",
         "Secondary sources put the A Line airport trip at about 37 minutes, every 15 minutes in the daytime after a Sep 27, 2026 service change. We did not verify that against RTD's current schedule, so check rtd-denver.com before planning a flight around it."),
    ])
    altitude = cards([
        ("Your first 48 hours", "Colorado Department of Public Health and Environment",
         "Altitude sickness symptoms — headache, nausea/vomiting, dizziness, fatigue, shortness of breath, appetite loss, difficulty sleeping — usually occur within 6–24 hours of arrival. Acclimatize gradually: avoid strenuous activity the first 24–48 hours, drink 2–3 liters of water daily and consider electrolytes, limit alcohol the first 24–48 hours, dress in layers, and use sunscreen, a hat, and sunglasses for intense UV. Denver Health gives similar advice; seek care for worsening or severe symptoms."),
    ])
    faqs = [
        ("How big is Denver?",
         "The Census Bureau estimated 740,613 people in Denver city on Jul 1, 2025, up from 715,522 on Apr 1, 2020."),
        ("What does a home cost in Denver?",
         "Careful with geography: the Nov 2026 DMAR figure is an 11-county metro median close price of $560,000 (detached $615,000, attached $350,000), not a city-only number. Average listed metro apartment rent was $1,788 in Q3 2026 per the Apartment Association of Metro Denver."),
        ("How cold and snowy is winter, really?",
         "1991–2020 normals: December average high 44.0°F, average low 18.4°F; annual snowfall normal 49.0 inches in the Stapleton/Central Park series, with west-side neighborhoods sometimes getting more. Single years vary a lot — 2025 snowfall was 29.8 inches."),
        ("Do I need a car?",
         "RTD fares are modest (Day Pass $5.50, Monthly Pass $88; discounts and free youth/military fares above) and the downtown FreeRide is free, but whether that covers your life depends on where you land — see the <a href=\"/best-neighborhoods/\">neighborhoods guide</a>. Verify the A Line airport schedule on rtd-denver.com; our timing source was secondary."),
        ("I just arrived — what is next?",
         "The paperwork page: <a href=\"/new-resident-101/\">New Resident 101</a> covers utilities, trash, driver license and vehicle deadlines, voting, library card, parking permits, and snow rules. Families should also read <a href=\"/best-schools/\">best schools</a>."),
    ]
    main = "\n".join([
        hero("Guide · Moving to Denver", ["Moving to", "Denver"],
             "The honest newcomer briefing: Census population, NOAA climate normals, Nov 2026 metro housing numbers with their geography labeled, RTD fares, and altitude advice from Colorado health officials. Checked Dec 26, 2026.",
             ["740,613 people (Jul 1, 2025)", "Metro median $560,000 (Nov 2026)", "RTD Day Pass $5.50", "Altitude: ease in 48 hours"]),
        section("01", "Denver at a glance", "City population, elevation with its caveat, and where to read next.", glance),
        section("02", "Climate, without the slogan", "1991–2020 NOAA/NWS normals — and why the sunshine line stays off this page unqualified.", climate, sid="climate"),
        section("03", "Housing snapshot, dated and labeled", "Metro figures, named sources, no blending of datasets.", housing, sid="housing"),
        section("04", "Getting around", "RTD fares from RTD; the airport-train timing is flagged until verified.", getting, sid="getting-around"),
        section("05", "Altitude and weather tips", "Straight from Colorado public-health guidance.", altitude, sid="altitude"),
        section("06", "Keep going", "",
                note('Next steps: <a href="/new-resident-101/">New Resident 101</a> for first-week paperwork · '
                     '<a href="/best-neighborhoods/">Best neighborhoods</a> · <a href="/best-schools/">Best schools</a> · '
                     '<a href="/things-to-do-in-denver/">Things to do in Denver</a>.'), sid="next"),
        faq(faqs),
        '<section class="block wrap">' + sources_note(
            "Sources checked Dec 26, 2026: U.S. Census Bureau QuickFacts (population estimate Jul 1, 2025), NOAA/NWS 1991–2020 climate normals and the NWS 2025 summary issued Jan 1, 2026, DMAR November 2026 Market Trends as reported Dec 3, 2026, Apartment Association of Metro Denver Q3 2026 average listed rent, rtd-denver.com fares, and Colorado Department of Public Health and Environment altitude guidance. Flagged in the cards: the 5,280-foot benchmark figure (secondary source), the A Line airport timing (secondary, unverified against RTD's schedule), and housing/rent figures, which are metro-wide and method-dependent — other datasets differ and are not averaged in. Full source log: research/day4/batch-d-sources.csv in the preview repo.") + "</section>",
        CTA,
    ])
    preclean("moving-to-denver")
    build("moving-to-denver", main,
          "Moving to Denver, CO, checked Dec 26, 2026: Census population 740,613 (Jul 1, 2025), NOAA climate normals, Nov 2026 metro median close price $560,000, Q3 2026 average listed rent $1,788, RTD fares, and altitude tips. No unqualified sunshine slogan.",
          title="Moving to Denver, CO — Climate, Housing, RTD Fares & Altitude | Hello Denver",
          jsonld=faq_jsonld(faqs))

# ---------------------------------------------------------------- new resident
def new_resident():
    utilities = cards([
        ("Electricity, gas, and water — verify before you rely", "Secondary guides citing Xcel/city pages, Nov 2026",
         "Secondary guides checked in Nov 2026 said electricity and natural gas in Denver are primarily Xcel Energy (start/transfer online or 800-895-4999) and water is Denver Water (Customer Care 303-893-2444, Mon–Fri 7:30 a.m.–5:30 p.m.; have your service address, billing address, phone, and start date ready; title companies can submit transfers online allowing two business days; sewer is billed on the Denver Water bill; Wastewater Management 303-446-3500). We have not yet verified these steps on the official start-service pages, so confirm there before treating this as instructions."),
        ("Trash, recycling, and compost", "Denver Solid Waste (official)",
         "Trash is collected weekly in 35-, 65-, or 95-gallon carts, and you are billed directly by cart size — smaller cart, lower fee. Recycling and compost are included at no additional cost. Large Item Pickup and by-appointment appliance collection exist; call 311 or 720-913-1311. On fees, honestly: the $9 / $13 / $21 per month by cart size figures still floating around are 2023 pricing from a Nov 2022 audit, not confirmed Dec 2026 prices — check the city's billing page for current amounts. Time-sensitive note checked Dec 26, 2026: compost collection was paused the weeks of Dec 21 and Dec 28, 2026, resuming the week of Jan 4, 2027; trash, recycling, and large-item pickup ran as usual."),
    ])
    paperwork = cards([
        ("Driver license and vehicle — the deadlines", "Colorado DMV (official)",
         "You count as a Colorado resident if you own/operate a business in Colorado, are employed in Colorado, or reside in Colorado 90 consecutive days. After establishing residency, transfer your driver license within 30 days and title/register your vehicle within 90 days. County motor vehicle offices handle title and registration; bring proof of residency (form DR 2504 plus a utility bill, lease, or mortgage statement) and VIN verification (form DR 2698 by law enforcement, a licensed Colorado dealer, or an emissions station, unless the vehicle is new on a Manufacturer's Statement of Origin). An emissions test is required if the vehicle is more than 7 model years old and you live in a designated emissions county such as Denver. Driver license office visits require an appointment."),
        ("Voter registration", "Colorado Secretary of State (official)",
         "Register online at GoVoteColorado.gov with a valid Colorado driver license/state ID or the last four digits of your Social Security number; registration is available through Election Day. To receive a ballot by mail, register or update online through the 8th day before Election Day (mail, agency, and driver-license-facility registration also run through the 8th day; registration drives no later than 22 days before); otherwise register in person at a county voter service and polling center through Election Day. Eligibility includes U.S. citizenship and Colorado residency at least 22 days before the election; pre-registration at 15, vote at 18."),
        ("Denver Public Library card", "Official policy, amended Oct 16, 2025",
         "Free for any Colorado resident. A full-use card requires visiting any DPL location with valid school/government photo ID and verification of your current Colorado address (on the ID, or e.g. a current utility invoice matching your photo ID); you can start the application online for immediate limited digital access. A provisional card offers limited borrowing for new Colorado residents without address verification, visitors staying at least one month, or unaccompanied/emancipated teens 13–18."),
        ("Residential parking permits", "City of Denver (official)",
         "A Residential Parking Permit exempts a resident or guest vehicle from posted on-street time limits only in the designated block/area zone. Vehicle Specific Parking Permit: virtual, annual, one plate, $20 administrative fee. Flex Parking Permit: virtual, annual, assignable to a selected plate for guests, service providers, or additional vehicles, one per household, $25 fee. How many permits you can get depends on your off-street parking. Applying takes proof of residence dated within the last 30 days, a valid Colorado driver license matching the address, and — for the vehicle-specific permit — current vehicle registration matching the address/Denver County."),
    ])
    snow = cards([
        ("Sidewalk snow rules", "City of Denver (official)",
         "Property owners and tenants must clear snow and ice from sidewalks, including adjacent ADA ramps and applicable bus stops: residential within 24 hours after snow stops, commercial/multifamily within 4 hours. Enforcement runs on a time-stamped notice, then businesses get 4 hours and residences 24 hours before a recheck and a potential $150 fine; report unshoveled sidewalks via 311 after 24 hours. Do not shovel snow into the street or bike lane. RTD shovels only bus stops with shelters."),
        ("Denver Snow Angels", "Human Rights & Community Partnerships",
         "The city matches volunteers to help older adults and people physically unable to shovel their front sidewalks, ADA ramps, and bus stops. Volunteers are not vetted, and the help does not cover driveways or front steps — know that before you sign up on either side."),
        ("Getting around while you settle in", "RTD",
         "3-Hour Pass $2.75 standard / $1.35 discount; Day Pass $5.50 / $2.70; Airport Day Pass $10 standard; Monthly Pass $88 / $27. Youth 19 and under and active-duty military ride free, and the 16th Street FreeRide downtown is free. Access-a-Ride is separate ADA paratransit, and LiVE is the income-based discount — details on our <a href=\"/denver-for-seniors/\">Denver for seniors</a> page."),
    ])
    faqs = [
        ("How fast do I need a Colorado driver license and plates?",
         "After establishing residency: driver license within 30 days, title and registration within 90 days. You are a resident if you own/operate a business in Colorado, are employed in Colorado, or live here 90 consecutive days."),
        ("What does trash service cost?",
         "You are billed by cart size (35, 65, or 95 gallons), with recycling and compost included. The $9/$13/$21 monthly figures still circulating are 2023 prices from a Nov 2022 audit — not confirmed current — so check the city's billing page."),
        ("Can I get a library card before my address is sorted?",
         "Yes. The card is free for Colorado residents; start online for limited digital access, and a provisional card allows limited borrowing for new residents without address verification. Full use takes photo ID plus address verification at any DPL location."),
        ("How quickly must I shovel?",
         "Residential sidewalks within 24 hours after snow stops (commercial/multifamily within 4 hours), including adjacent ADA ramps and applicable bus stops. After a notice and recheck window, the potential fine is $150."),
        ("Still deciding where to live?",
         "Read <a href=\"/moving-to-denver/\">Moving to Denver</a> for climate, housing, and altitude, then <a href=\"/best-neighborhoods/\">best neighborhoods</a> and <a href=\"/best-schools/\">best schools</a>."),
    ]
    main = "\n".join([
        hero("Guide · New Resident 101", ["New resident", "101 Denver"],
             "First weeks in Denver, sorted: utilities (with an honesty flag), trash and compost, driver license and vehicle deadlines, voting, a free library card, parking permits, and the snow rules that can cost you $150. Checked Dec 26, 2026.",
             ["License in 30 days", "Vehicle in 90 days", "Free library card", "Shovel within 24 hours", "311 for city services"]),
        section("01", "Utilities, trash, recycling, compost",
                "What the city confirms, what is still secondary, and which fee figures are stale.", utilities),
        section("02", "Paperwork: DMV, voting, library, parking",
                "Official deadlines and documents, from Colorado DMV, the Secretary of State, DPL, and the city.", paperwork, sid="paperwork"),
        section("03", "Snow rules and getting around",
                "The 24-hour rule, Snow Angels, and RTD fares while you settle in.", snow, sid="snow"),
        section("04", "Keep going", "",
                note('Still choosing a corner of the city? <a href="/moving-to-denver/">Moving to Denver</a> · '
                     '<a href="/best-neighborhoods/">Best neighborhoods</a> · <a href="/best-schools/">Best schools</a> · '
                     '<a href="/things-to-do-in-denver/">Things to do in Denver</a>.'), sid="next"),
        faq(faqs),
        '<section class="block wrap">' + sources_note(
            "Sources checked Dec 26, 2026: Denver Solid Waste / denvergov.org (trash, parking permits, snow rules, Snow Angels), Colorado DMV (dmv.colorado.gov), Colorado Secretary of State voter FAQ, Denver Public Library card policy amended Oct 16, 2025, and rtd-denver.com fares. Flagged in the cards: utility start-service steps for Xcel Energy and Denver Water come from secondary guides citing official pages and still need verification on the official pages; trash cart dollar fees ($9/$13/$21) are 2023 pricing from a Nov 2022 audit and are labeled stale rather than current. The compost holiday pause was a time-sensitive note checked Dec 26, 2026. Full source log: research/day4/batch-d-sources.csv in the preview repo.") + "</section>",
        CTA,
    ])
    preclean("new-resident-101")
    build("new-resident-101", main,
          "New Resident 101 Denver, checked Dec 26, 2026: Xcel and Denver Water setup (flagged for official verification), trash/recycling/compost with stale 2023 fees labeled, Colorado driver license in 30 days and vehicle in 90, voting, free DPL card, parking permits, and snow rules.",
          title="New Resident 101 Denver — Utilities, Trash, DMV, Voting, Parking & Snow | Hello Denver",
          jsonld=faq_jsonld(faqs))

# ---------------------------------------------------------------- seniors
def seniors():
    who = cards([
        ("Denver Office on Aging", "Denver Human Rights & Community Partnerships (Aging & Financial Wellbeing)",
         "The city's own aging office, working with the Denver Commission on Aging. Its Aging Well page listed free monthly workshops for older adults on health, housing, financial help, and wellness, with interpretation and transportation on request — and no workshops currently scheduled when we checked Dec 26, 2026. Contact shown: Susana Ramirez, aging@denvergov.org. (A phone number appeared in search snippets with ambiguous formatting, so we are not printing it until verified.)"),
        ("Department of Housing Stability (HOST) — a different office", "City of Denver",
         "HOST is separate from the Office on Aging: it handles housing and homelessness services, rent and utility help, eviction and foreclosure help, affordable housing, and a pointer to property-tax relief. If the problem is keeping the home, HOST is the door; if it is aging programs and workshops, that is the Office on Aging."),
        ("DRCOG Area Agency on Aging", "Regional · 303-480-6700",
         "The federally designated Area Agency on Aging for eight counties including Denver. It offers information and assistance, options counseling, case management for people 60+, caregiver support, the long-term care ombudsman, Choice Services, and the Aging and Disability Resource Center. For benefits and care questions that cross city lines, start here."),
    ])
    rides = cards([
        ("RTD senior fares (65+)", "rtd-denver.com",
         "Senior discount: 3-Hour Pass $1.35, Day Pass $2.70, Monthly Pass $27 — against standard fares of $2.75 / $5.50 / $88, and the discount includes the airport (standard Airport Day Pass is $10)."),
        ("Access-a-Ride", "RTD ADA paratransit",
         "For people whose disability prevents using fixed-route bus or train some or all of the time. Certification is four steps: application, medical verification, in-person assessment/orientation, and determination by mail. Fare $4.50 one-way, $2.25 for qualifying LiVE customers; airport $19 one-way / $9.50 LiVE; age 19 and under ride at no fare. Recertification may last 6 months to 4 years. Access-on-Demand is a premium curb-to-curb subsidy available only to active Access-a-Ride customers."),
        ("LiVE fare discount", "Income-based, 50% off",
         "A 50% discount for anyone 20+ (youth 19 and under already ride free) who qualifies at or below 250% of the Federal Poverty Level as of Apr 1, 2026. Apply via Colorado PEAK or by phone through Denver Human Services. It also applies to Access-a-Ride for those who qualify, after approval and a profile update."),
    ])
    perks = cards([
        ("MY Denver PRIME — free rec centers at 60+", "Denver Parks & Recreation (official)",
         "Denver residents ages 60+ get free access to all city recreation centers and pools, including drop-in fitness classes and clubs. Eligibility is verified annually: bring proof of Denver residency and photo ID verifying age to any rec center front desk — it is not available through online registration. It does not include museum, zoo, or botanic-gardens discounts."),
        ("Colorado senior homestead / property-tax exemption", "Colorado Division of Property Taxation (official)",
         "When the state budget allows, 50% of the first $200,000 of actual value of a qualified primary residence is exempt. Eligibility: at least 65 on Jan 1 of the application year; you or your spouse is the owner of record and has owned the property at least 10 consecutive years before Jan 1; and you have occupied it as your primary residence at least 10 consecutive years before Jan 1. Apply to the county assessor on or before Jul 15 of the year requested. County assessor pages said 2026 tax-year funding was approved/reinstated (payable 2027) — verify Denver assessor filing instructions before relying on them. Two cautions: a related Qualified Senior Primary Residence Classification for some movers who lost the exemption covered tax years 2025–2026 only, with a Mar 15 application deadline per the state page (one county snippet said Mar 16, 2026) — check the assessor before counting on it; and Denver's separate Property Tax Relief Program, a partial refund of property taxes or rent equivalent for qualifying residents, needs current HOST verification for dates and eligibility."),
        ("Denver Public Library", "Free card for Colorado residents",
         "The card is free for any Colorado resident (full use takes photo ID plus address verification; see <a href=\"/new-resident-101/\">New Resident 101</a>). Ask about large-print books, Libby ebooks/audiobooks/magazines, DVDs, PressReader, and museum/cultural passes — but verify the current pass program before promising yourself a specific venue, and note we did not fully research an older-adult-specific DPL program list, so we are not inventing one."),
    ])
    faqs = [
        ("Who do I call first: Office on Aging, HOST, or DRCOG?",
         "Aging programs and workshops: Denver Office on Aging (aging@denvergov.org). Keeping your home — rent, utility, eviction, or foreclosure help: HOST, the Department of Housing Stability. Benefits, care options, caregiver support, or the long-term care ombudsman across the region: DRCOG Area Agency on Aging, 303-480-6700."),
        ("What does RTD cost at 65+?",
         "3-Hour Pass $1.35, Day Pass $2.70, Monthly Pass $27, with the airport included in the discount. Access-a-Ride is $4.50 one-way ($2.25 with LiVE), and LiVE itself is a 50% income-based discount."),
        ("Are Denver rec centers really free for seniors?",
         "For Denver residents 60+, yes — MY Denver PRIME covers all city recreation centers and pools plus drop-in fitness classes and clubs, verified annually in person with proof of residency and photo ID. Museum, zoo, and gardens discounts are not included."),
        ("Do I qualify for the senior property-tax exemption?",
         "Only if you are 65 by Jan 1 of the application year and have both owned and occupied the home as your primary residence for at least 10 consecutive years before Jan 1, and only when state funding allows. Apply to the county assessor by Jul 15. The mover classification that covered 2025–2026 is temporary and deadline-conflicted in sources — check the assessor."),
        ("Thinking about downsizing?",
         "Start with <a href=\"/senior-downsizing/\">senior downsizing in Denver</a>, then <a href=\"/senior-move-managers/\">senior move managers</a> and <a href=\"/estate-sales/\">estate sales</a>. For benefits and housing help along the way, DRCOG, HOST, and the Office on Aging above are the public doors."),
    ]
    main = "\n".join([
        hero("Guide · Denver for seniors", ["Denver for", "seniors"],
             "The right doors, named correctly: Denver Office on Aging vs HOST vs DRCOG, RTD senior and Access-a-Ride fares, free rec centers at 60+ through MY Denver PRIME, and the senior property-tax exemption with its fine print. Checked Dec 26, 2026.",
             ["DRCOG 303-480-6700", "RTD Day Pass $2.70 at 65+", "Free rec centers 60+", "Homestead exemption by Jul 15"]),
        section("01", "Who does what — three different doors",
                "These names get confused constantly. They are three separate organizations with three separate jobs.", who),
        section("02", "Getting around: senior fares, Access-a-Ride, LiVE",
                "RTD numbers from RTD, including the paratransit fine print.", rides, sid="rides"),
        section("03", "Free rec centers, property-tax relief, library",
                "Real perks, with eligibility and deadlines stated plainly.", perks, sid="perks"),
        section("04", "Downsizing and the next chapter", "",
                note('Planning a move or helping a parent plan one? <a href="/senior-downsizing/">Senior downsizing in Denver</a> · '
                     '<a href="/senior-move-managers/">Senior move managers</a> · <a href="/estate-sales/">Estate sales</a>. '
                     'No business is endorsed by the research behind this page.') + BROKER, sid="downsizing"),
        faq(faqs),
        '<section class="block wrap">' + sources_note(
            "Sources checked Dec 26, 2026: denvergov.org (Office on Aging / Aging Well, HOST resident resources, MY Denver PRIME), drcog.org Area Agency on Aging, rtd-denver.com (fares, Access-a-Ride, LiVE), Colorado Division of Property Taxation (dpt.colorado.gov), and denverlibrary.org. Flagged in the cards: the Aging Well contact phone (ambiguous formatting in snippets, withheld), the temporary 2025–2026 Qualified Senior Primary Residence Classification and its conflicting Mar 15 / Mar 16, 2026 deadline snippets, Denver's Property Tax Relief Program dates/eligibility (needs current HOST verification), and library passes/programs (verify the current program; no senior-specific program list was fully researched). Full source log: research/day4/batch-d-sources.csv in the preview repo.") + "</section>",
        CTA,
    ])
    preclean("denver-for-seniors")
    build("denver-for-seniors", main,
          "Denver for seniors, checked Dec 26, 2026: Denver Office on Aging vs HOST vs DRCOG Area Agency on Aging (303-480-6700), RTD senior fares, Access-a-Ride, LiVE, free MY Denver PRIME rec centers at 60+, and the Colorado senior homestead exemption.",
          title="Denver for Seniors — Office on Aging, DRCOG, RTD Discounts & Free Rec Centers | Hello Denver",
          jsonld=faq_jsonld(faqs))

if __name__ == "__main__":
    things(); weekend(); moving(); new_resident(); seniors()
    print("batch D done: 5 pages")
