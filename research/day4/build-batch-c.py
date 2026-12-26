#!/usr/bin/env python3
"""Batch C: best-hikes, best-day-trips, parks-trails, farmers-markets.
Facts only from batch-c-outdoors.md / batch-c-sources.csv (checked Dec 26, 2026).
UNVERIFIED items omitted: Belleview Station market (secondary only), Jeffco fees,
Green Mountain hours/leash, Castlewood/Staunton/Green Mountain exact drives,
Confluence Park acreage, Ruby Hill features, Central Park market exact location."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pagekit import hero, section, cards, faq, sources_note, build, itemlist, CTA

# ---------------- best-hikes ----------------
hikes = [
 ("Matthews/Winters Park — Dakota Ridge & Red Rocks Trail loop, Morrison",
  "About 7–8 mi loop · about 1,150–1,520 ft gain · moderate · about 30–35 min drive (approx.)",
  "Route listings differ: one Dakota Ridge &amp; Red Rocks loop is 7.1 mi with 1,154 ft of gain, a longer variant 7.8 mi / 1,519 ft — so plan on the range, not a single number. Easier option: the Village Walk, about 0.9 mi. Trailhead parking and restrooms are at Matthews/Winters; dogs on leash. We could not verify a current fee, so check Jefferson County before you go. Like other foothills hikes here, it is exposed with little shade, and trails close for mud after rain or snowmelt — check Jeffco alerts first."),
 ("Mount Falcon Park — Castle Trail, Morrison / Indian Hills",
  "About 7.5 mi loop · about 1,750 ft gain · moderate · about 30–40 min drive (approx.)",
  "The full Castle loop from the east trailhead (3852 Vine St, Morrison) climbs to a high point of about 7,800 ft; the castle ruins and back is about 5.6 mi. The park covers 2,252 acres with 12.2 mi of trails. The west trailhead (21074 Mount Falcon Road, Indian Hills) gives a much shorter suggested route of 1.7 mi. No current fee was verified in our sources — check Jeffco — and mud closures happen after wet weather."),
 ("Apex Park — Apex & Pick N Sledge loop, Golden",
  "4.7 mi loop · 1,010 ft gain · moderate · about 25–35 min drive",
  "A roughly 770-acre park with about 10 mi of trails between about 6,000 and 7,200 ft (park figures from an older 2010 guide, so treat them as approximate). The catch that matters: Apex runs a designated-use odd/even-day schedule for hikers versus bikers, plus seasonal mud closures — check which day is yours before driving over. Current fee status was not verified; check Jeffco."),
 ("North Table Mountain Park, Golden",
  "About 6.5–7.5 mi loop depending on route · about 700 ft to the mesa top · moderate · about 25–35 min drive",
  "Jeffco lists 15-plus miles of trails, panoramic views, and rock climbing, with trailheads at 4788 Highway 93 (West) and 100 Peery Parkway (Golden Cliffs). Loop distance depends on the route: a county-map loop is 7.4 mi, other guides list a shorter 6.4-mi loop. One steep climb from the west side gets you to a very exposed, windy mesa top — great on a dry day, rough in weather. The Rim Rock Trail is seasonally closed Feb 1–Jul 31 for nesting birds (dates can move). A secondary source calls it free to visit; confirm on the Jeffco park page."),
 ("Green Mountain — William F. Hayden Park, Lakewood",
  "3.3 mi popular loop (about 636 ft gain) or 6.5 mi full loop (1,049 ft) · moderate · closest hike on this list",
  "Yes, this one is in Lakewood, on Denver's west edge — and it is the closest real climb to downtown on this list. The park is 2,400 acres with 20-plus miles of trails and a summit of about 6,800 ft (sources vary up to 6,854 ft). A secondary guide updated Mar 2026 lists it as free and open year-round, and mud closures do occur. We could not verify authoritative hours or the leash rule, so check the trailhead signs when you arrive."),
 ("Royal Arch Trail, Chautauqua, Boulder",
  "About 3.4 mi round trip · about 1,150–1,400 ft gain depending on how it is measured · medium/hard · about 35–55 min drive",
  "Gain figures vary by method — 1,153 ft for the OSMP trail segment, about 1,315–1,400 ft for the full route from Chautauqua in other guides — so expect a real climb either way. Chautauqua parking is $2.50/hr from 8am–5pm on summer weekends and holidays, free otherwise and in winter, and the lot fills early. The free Park-to-Park shuttle ran May 23–Sep 7, 2026 and returns May 2027, but 2027 dates were not published when checked. Upper switchbacks hold ice into spring; bring traction in winter."),
 ("St. Mary's Lake, near Alice (Arapaho National Forest)",
  "About 1.5 mi round trip · about 400 ft gain · trailhead about 10,400 ft · about 1 hour drive",
  "Short but steep and rocky, and the altitude is the real difficulty. Important honesty note: the St. Mary's snowfield — the 'glacier' in the name — was reported melted completely in Sep 2026 after record-low snowpack and heat, so do not go expecting a glacier or snow. The lake and alpine basin remain, and conditions can change, so re-check before you go. Parking is two private paid lots only, $20 per vehicle per day as reported in 2026 (older $5 guides are stale); it is cash/check self-pay and cards may not be accepted, so bring cash. I-70 exit 238, then Fall River Road about 9 mi."),
 ("Maxwell Falls, Evergreen (Arapaho National Forest)",
  "Upper trailhead 1.1 mi round trip / about 260 ft (easy) · lower 3.4 mi / about 850 ft (moderate) · about 45–50 min drive",
  "Two ways in: the upper trailhead is the short, easy walk (with the climb on the way back), the lower trailhead and Cliff Loop variants (2.4 mi from upper, 4.5 mi from lower) make a moderate hike. Free with no fee per a 2026 independent guide, and day-use only. Editorial guidance: flow is best after snowmelt or rain, and it can be icy in winter. Fire restrictions were reported through Dec 31, 2026 — re-check current restrictions before going."),
 ("Castlewood Canyon State Park, Franktown",
  "Trails about 0.5–4 mi, combinable · easy to moderate · Colorado state park pass required",
  "South of Castle Rock, this canyon park mixes easy and moderate trails: the Ruins Loop is 4¾ mi, the Inner Canyon/Lake Gulch loop 1¾ mi, Rimrock 2.1 mi, and the paved, ADA Canyon View Nature Trail is listed at 1.2–1.5 mi depending on source. The East Canyon Preservation Trail (3.9–4 mi) is closed Nov 1–May 1 and does not allow dogs. A state park pass is required: daily vehicle $10–$15, individual $4. Address: 2989 South State Highway 83, Franktown, CO 80116. We did not verify a drive time, so map it before you go."),
 ("Staunton State Park, Pine (near Conifer)",
  "30-plus mi of trails · easy to difficult · park open daily 5am–10pm · state park pass required",
  "Big trail menu 6 mi west of Conifer: Davis Ponds is 2.3 mi and easy, Staunton Ranch 3.1 mi moderate, and the Elk Falls Trail is 12 mi moderate, averaging 4–5 hours for the average hiker. Mason Creek (4.5 mi) is rated difficult. Daily vehicle pass $10–$15, individual $4; no day-use reservation requirement was mentioned in our sources. We did not verify a Denver drive time, so map it before you go."),
]
main = hero("Best hikes near Denver", ["Best hikes", "near Denver"],
  "Ten real hikes within about an hour of Denver — hogbacks, mesas, a waterfall, and one famous 'glacier' we need to be honest about. Distances and gains are ranges where sources disagree, and foothills trails close for mud, so check conditions before you drive.",
  ["Matthews/Winters", "Mount Falcon", "Apex Park", "North Table Mountain", "Royal Arch", "Maxwell Falls", "Staunton State Park"])
main += section("01", "The hikes", "Best season for the exposed foothills hikes is editorial guidance, not an official season: spring and fall, summer mornings, winter only when dry and with traction. Drive times are approximate, no-traffic estimates — check traffic before you leave.",
  cards(hikes))
main += faq([
 ("Which of these hikes is closest to Denver?",
  "Green Mountain in Lakewood is the closest on this list; the Golden and Morrison hikes (Apex, North Table Mountain, Matthews/Winters, Mount Falcon) are roughly 25–40 minutes depending on the trailhead and traffic."),
 ("Can I still see the St. Mary's glacier?",
  "Do not count on it. The snowfield was reported melted completely in Sep 2026. The lake and alpine basin are still there; re-check current conditions before going."),
 ("Do I need a pass?",
  "Castlewood Canyon and Staunton are Colorado state parks: daily vehicle $10–$15, individual $4. St. Mary's parking is private lots at $20 per vehicle per day, cash/check. For the Jeffco parks (Matthews/Winters, Mount Falcon, Apex), we could not verify a current fee — check Jefferson County before you go."),
 ("What closes these trails?",
  "Mud, mostly. Jeffco and Lakewood foothills trails close after rain and snowmelt to protect the tread. Apex also has an odd/even-day hiker-biker schedule, Castlewood's East Canyon trail closes Nov 1–May 1, and North Table's Rim Rock Trail closes Feb 1–Jul 31 for nesting birds."),
])
main += sources_note("Distances, gains, fees, and closures come from the sources logged in our research file: AllTrails route listings, Jefferson County park and alerts pages, Outdoor Boulder / OSMP figures for Royal Arch, Colorado Parks and Wildlife summaries for Castlewood Canyon and Staunton, and trail guides for St. Mary's and Maxwell Falls. Where sources disagreed (Matthews/Winters, North Table Mountain, Royal Arch, Green Mountain summit), we published a range instead of picking one number. Items we could not verify — Jeffco park fees, Green Mountain hours and leash rule, and exact drive times for Castlewood, Staunton, and Green Mountain — are flagged in the text rather than guessed.")
main += CTA
build("best-hikes", main,
  "Best hikes near Denver: Matthews/Winters, Mount Falcon, Apex, North Table Mountain, Green Mountain, Royal Arch, St. Mary's Lake, Maxwell Falls, Castlewood Canyon and Staunton — distances, gains, passes and closures, checked Dec 26, 2026.",
  title="Best Hikes Near Denver, CO — 10 Trails Within About an Hour | Hello Denver",
  jsonld=itemlist("Best hikes near Denver", "Ten hikes within about an hour of Denver, checked Dec 26, 2026.", [h[0] for h in hikes]))

# ---------------- best-day-trips ----------------
trips = [
 ("Golden", "About 25–35 min · 12–15 mi west via US-6 or I-70",
  "Washington Avenue's main street, the Clear Creek trail (tubing in season), the Coors brewery, the Colorado Railroad Museum, and Lookout Mountain above town. No car? The RTD W Line plus the free Ore Cart shuttle works, though the station is 2.5 mi from downtown. Caveats: rush hour adds 15-plus minutes on 6th Avenue, and Clear Creek Canyon US-6 lane closures for the Peaks to Plains Trail run through late 2026 — check COtrip."),
 ("Red Rocks / Morrison", "About 30–35 min · 18300 W. Alameda Parkway, Morrison",
  "The park, trails, amphitheatre, Visitor Center, and Trading Post are free to visit, and parking is free. Park and trails are open from 1 hour before sunrise to 1 hour after sunset; the Trading Post Trail is 1.4 mi. Visitor Center hours are 7am–7pm Mar–Oct and 8am–4pm Nov–Feb; the Trading Post is 9am–6pm Mar–Oct and 9am–5pm Nov–Feb, closed Thanksgiving and Christmas. Big caveat: on event days the amphitheatre closes at about 2pm and times change — check the recording at 720-865-2494 before you go."),
 ("Idaho Springs", "About 35–45 min · about 33 mi west on I-70",
  "Indian Hot Springs, Argo Mill and mine tours, Beau Jo's mountain pizza, and a historic main street. Guides put the drive anywhere from 35 to about 45 minutes, so plan on the range. Caveats: I-70 Floyd Hill construction delays (through 2029 in our research) and busy weekends."),
 ("Evergreen", "About 35–45 min",
  "A free 1.3-mi trail loops Evergreen Lake, and downtown sits along the creek. Summer boat rentals and winter ice skating are both seasonal and weather-dependent — call the skating/boating hotline at 720-880-1391 before promising either one. The lake lot fills on weekends (a shuttle runs when it is full), and there is no swimming."),
 ("Boulder", "About 35–55 min · about 30 mi via US-36",
  "Pearl Street Mall's four pedestrian blocks plus a Chautauqua/Flatirons hike make the classic Boulder day. The Flatiron Flyer bus runs about 55 minutes from Union Station to Downtown Boulder if you would rather skip driving. Caveats: the Chautauqua lot fills early and is paid on summer weekends, and US-36 rush hour is real."),
 ("Georgetown", "About 50–60 min · about 45 mi west on I-70",
  "Ride the Georgetown Loop Railroad, a narrow-gauge line to Silver Plume over the Devil's Gate High Bridge (about 1 hour 15 min in the main season, about 55 min for winter holiday runs), walk the Georgetown–Silver Plume National Historic Landmark district, and look for bighorn sheep at Georgetown Lake. Caveats: I-70 weekend congestion, the traction law Sep–May, and fall/holiday trains that sell ahead — book railroad tickets in advance."),
 ("Colorado Springs / Garden of the Gods", "About 1 hr 15 min (approx. — I-25 traffic varies)",
  "Garden of the Gods is a free city park with free parking and no reservation or timed entry. The park is open 5am–10pm May 1–Oct 31 and 5am–9pm Nov 1–Apr 30. The Visitor &amp; Nature Center at 1805 N. 30th St is open 9am–5pm (9am–6pm Memorial Day–Labor Day), closed Thanksgiving, Christmas, and New Year's. Caveats: the visitor-center lot fills in peak summer, and the summer shuttle that ran in 2026 had no 2027 dates out when we checked."),
 ("Fort Collins", "About 1–1.5 hrs · about 65 mi north",
  "Historic Old Town, craft breweries including New Belgium, Poudre River trails, and the CSU campus. Guides range from about 1 hour 10 min to 1.5 hours, so plan on the range. Caveats: I-25 traffic and construction, and brewery tours are ticketed — book ahead."),
 ("Rocky Mountain National Park / Estes Park", "About 1.5–2 hrs",
  "Trail Ridge Road (seasonal), the Bear Lake corridor, alpine lakes, and Estes Park's main street. The planning catch is timed entry, and here is the honest version: the rules below are the 2026 pattern from the National Park Service, and 2027 dates and hours were not published as of Dec 2026 — do not treat 2026 dates as 2027 rules. In 2026, a reservation was required May 22–Oct 12, 9am–2pm for the rest of the park, and Timed Entry + Bear Lake Road ran May 22–Oct 18, 5am–6pm for that corridor, at $2 on Recreation.gov plus a park entrance pass, with monthly and night-before releases. Check NPS for the current year before you plan around it."),
 ("Breckenridge", "About 1.5–2 hrs · about 80 mi via I-70 and CO-9 — much longer in ski traffic",
  "Historic Main Street, the BreckConnect gondola, hiking and biking in summer, skiing in winter. The caveat is the drive: I-70 ski-weekend congestion can make it 3-plus hours each way, and the traction law runs Sep 1–May 31 from Morrison to Dotsero. On winter weekends, leave before 7am and return after 6pm."),
]
main = hero("Best day trips from Denver", ["Best day trips", "from Denver"],
  "Ten day trips from 25 minutes to two hours out — Golden and Red Rocks close in, Boulder and Georgetown in the middle, Rocky Mountain National Park and Breckenridge when you have the whole day. Drive times are approximate and traffic-dependent; I-70 and I-25 can rewrite any of them.",
  ["Golden", "Red Rocks", "Boulder", "Georgetown", "Garden of the Gods", "Rocky Mountain National Park", "Breckenridge"])
main += section("01", "The day trips", "Ordered roughly by drive time. All drive times are no-traffic estimates from our sources — check traffic and COtrip before you leave, especially on I-70 weekends.",
  cards(trips))
main += faq([
 ("What is the closest good day trip from Denver?",
  "Golden, at about 25–35 minutes, with Red Rocks/Morrison close behind at about 30–35 minutes. Both work as half-days."),
 ("Do I need a reservation for Rocky Mountain National Park?",
  "In the 2026 pattern, yes during the timed-entry season (roughly late May to mid-October): 9am–2pm for most of the park, 5am–6pm for the Bear Lake corridor, $2 on Recreation.gov plus an entrance pass. 2027 dates were not published as of Dec 2026, so check the National Park Service for the current rules."),
 ("Is Garden of the Gods really free?",
  "Yes — free city park, free parking, no reservation or timed entry in our sources. The visitor-center lot fills in peak summer, so arrive early."),
 ("When is I-70 worst?",
  "Ski-season weekends. Breckenridge can go from 1.5–2 hours to 3-plus hours each way, and the traction law applies Sep 1–May 31 from Morrison to Dotsero."),
])
main += sources_note("Drive times, hours, and caveats come from the sources logged in our research file, including the National Park Service timed-entry pages (2026 pattern; 2027 not published as of Dec 2026), Garden of the Gods park information, and Denver-area day-trip guides. Where guides disagreed on drive time (Idaho Springs, Fort Collins), we published the range. Red Rocks hours summarize the official redrocksonline.com information — check the official site or the 720-865-2494 recording on event days.")
main += CTA
build("best-day-trips", main,
  "Best day trips from Denver: Golden, Red Rocks, Idaho Springs, Evergreen, Boulder, Georgetown, Garden of the Gods, Fort Collins, Rocky Mountain National Park and Breckenridge — drive times and caveats, checked Dec 26, 2026.",
  title="Best Day Trips from Denver, CO — Red Rocks, Golden, Boulder & More | Hello Denver",
  jsonld=itemlist("Best day trips from Denver", "Ten day trips from Denver, checked Dec 26, 2026.", [t[0] for t in trips]))

# ---------------- parks-trails ----------------
parks = [
 ("City Park", "About 330 acres · Denver's largest urban park",
  "More than 300 acres in the middle of the city, with the Denver Zoo and the Denver Museum of Nature &amp; Science inside the park, plus Ferril Lake, paths, tennis, and athletic fields. (The golf course is a separate 138.8-acre parcel.) Acreage note: the commonly published figure is about 330 acres; Denver's GIS/parcel figure is 314.4 acres — we use 'about' because the two methods differ."),
 ("Sloan's Lake Park", "About 290 acres · lake about 177 acres · about 2.5-mi paved loop",
  "Denver's second-largest park, built around a 177-acre lake with a paved loop of about 2.5 mi (2.5–2.8 mi by route in secondary sources), a marina/boathouse, tennis, playgrounds, and a pump track. A city document from May 19, 2026 puts the park at 290 acres with 620,000-plus visitors in 2025; the GIS figure is 284 acres."),
 ("Washington Park (Wash Park)", "165 acres · Smith Lake and Grasmere Lake",
  "One mile long by a quarter-mile wide, with two lakes and what secondary summaries of city data call the largest flower garden and formal beds in the Denver system. The loop path is about 2.6 mi in secondary sources. The 165-acre figure comes from the city's master plan; the GIS figure is 157.5 acres."),
 ("Cheesman Park", "80 acres · Capitol Hill · 1599 E. 8th Ave",
  "Trails, civic spaces, and the Cheesman Memorial pavilion, with the Denver Botanic Gardens on the east side (separate admission). Heads-up: a city playground, picnic, and walk-improvement project is in construction fall 2026–winter 2027, so expect construction impacts and re-check before you go."),
 ("Central Park (the park)", "About 80 acres · Central Park neighborhood",
  "The flagship park of the former Stapleton airport redevelopment. Do not confuse the roughly 80-acre park (76.1 GIS acres) with the neighborhood's roughly 1,100 acres of parks and open space in total."),
 ("Ruby Hill Park", "81.9 acres (GIS figure) · southwest Denver",
  "We are listing Ruby Hill with only what we verified: 81.9 GIS acres in southwest Denver. Feature claims in other guides were not verified in our sources, so we are not repeating them here until we can source them properly."),
 ("Confluence Park", "Downtown / LoDo edge · where Cherry Creek meets the South Platte River",
  "The junction where the Cherry Creek Trail meets the South Platte River Trail, at the spot the city frames as Denver's birthplace. We could not verify the park's own acreage in city sources (the figure we found was for the wider basin), so we are not publishing an acreage for it."),
]
trails = [
 ("Cherry Creek Trail", "About 40-plus mi total (sources disagree) · downtown to Cherry Creek State Park about 12 mi",
  "From Confluence Park southeast through Cherry Creek State Park toward Parker and Franktown. Total length depends on the source: Visit Denver says 40 mi, a COTREX summary says 45 mi total with 16 mi managed by Denver, and TrailLink lists 47.8 mi — so 'about 40-plus miles' is the honest version."),
 ("South Platte River Trail", "36-plus mi end to end · about 13 mi inside Denver",
  "Chatfield State Park to Brighton through Denver, paved and multi-use, meeting the Cherry Creek Trail at Confluence Park. TrailLink's full-route figure is 44.7 mi; the in-Denver stretch is about 13.0 mi by a Dec 2026 trail-map analysis."),
 ("High Line Canal Trail", "71 mi total · about 14.8 mi inside Denver",
  "From the Waterton Canyon/Roxborough area to Green Valley Ranch and Aurora. Surface is mixed paved and soft — about half paved — so check the surface by segment before you pick a bike or stroller for it."),
 ("Sand Creek Regional Greenway", "Nearly 13 mi · open sunup to sundown",
  "From Aurora (Triple Creek) through northeast Denver and Central Park to the South Platte confluence in Commerce City. Paved in Denver and Commerce City, mixed surface in Aurora. Denver trailheads include Bluff Lake Nature Center and Smith Road. Older listings put it at 13.5–14 mi; the partnership's own site says nearly 13."),
]
main = hero("Denver parks & trails", ["Denver parks", "& trails"],
  "Denver's big parks and the four regional trails that tie them together. Acreage gets an honest 'about' where the city's parcel figures and commonly published figures differ, and trail lengths are ranges where sources disagree.",
  ["City Park", "Sloan's Lake", "Washington Park", "Cheesman Park", "Cherry Creek Trail", "High Line Canal", "Sand Creek Greenway"])
main += section("01", "The parks", "Seven parks, largest first. Published acreage and Denver GIS/parcel acreage differ for several of these — both figures are in the cards where that happens.", cards(parks))
main += section("02", "The regional trails", "Four trails that run well beyond any one park. Lengths are ranges where sources disagree.", cards(trails), sid="trails")
main += faq([
 ("What is Denver's largest park?",
  "City Park, at about 330 published acres (314.4 GIS acres), with Sloan's Lake Park second at about 290 acres."),
 ("Why do park acreages differ between sources?",
  "Denver's GIS/parcel measurement and the commonly published figure are calculated differently — City Park is 314.4 GIS acres versus about 330 published, Washington Park 157.5 versus 165. We publish the common figure with 'about' and show the GIS figure alongside."),
 ("How long is the Cherry Creek Trail?",
  "Sources disagree: 40 mi (Visit Denver), 45 mi total with 16 mi managed by Denver (COTREX summary), 47.8 mi (TrailLink). Downtown to Cherry Creek State Park is about 12 mi."),
 ("Which trail is best for a stroller or road bike?",
  "The South Platte River Trail is paved and multi-use. The High Line Canal is mixed paved and soft surface — about half paved — so check your segment first."),
])
main += sources_note("Acreages and features come from Denver Parks and Recreation pages, the city's park designation list and master plans, and a May 19, 2026 city document for Sloan's Lake; trail lengths from the Sand Creek Greenway partnership, COTREX and TrailLink summaries, and Denver trail-map analysis. Where we could not verify a fact — Confluence Park's acreage and Ruby Hill Park's features — we said so in the card instead of filling the gap. Cheesman Park construction (fall 2026–winter 2027) is from the city's project page; re-check impacts before you go.")
main += CTA
build("parks-trails", main,
  "Denver parks and trails: City Park, Sloan's Lake, Washington Park, Cheesman, Central Park, Ruby Hill and Confluence Park, plus the Cherry Creek, South Platte, High Line Canal and Sand Creek trails — checked Dec 26, 2026.",
  title="Denver Parks & Trails — City Park, Sloan's Lake, Cherry Creek Trail & More | Hello Denver",
  jsonld=itemlist("Denver parks and trails", "Seven Denver parks and four regional trails, checked Dec 26, 2026.", [p[0] for p in parks + trails]))

# ---------------- farmers-markets ----------------
markets = [
 ("Cherry Creek Fresh Market", "Saturdays 9am–2pm · usual season May–early Oct · 2026: May 2–Oct 10, 2026",
  "In 2026 it ran on the east side of Cherry Creek Shopping Center on S. Steele St near Macy's — a temporary location while the old lot is fenced for redevelopment. Organizer: Colorado Fresh Markets. For 2027, an opening day of May 1, 2027 was reported from the organizer's homepage in Dec 2026 (secondary reporting), but the 2027 location was not confirmed — verify both on the organizer's site before you plan a Saturday around it."),
 ("City Park Farmers Market", "Saturdays 8am–1pm · usual season May–Oct · 2026: May 2–Oct 31, 2026",
  "City Park Esplanade, 2551 E. Colfax Ave between Columbine St and E. 17th Ave, with 100-plus vendors. This Saturday market is the current one — older Sunday 'City Park Esplanade Fresh Market' listings are stale, so ignore those. 2027 dates were not posted in our sources."),
 ("South Pearl Street Farmers Market", "Sundays 9am–1pm · usual season May–Nov · 2026: May 3–Nov 8, 2026",
  "The 1400–1500 blocks of S. Pearl St between Iowa and Arkansas, with 170-plus vendors, rain, snow, or shine — only extreme weather cancels. The organizer lists Sundays May–November, 9am–1pm; exact 2027 dates were not posted, though a May 2027 return was promised in secondary reporting."),
 ("Highlands Farmers Market", "Sundays 9am–1pm · usual season May–Oct · 2026: May 10–Oct 25, 2026",
  "Highland Square at W. 32nd Ave and Lowell Blvd. 2027 dates were not posted in our sources — check before the season starts."),
 ("Central Park Farmers Market", "Sundays 8:30am–12:30pm · usual season June–mid-Oct · 2026: Jun 21–Oct 11, 2026",
  "A Sunday-morning market in the Central Park neighborhood with a later start to the season than the others. We could not verify the exact location in the sources we checked, so confirm the address on the organizer or Visit Denver listing before you go. 2027 dates were not posted."),
 ("Union Station — no farmers market in 2026", "Status note, not a market listing",
  "Older listings still show a Saturday farmers market at Union Station, but Denver's 2026 market guide is clear: Union Station did not host a farmers market in 2026. Instead, an Urban Market (arts, crafts, and more) ran Saturdays and Sundays May 30–Aug 16, 2026, 12–6pm at Union Station Plaza. Whether a farmers market returns in 2027 is unknown — check denverunionstation.com."),
]
main = hero("Denver farmers markets", ["Denver farmers", "markets"],
  "Straight answer first: it is late December, and every outdoor market on this page has ended its 2026 season — none of them is open right now. What follows is each market's usual season and day, its 2026 dates, and what is (and is not) known about 2027, so you can plan for spring. Check the organizer before you go.",
  ["Cherry Creek", "City Park", "South Pearl Street", "Highlands", "Central Park", "Seasonal — check before you go"])
main += section("01", "The markets (seasonal)", "All of these are seasonal outdoor markets. 2026 dates below are the evidence for the usual season; 2027 dates were mostly unpublished when we checked on Dec 26, 2026. The one exception: Cherry Creek's reported May 1, 2027 opening, labeled as secondary reporting with its location still to be confirmed.",
  cards(markets))
main += faq([
 ("Are any Denver farmers markets open right now?",
  "Not the outdoor ones on this page — every 2026 season here ended by early November 2026, and it is late December. Winter pop-up markets exist in some years, but we did not verify a full weekly winter farmers market in our sources, so we are not listing one."),
 ("When do Denver farmers markets start in 2027?",
  "Mostly unpublished as of Dec 26, 2026. Cherry Creek's opening day was reported as May 1, 2027 from the organizer's homepage (secondary reporting, location to be confirmed). The others usually start in May (Central Park in June) — check each organizer in spring."),
 ("Does Union Station have a farmers market?",
  "Not in 2026. It hosted an Urban Market instead (Saturdays and Sundays, May 30–Aug 16, 2026). Older Saturday farmers-market listings for Union Station are stale."),
 ("Which market runs longest into fall?",
  "South Pearl Street, which ran Sundays through Nov 8, 2026 — the latest end date on this list."),
])
main += sources_note("Seasons, days, and locations come from Visit Denver's farmers-market listings, organizer pages (Colorado Fresh Markets, South Pearl Street), and Denver's 2026 market guide for the Union Station status note, all checked Dec 26, 2026. One market from our research — a Sunday market at Belleview Station — is deliberately not listed: it appeared only in a secondary guide and we could not confirm it with the organizer. Central Park's exact location likewise was not verified, so no address is given. Cherry Creek's May 1, 2027 opening is secondary reporting from the organizer's homepage with the 2027 location unconfirmed; every other 2027 date here was unpublished when checked.")
main += CTA
build("farmers-markets", main,
  "Denver farmers markets, honestly seasonal: Cherry Creek, City Park, South Pearl Street, Highlands and Central Park — usual seasons, 2026 dates, and 2027 status checked Dec 26, 2026. All 2026 seasons have ended.",
  title="Denver Farmers Markets — Seasons, Days & 2027 Status | Hello Denver",
  jsonld=itemlist("Denver farmers markets", "Seasonal Denver farmers markets and 2027 status, checked Dec 26, 2026.", [m[0] for m in markets[:5]]))
print("done: hikes 10, day-trips 10, parks/trails 11, markets 5 + Union Station status")
