#!/usr/bin/env python3
"""Day 3 (Dec 25, 2026): build 7 Denver food guides from research/day3/*.csv.
Unified coffee-header + pizza-body numbered rank cards. Preview banner/noindex kept.
Also merges fragments into research/guides-sources.csv and refreshes homepage food cards.
"""
import csv, html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CHECKED = "Dec 25, 2026"
GUIDES = {
    "best-restaurants": ("Best Restaurants", "restaurants", "Restaurant",
        "Ten Denver restaurants, ranked by the numbers — not by fame. Each score is a <strong>review-count-weighted composite</strong> of Google, Yelp, and TripAdvisor ratings, so a room with 3,900 reviews counts for more than one with 30."),
    "best-pizza": ("Best Pizza", "pizzerias", "Restaurant",
        "Nine Denver pizzerias where pizza is the core business, ranked by a <strong>review-count-weighted composite</strong> of Google, Yelp, and TripAdvisor ratings — and the top of this list is a photo finish, not a runaway."),
    "best-coffee": ("Best Coffee", "coffee shops", "CafeOrCoffeeShop",
        "Ten Denver coffee shops, ranked by the numbers — not by vibes. Each score is a <strong>review-count-weighted composite</strong> of Google, Yelp, and TripAdvisor ratings, so a shop with 2,300 reviews counts for more than one with 70."),
    "best-breakfast": ("Best Breakfast", "breakfast spots", "Restaurant",
        "Ten Denver breakfast and brunch spots, ranked by a <strong>review-count-weighted composite</strong> of Google, Yelp, and TripAdvisor ratings. Morning plates, diners, and weekend waits — scored, not hyped."),
    "best-burgers": ("Best Burgers", "burger spots", "Restaurant",
        "Eight Denver burger spots cleared our two-platform bar — so this is an honest eight, not a padded Top 10. Each score is a <strong>review-count-weighted composite</strong> of Google, Yelp, and TripAdvisor ratings; where a place is a bar or diner, the score covers its whole menu, not just the burger."),
    "best-tacos": ("Best Tacos", "taco spots", "Restaurant",
        "Ten Denver taco spots, ranked by a <strong>review-count-weighted composite</strong> of Google, Yelp, and TripAdvisor ratings. Birria, al pastor, street tacos, and the cantinas that do them right."),
    "best-mexican-food": ("Best Mexican Food", "Mexican restaurants", "Restaurant",
        "Ten Denver Mexican restaurants, ranked by a <strong>review-count-weighted composite</strong> of Google, Yelp, and TripAdvisor ratings — from Michelin-starred LoHi dining rooms to a Highland tamale counter."),
}
PLAT = [("google", "Google"), ("yelp", "Yelp"), ("tripadvisor", "TripAdvisor")]

def esc(s): return html.escape(s, quote=False)
def total(r): return sum(int(r[k+"_reviews"]) for k,_ in PLAT if r[k+"_rating"])
def plats_used(r): return [n for k,n in PLAT if r[k+"_rating"]]

