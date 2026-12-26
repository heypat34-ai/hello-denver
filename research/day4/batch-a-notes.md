# Hello Denver Day 4, Batch A research notes — gyms, med spa, dog parks

Checked Dec 26, 2026. Research only; no page HTML edited.

## Method (all three guides)

- BUILD-PLAN composite: Google + Yelp + TripAdvisor, composite = review-count-weighted
  average, minimum 2 platforms with verified rating AND exact review count,
  highest-rated only, honest counts, one location per business, Denver city-proper
  only, permanently closed excluded.
- Google figures come from aggregator pages that explicitly label them Google/Google
  Maps (Day 3 precedent) — disclosed per row in the CSV note. Aggregator crawl dates
  vary, so counts drift between sources; material conflicts are flagged per row.
- Yelp figures are direct Yelp pages where possible; otherwise Apple Maps pages
  explicitly labeled YELP, Yelp search/nearby snippets, or (gyms) Giftly syndication
  whose count exactly matches an independently reported Yelp count — each flagged.
  Apple Maps percentage-only figures were never converted to Yelp stars.
- Rounded counts ("1.2k", "about forty") were never used. Blank platform = searched,
  not verified; it does not mean the business has no listing there.
- TripAdvisor coverage is thin outside food: 1 of 10 gyms, 0 of 10 med spas,
  1 of 3 dog parks had a verified TripAdvisor rating+count.

## Counts and #1s

- best-gyms.csv: **10** entries. #1 Rocky Mountain Flex Fitness, composite 4.890
  (Google 4.9/187, Yelp 4.8/20). Caveat: a Jun 2026 aggregator showed Google
  4.8/205, which would make it #2 behind The Spot — ranking at the top is
  aggregator-sensitive; live Google check recommended before publishing.
- best-med-spa.csv: **10** entries. #1 Eleven11 Laser + Skincare, composite 5.000
  (Google 5.0/154, Yelp 5.0/27).
- best-dog-parks.csv: **3** entries only (see below). #1 Greenway Dog Park,
  composite 4.427 (Google 4.5/990, Yelp 3.6/87).

## Gyms — judgment calls and exclusions

