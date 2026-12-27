# Hello Denver — Launch Packet (Day 5, Dec 26, 2026)

Status: **LIVE Dec 26, 2026** on Patrick explicit go. 56 pages, banner/noindex removed (thanks pages keep noindex), launch robots with AI crawlers allowed, GA4 G-3R2XPW7KP6, forms wired/tested, Resend segment hello-denver, guide PDF live. Search Console/Bing submission pending browser step. No business contacted, no newsletter,
no Facebook (Denver = directory + monthly email list only, locked Dec 24, 2026).

## What Patrick does first (only Patrick)
1. Buy **hellodenver.co** at Porkbun — checked Dec 24, 2026 at **$15.76 first
   year / $31.20 renewal** (Namecheap was $19.98 / $45.48). Re-check price at
   checkout; do not buy hellodenver.com (premium, $8,500 at Namecheap Dec 24).
   Optional defensive buys at same Porkbun pricing, only if Patrick wants them:
   helloarvada.co, hellohighlandsranch.co, helloparker.co, hellocastlerock.co
   (all available Dec 24, 2026, none premium).
2. Tell Duke the domain is bought. Duke does everything after that with Patrick
   approving account steps. Duke never buys domains or asks for passwords/keys
   in chat; account logins go through secure entry / invites.

## Exact placeholders to replace at launch (complete list, verified Dec 26, 2026)
| Placeholder | Where | Launch fix |
|---|---|---|
| `G-XXXXXXXXXX` (GA4 ID, 2x per page, all 54 pages) | every page head | Create GA4 property for hellodenver.co, swap ID sitewide, register 4 event-scoped custom dimensions: business_name, link_type, business_category, business_city |
| `REPLACE_BEFORE_LAUNCH` access_key | /ai-snapshot/ form (Web3Forms) | Real Web3Forms key for hello@hellodenver.co; test submit; confirm redirect to /ai-snapshot/thanks/ |
| `REPLACE_BEFORE_LAUNCH` access_key | /directory/join/ form (Web3Forms) | Same; test submit; confirm /directory/join/thanks/ |
| `REPLACE_BEFORE_LAUNCH` + `action="#"` | /join/ signup form | Wire to Resend (below), NOT Web3Forms; remove preview notice box |
| noindex meta (all 54 pages) | every page head | Remove only at go-live, after DNS + forms verified |
| Preview banner (all 54 pages) | every page body | Remove only at go-live |
| robots.txt `Disallow: /` | /robots.txt | Replace with Lakewood launch robots (AI crawlers allowed) + Sitemap line |
| hello@hellodenver.co (referenced, not yet real) | /ai-snapshot/, /directory/join/, thanks pages | Cloudflare Email Routing to Patrick's Gmail + send-as, or Resend domain; test both directions |
| og-image.png | referenced by all pages | Created Dec 26, 2026 (branded text card, no fake place photo) — replace with real skyline photo when Patrick supplies one (PHOTO-NEEDS.md Priority 1) |

Already wired, no launch work needed: outbound-click tracking
(/assets/outbound-tracking.js on all 54 pages, DEFAULT_CITY Denver, fires GA4
`outbound_click` once real GA ID is in), canonicals/meta/schema for
hellodenver.co, sitemap.xml (52 URLs; 2 thanks pages excluded on purpose),
llms.txt, _redirects (/landscaping-snow-removal/ -> /landscapers/ 301).

## GitHub + Cloudflare Pages + DNS sequence (Duke drives, Patrick approves)
1. Create GitHub repo `heypat34-ai/hello-denver` (mirror of good-morning-lakewood
   naming), push this preview repo. Note: git/SSH runs as root; if push fails
   after a VM restart, copy /home/hatch/.ssh/config to /root/.ssh/config first.
2. Cloudflare: add site hellodenver.co (Patrick's existing Cloudflare account,
   same as hellolakewood.co / sweatplunge.com). Cloudflare gives 2 nameservers.
3. Porkbun: set nameservers to the Cloudflare pair. Wait for Cloudflare
   "active" (minutes to a few hours). Do not remove noindex before this.
4. Cloudflare Pages: create project `hellodenver` connected to the GitHub repo,
   production branch main, no build command, output directory = repo root.
   Deploy; verify on the *.pages.dev URL first (banner/noindex still on).
5. Pages custom domains: add hellodenver.co and www.hellodenver.co; add the
   301 www -> apex and pages.dev -> apex redirects (same fix as Lakewood/
   Sweat Plunge Dec 19-20, 2026, so there is one canonical host).
6. Email: Cloudflare Email Routing hello@hellodenver.co -> Patrick's Gmail;
   verify a test message both ways before forms go live.
7. GA4: create property + web stream for https://hellodenver.co, swap
   G-XXXXXXXXXX sitewide, register the 4 custom dimensions, deploy, verify
   Realtime sees a visit and an outbound_click test click.
8. Forms: real Web3Forms keys into /ai-snapshot/ and /directory/join/;
   test-submit both, confirm emails arrive and thanks pages show.