all_rows = []
for slug, (title, noun, schema_type, hero_sub) in GUIDES.items():
    rows = list(csv.DictReader(open(ROOT/"research/day3"/f"{slug}.csv")))
    rows.sort(key=lambda r: int(r["rank"]))
    all_rows += rows
    n = len(rows)
    # verify composite math + ranking
    for r in rows:
        c = sum(float(r[k+"_rating"])*int(r[k+"_reviews"]) for k,_ in PLAT if r[k+"_rating"]) / total(r)
        assert abs(c - float(r["composite"])) < 0.0015, (slug, r["business"], c)
        assert len(plats_used(r)) >= 2
    assert [float(r["composite"]) for r in rows] == sorted((float(r["composite"]) for r in rows), reverse=True)

    desc = (f"The {n} best-rated {noun} in Denver, Colorado, ranked by a review-count-weighted "
            f"composite of Google, Yelp, and TripAdvisor ratings. Snapshot: {CHECKED}.")
    cards = []
    for r in rows:
        brk = " · ".join(f"<b>{name}</b> {r[k+'_rating']} ({int(r[k+'_reviews']):,} reviews)"
                          for k, name in PLAT if r[k+"_rating"])
        missing = [name for k, name in PLAT if not r[k+"_rating"]]
        miss = (f'<p class="rank-note">{", ".join(missing)}: no verified rating + review count found, '
                f'so it is excluded from this composite.</p>') if missing else ""
        cards.append(f"""          <li class="rank-card">
            <div class="rank-num" aria-hidden="true">{r['rank']}</div>
            <div class="rank-body">
              <div class="rank-name">{esc(r['business'])}</div>
              <div class="rank-addr">{esc(r['address'])}</div>
              <span class="rank-comp">Composite <strong>{float(r['composite']):.3f}</strong></span>
              <div class="rank-break">{brk}</div>
              <p class="rank-note">{esc(r['note'])}</p>{miss}
            </div>
          </li>""")
    top, second = rows[0], rows[1]
    gap = float(top["composite"]) - float(second["composite"])
    race = (f"<strong>Read the top as a close race.</strong> #1 {esc(top['business'])} "
            f"({float(top['composite']):.3f}, {total(top):,} reviews across {' + '.join(plats_used(top))}) "
            f"leads #2 {esc(second['business'])} ({float(second['composite']):.3f}) by {gap:.3f} of a point. "
            f"Review counts move daily, so treat small gaps as ties, not verdicts.")
    streets = []
    for r in rows:
        m = re.sub(r"^\d+\s+", "", r["address"].split(",")[0])
        m = re.sub(r"\s+(Ste|Suite|#).*$", "", m)
        if m not in streets: streets.append(m)
    ticker = '<span class="dot">★</span>'.join(f"<span>{esc(s)}</span>" for s in streets[:6])
    itemlist = {"@context": "https://schema.org", "@type": "ItemList",
        "name": f"{title} in Denver", "description": desc.replace(CHECKED, "2026-12-25"),
        "itemListElement": [
            {"@type": "ListItem", "position": int(r["rank"]),
             "item": {"@type": schema_type, "name": r["business"],
                      "address": {"@type": "PostalAddress",
                                  "streetAddress": r["address"].split(",")[0],
                                  "addressLocality": "Denver", "addressRegion": "CO",
                                  "addressCountry": "US"},
                      "aggregateRating": {"@type": "AggregateRating",
                                          "ratingValue": f"{float(r['composite']):.3f}",
                                          "reviewCount": str(total(r)), "bestRating": "5"}}}
            for r in rows]}
    main = f"""    <main>
      <div class="hero" id="top">
        <div class="wrap hero-in">
          <div class="hero-meta">
            <span class="dateline">Denver, Colorado</span>
            <span class="edition">Guides · Best Of</span>
            <span class="edition">Ratings checked {CHECKED}</span>
          </div>
          <h1>
            <span class="row">{title}</span>
            <span class="row row-cream">in Denver</span>
          </h1>
          <p class="hero-sub">{hero_sub}</p>
          <div class="hero-actions">
            <a class="btn" href="#ranking">See the ranking</a>
            <a class="btn alt" href="#method">How the scores work</a>
          </div>
        </div>
        <div class="ticker" aria-hidden="true">{ticker}</div>
      </div>

      <section class="block wrap" id="ranking">
        <div class="sec-head"><span class="no">No. 01</span><h2>{title} in Denver: the ranking</h2></div>
        <p class="sec-sub">{n} {noun}, Denver city-proper locations only, one location per business. Composite = review-count-weighted average across the platforms with verified data. A place needed verified ratings on <strong>at least 2 platforms</strong> to rank — no invented Top 10.</p>

        <div class="race-box">{race}</div>

        <ol class="rank-list">
{chr(10).join(cards)}
        </ol>

        <div class="full-method" id="method">
          <h3>How this ranking was built</h3>
          <span class="formula">Composite = Σ(rating × review count) ÷ Σ(review count)</span>
          <p>The composite is a review-count-weighted average across the platforms with verified data — a rating backed by 3,000 reviews counts for far more than one backed by 30. A place needed verified ratings (both the rating <em>and</em> the review count) on at least 2 of the 3 platforms (Google, Yelp, TripAdvisor) to rank. Where a platform figure could not be verified, it is excluded from that place's composite and noted on its entry, which is why some entries run on two platforms instead of three — and why the same business can score slightly differently on another guide where a different platform set verified.</p>
          <p>Honest sourcing note: most Google figures here come from aggregator pages that explicitly label them as Google ratings and review counts, checked {CHECKED}; Yelp and TripAdvisor figures are from those platforms' own pages where available, with any exception flagged on the entry. Every entry, rating, count, composite, and source is logged in our research file before it ships.</p>
          <p>Review counts drift daily. This page is a snapshot of <strong>{CHECKED}</strong> — not a permanent verdict. Places open, close, and gain or lose reviews, and the order here will move with them. Scores reflect each whole business, not one dish. Tell us who your favorite is in the comments when we post this guide.</p>
        </div>
      </section>

      <div class="wrap">
        <div class="news-cta">
          <h2>The Denver guide I wish <span class="hl">somebody had handed me</span></h2>
          <p>We ranked the best restaurants the boring way, by actual reviews. Tracked down 26 restaurant legends still standing since 1873. Found the local pros worth calling. Free when you join. Then once a month, one short email: new spots opening, best things to do, stuff worth your time. No spam.</p>
          <a class="btn" href="/join/">Get the free guide</a>
          <div class="fine">Free · No spam · Unsubscribe anytime</div>
        </div>
        <div class="hub-back">
          <a href="/guides/">← All Denver guides</a> · <a href="/">Back to the Hello Denver hub</a>
        </div>
      </div>
    </main>"""

    path = ROOT/slug/"index.html"
    page = path.read_text()
    head, rest = page.split("<main>", 1)
    # coffee skeleton kept its hero before <main>; drop any pre-main hero/ticker
    head = re.sub(r'\s*<div class="hero">.*$', "\n", head, flags=re.S)
    _, tail = rest.split("</main>", 1)
    # refresh meta description / og description
    head = re.sub(r'(<meta name="description" content=")[^"]*(")', rf"\g<1>{desc}\g<2>", head)
    head = re.sub(r'(<meta property="og:description" content=")[^"]*(")', rf"\g<1>{desc}\g<2>", head)
    # replace first ItemList JSON-LD block
    block = '<script type="application/ld+json">\n    ' + json.dumps(itemlist, indent=2, ensure_ascii=False) + '\n    </script>'
    head, nsub = re.subn(r'<script type="application/ld\+json">\s*\{.*?"@type": "ItemList".*?</script>',
                         lambda m: block, head, count=1, flags=re.S)
    assert nsub == 1, slug
    assert "noindex" in head
    path.write_text(head + main + tail)
    print(slug, n, "entries; #1", top["business"], top["composite"])