- Scope: full-service/general gyms and large athletic clubs, plus 3 flagged
  **climbing-plus-fitness** facilities (The Spot #2, Movement RiNo #5,
  Übergrippen #6) — they are literally climbing gyms with real fitness areas.
  Strict general-gyms-only cut = 7 entries. Summit Strong (#9) is coaching-led;
  Denver Athletic Club (#10) is a private membership club — both flagged in CSV.
- Excluded by category: yoga/Pilates-only (CorePower, Fierce45), coached
  boutique (F45, Orangetheory, Commit Fitness, FIIT co., Colfax Strong),
  Denver municipal recreation centers (different category; own pass if wanted).
- Excluded, verified but low: Genesis Health Clubs Tabor Center (ex-Colorado
  Athletic Club; Google 3.6/263, Yelp 3.1/164) and Monaco (3.6/138, 2.5/65);
  Life Time Cherry Creek (3.6/255, 3.4/200; also possible Glendale enclave);
  24 Hour Fitness locations (Yelp ~2.2–3.0); Movement Baker (one-location rule,
  RiNo used; Baker ~4.0 Google / 3.2 Yelp).
- Excluded, one platform only / second unverified: Chuze Monaco, VASA Jewell &
  Sheridan, Planet Fitness locations, Staenberg-Loup JCC, Schlessman YMCA,
  Anytime Fitness locations.
- Not open yet: Equinox Cherry Creek (targeted late 2027/early 2028),
  Crunch Hampden (announced, no operating ratings). Closed: Denver Bouldering
  Club, Endorphin LoHi. Out of city: Armbrust (Wheat Ridge), Life Time Denver
  West, suburban Movement/Spot/Übergrippen locations.

## Med spa — judgment calls and exclusions

- **Milan Laser Hair Removal – Northfield dropped despite composite 5.000**
  (Google 5.0/384, Yelp 5.0/10): single-service laser-hair-removal chain, no
  Botox/filler/facials — not a med spa menu. Allure Med Spa (4.700) takes #10.
  Reversible if the guide wants laser-only chains in.
- Category flags kept in: Smoothe Denver (#3, skincare-led, injectables not
  established) and Alchemy Face Bar Hale (#8, facial-bar format with medical
  menu). Strict full-menu cut is 8 deep.
- **Biggest caveat in Batch A:** several of Denver's highest-Google-rated med
  spas are absent purely for lack of a verifiable exact Yelp/TripAdvisor figure:
  The Luxe Room South Denver (Google 5.0/1,488), Rejuvenate MedSpa (5.0/~333),
  GATTONI (5.0/~261), Cheeky Denver (4.9/542), OVME Cherry Creek (4.9/458),
  PREVA (4.8/614), La Fontaine (4.9/~345; Yelp only "about forty"), VITAHL
  Cherry Creek (4.8/238), Raval (4.9/877, also surgery-led), VIVE (4.9/635,
  current status doubtful). RESTOR LoHi (Yelp 4.9/12; aggregator 4.9 on 342–374
  reviews but never explicitly labeled Google) would slot ~#6 at 4.900 if the
  Google figure verifies live. A live Yelp/Google pass on these before
  publishing would materially change the ranking — recommended.
- Weakest sourcing in list: Denver Laser Solutions Yelp (question-page snippet)
  and Facial Aesthetics Yelp (nearby-business snippet); ReDerm address has one
  conflicting practice snippet (Mexico Ave vs Cherry Creek Dr S) — confirm live.
- Geography exclusions: SkinSpirit (Greenwood Village/DTC), Revalla (Littleton),
  Atagi (Lone Tree, surgery-led), SLA (Centennial), suburban Facial
  Aesthetics/RESTOR/Ageless locations. Closed: Ideal Image Denver (915 S
  Colorado Blvd), Venus Med Spa; VITAHL LoDo permanently closed. Below cut:
  LaserAway Denver (composite ~4.344).

## Dog parks — why only 3, and the decision needed

- Scope: official Denver Parks & Recreation off-leash dog parks only (17 current
  locations cross-checked at denvergov.org), dog-park-specific listings only —
  whole-park ratings were not treated as dog-park ratings.
- Only **3** parks clear the minimum-2-platforms bar with exact counts:
  Greenway, Kennedy, Railyard. Yelp/TripAdvisor coverage of city dog parks is
  very sparse; a 6–10 list is not defensible under the stated rule. I did not
  relax the rule silently.
- **Decision for parent/Patrick:** publish an honest top 3 with methodology
  stated, OR consciously relax to Google-only for the near-misses below
  (labelled single-platform) to reach 6. Editorially Berkeley/Lowry/Fuller
  belong on a "best" list; methodologically they break the 2-platform rule.
- Near-misses, Google-only verified (aggregator explicitly labeling Google):
  Berkeley Dog Park 4.4/814 (W 46th Ave & Sheridan; ~2 acres gravel, separate
  high/low-energy areas), Lowry Dog Park 4.4/762 (E 4th Pl & S Yosemite;
  Denver's largest at 4.1 acres, agility features, no water), Fuller Dog Park
  4.4/554 (E 29th Ave & Franklin; ~0.7 acre sand, separate areas),
  Carla Madison Dog Park 4.1/265 (2405 E Colfax Ave). Spot-checked again
  Dec 26: no Yelp/TripAdvisor rating+count surfaced for Berkeley/Lowry/Fuller.
- Park-wide listings only, not ranked: Barnum (park/rec center figures),
  Parkfield, Green Valley Ranch East.
- Excluded: Little Box Car (official list vs "Permanently Closed" snippet —
  unresolved), Paco Sanchez and Skyline Park (city-labeled pop-ups),
  Zeckendorf Plaza (pilot, no rating evidence; Quality Hill superseded),
  Willow Bark (possible May 2026 maintenance closure, status unverified),
  Sonny Lawson and Sanderson Gulch (no labeled Google + second platform).
  Not on current official list: Carpio Sanguinette (park closed through 2026
  for improvements), Cook, Joseph P. Martinez, Rocky Mountain Lake,
  Vanderbilt, Westwood, Wash Park/City Park/Sloan's Lake (no off-leash park).
  Out of scope: Cherry Creek/Chatfield state parks, suburban off-leash areas,
  private dog bars (Skiptown etc.).

## Unverified / live-check list before publishing

1. Gyms top-2 order (Rocky Mountain Flex vs The Spot Google figures conflict
   across aggregators) and Club Form's Jun 2026 Google figure.
2. Med spa: the six-plus Google-only high scorers + RESTOR LoHi; Denver Laser
   Solutions and Facial Aesthetics Yelp; ReDerm street address.
3. Dog parks: whether to relax the 2-platform rule; Little Box Car and Willow
   Bark current status; Greenway small-dog-area and Kennedy acreage conflicts
   (noted in CSV).