9. Resend signup wiring (below) for /join/.
10. Weekend page: /things-to-do-this-weekend/ is dated Dec 26-27, 2026 and
    goes stale after Dec 27, 2026. Decision needed at launch: refresh it for
    the coming weekend before go-live, or launch with it clearly dated and
    refresh that week. Homepage weather/top-story are also dated Dec 26-Jan 1;
    refresh both in the same launch pass. Do not launch with stale weekend copy
    presented as current.
11. Go-live commit (only on Patrick's explicit go): remove noindex + banner
    sitewide, swap robots.txt, bump sitemap lastmod, push, verify live pages
    by loading them (never call it live from deploy status alone).
12. Search Console: add hellodenver.co property (Domain property via Cloudflare
    DNS TXT), submit sitemap.xml. Bing Webmaster Tools likewise. Verify
    indexing request for homepage + /directory/ + /ai-snapshot/.
13. Post-launch checks: every form, GA Realtime, outbound_click, www/pages.dev
    301s, canonical host, mobile spot-check, first-week Search Console look.

## Denver email list wiring (locked model, Dec 24, 2026)
One list per town, one monthly email, multiple doors in. Beehiiv stays
Lakewood-only; Denver list lives in **Resend** (marketing: contacts, segments,
broadcasts, automations; free tier reported Dec 24, 2026 as 1,000 contacts /
3 segments — re-verify at setup).
- Segment: `hello-denver` (one segment for the whole town list).
- Source tags on every signup (same list, never separate lists):
  `join-page`, `market-update`, `downsizing-kit`, `new-resident-checklist`,
  `directory` — section boxes on /denver-housing-market/, /senior-downsizing/,
  /new-resident-101/ feed the same segment with their tag. (Section boxes are
  launch-pass additions; /join/ form already carries hidden source=join-page.)
- Offer: free Denver local guide PDF delivered on signup + one monthly
  best-things-to-do email. Guide PDF does not exist yet — build from existing
  Denver guides (best-of top picks, neighborhoods, who to call) before the
  form promises it, or launch form copy must not promise a guide that is not
  ready. Flagged, not built Dec 26, 2026.
- Automation: welcome email on signup delivering guide PDF link; monthly
  broadcast to the segment; unsubscribe handled by Resend.
- Sending domain: verify hellodenver.co in Resend (DKIM/SPF DNS records in
  Cloudflare) before first broadcast; test deliverability to Patrick first
  (Issue #20 landed in his spam Dec 25, 2026 — check spam folder on test).

## Verified Dec 26, 2026 (Day 5 QA)
- 54 pages, all preview banner + noindex, footer "Hello Denver is part of
  Hello Directories." on all 54, unique titles, one H1 per page.
- Directory: 42 pros, category counts 4/4/4/3/2/4/2/3/4/2/3/2/2/3 sum to 42;
  no Featured/referral partners, no pay-to-rank claim.
- Guides: food 67 entries (Day 3) + Day 4 composite gyms/med-spa/dog-parks;
  honest counts, sources in research/guides-sources.csv (90 rows).
- Zero broken internal links, zero visible ISO dates (US style throughout),
  all JSON-LD parses, canonicals on hellodenver.co, sitemap 52 URLs.
- Broker block (Patrick Smith, Independent Broker, CO Lic #033958,
  303-564-1831) on real-estate + downsizing + seniors pages.
- Zero leftover Lakewood placeholder content: remaining "Lakewood" mentions
  are legit (Lakewood-based pros serving Denver, Green Mountain hike,
  sister-site line on /join/). Zero desk-checked / beehiiv / Facebook claims.

## Defects found and fixed Dec 26, 2026
1. Mon/Wed/Fri newsletter claims left on /join/ schema and both
   /senior-downsizing/ CTAs — rewritten to monthly model.
2. Homepage canonical was relative "/" — now https://hellodenver.co/.
3. /best-day-trips/ missing Hello Directories footer line + stale Dec 6 date
   — fixed, restamped Dec 26, 2026.
4. JSON-LD missing on /ai-snapshot/, /directory/join/, both thanks pages — added.
5. og-image.png referenced by all pages but file missing — created branded card.
6. Sitemap lastmod stale — restamped 2026-12-26.

## Known unverified / flagged (disclosed on-page, not launch blockers)
- Gyms #1/#2 order aggregator-sensitive; med-spa TripAdvisor verified for none
  of 10; 11 schools' GreatSchools ratings omitted as unverified; Colorado
  Estate Sales live Google count to confirm; DMAR days/supply secondary-
  attributed; Zoo Lights peak pricing + McGregor Skate $6-vs-$7 conflict noted
  on weekend page; farmers markets all 2026 seasons ended.
- Photos: none on site (text cards like Lakewood). PHOTO-NEEDS.md is the list;
  skyline/Union Station/Cherry Creek North first. No AI/stock substitutes.
- Denver Featured partners: launch without; A Move Handled With Care + Square
  One preferred-partner outreach is Patrick's, no label until agreement.