# merge into guides-sources.csv (expanded schema with per-platform source URLs)
fields = ["guide","rank","business","address","address_source_url","google_rating","google_reviews",
          "google_source_url","yelp_rating","yelp_reviews","yelp_source_url","tripadvisor_rating",
          "tripadvisor_reviews","tripadvisor_source_url","composite","note","checked_date"]
with open(ROOT/"research/guides-sources.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields); w.writeheader()
    for r in all_rows: w.writerow({k: r.get(k, "") for k in fields})
print("guides-sources.csv rows:", len(all_rows))

# homepage food cards + best-of top 5 -> real Denver data
home = (ROOT/"index.html").read_text()
def by_guide(slug): return sorted([r for r in all_rows if r["guide"]==slug], key=lambda r:int(r["rank"]))
pizza, rest_ = by_guide("best-pizza"), by_guide("best-restaurants")
brk, cof = by_guide("best-breakfast"), by_guide("best-coffee")
home = re.sub(r'(<a class="guide" href="/best-pizza/"><h3>Best pizza in Denver</h3><p>).*?(</p>)',
    rf"\g<1>{esc(pizza[0]['business'])} and {esc(pizza[1]['business'])} are in a photo finish at {pizza[0]['composite']} — nine pizzerias ranked by composite reviews.\g<2>", home)
home = re.sub(r'(<a class="guide" href="/best-restaurants/"><h3>Best restaurants</h3><p>).*?(</p>)',
    rf"\g<1>The Top 10, ranked by the numbers — {esc(rest_[0]['business'])} leads at {rest_[0]['composite']}, {esc(rest_[1]['business'])} close behind at {rest_[1]['composite']}.\g<2>", home)
home = re.sub(r'(<a class="guide" href="/best-breakfast/"><h3>Best breakfast</h3><p>).*?(</p>)',
    rf"\g<1>{esc(brk[0]['business'])} leads at {brk[0]['composite']} — the morning plates, the diners, and the weekend waits.\g<2>", home)
home = re.sub(r'(<a class="guide" href="/best-coffee/"><h3>Best coffee</h3><p>).*?(</p>)',
    rf"\g<1>{esc(cof[0]['business'])} leads at {cof[0]['composite']} — the pours, the rooms, and the roasts.\g<2>", home)
home = home.replace("Restaurants, delis, and bakeries all count. Ratings checked late Nov 2026.",
                    f"Independent Denver restaurants only. Ratings checked {CHECKED}.")
top5 = "\n".join(
    f'    <li><span class="rank">{r["rank"]}</span><div><h3>{esc(r["business"])}</h3>'
    f'<p>{esc(r["address"].split(",")[0])} &middot; {esc(r["note"].split(";")[0].split(". Google")[0])}.</p></div>'
    f'<span class="score">{float(r["composite"]):.3f}</span></li>' for r in rest_[:5])
home = re.sub(r'(<ol class="best">).*?(</ol>)', lambda m: m.group(1) + "\n" + top5 + "\n  " + m.group(2), home, flags=re.S)
home = re.sub(r'\s*<p class="fineprint">And the Casa Bonita question.*?</p>', "", home, flags=re.S)
(ROOT/"index.html").write_text(home)
print("homepage food cards + best-of updated")
