#!/usr/bin/env python3
"""Day 4 (Dec 26, 2026), Batch A: build best-gyms, best-med-spa, best-dog-parks
from research/day4/*.csv (see batch-a-notes.md; flags honored on-page).
Pattern = Day 3 food guides; pagekit supplies hero/section/CTA/build.
Preview banner + noindex asserted intact by pagekit. No photos.
Also merges these 3 guides into research/guides-sources.csv (Day 3 rows untouched).
"""
import csv, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pagekit
from pagekit import esc, CHECKED

ROOT = pagekit.ROOT
PLAT = [("google", "Google"), ("yelp", "Yelp"), ("tripadvisor", "TripAdvisor")]

GUIDES = {
    "best-gyms": {
        "title": "Best Gyms", "noun": "gyms", "schema": "ExerciseGym",
        "page_title": "Best Gyms in Denver — Hello Denver",
        "desc": ("The 10 best-rated gyms in Denver, Colorado — full-service gyms and athletic clubs, "
                 "plus flagged climbing-plus-fitness gyms — ranked by a review-count-weighted composite "
                 f"of Google, Yelp, and TripAdvisor ratings. Snapshot: {CHECKED}."),
        "hero_sub": ("Ten Denver gyms, ranked by the numbers — not by the tour. Each score is a "
                     "<strong>review-count-weighted composite</strong> of Google, Yelp, and TripAdvisor "
                     "ratings. Three entries are climbing gyms with real fitness areas and are flagged "
                     "as such on their cards; one is a private membership club, also flagged."),
        "sec_sub": ("10 gyms, Denver city-proper locations only, one location per business. Full-service "
                    "and general gyms plus large athletic clubs — and three flagged climbing-plus-fitness "
                    "gyms (#2, #5, #6), which are literally climbing gyms with fitness floors. A strict "
                    "general-gyms-only cut would be 7 deep. #9 is coaching-led and #10 is a private "
                    "membership club; both are flagged on their cards. Composite = review-count-weighted "
                    "average across the platforms with verified data. A gym needed verified ratings on "
                    "<strong>at least 2 platforms</strong> to rank — no invented Top 10."),
        "race_extra": (" One honest caveat at the very top: aggregators disagree on #1's Google figure — "
                       "another aggregator showed Rocky Mountain Flex Fitness at Google 4.8 on 205 reviews "
                       "in Jun 2026, which would put The Spot Bouldering Gym first. Treat #1 vs. #2 as "
                       "unsettled until a live Google check."),
        "method_extra": (
            "<p>Scope, plainly: yoga- and Pilates-only studios and coached boutique formats (F45, "
            "Orangetheory, and the like) are a different product and are not ranked here; neither are "
            "Denver's municipal recreation centers. TripAdvisor coverage of gyms is thin — only 1 of "
            "these 10 had a verified TripAdvisor rating and count, so most composites here run on "
            "Google + Yelp.</p>"),
        "yelp_note": ("Yelp figures are from Yelp's own pages where available; exceptions are flagged on "
                      "the entry — Apple Maps pages explicitly labeled Yelp, Yelp search snippets, and "
                      "Giftly syndication whose count matches an independently reported Yelp count."),
    },
    "best-med-spa": {
        "title": "Best Med Spas", "noun": "med spas", "schema": "HealthAndBeautyBusiness",
        "page_title": "Best Med Spas in Denver — Hello Denver",
        "desc": ("The 10 best-rated med spas in Denver, Colorado, ranked by a review-count-weighted "
                 "composite of Google and Yelp ratings (no TripAdvisor figure could be verified for any "
                 f"of the 10). Snapshot: {CHECKED}."),
        "hero_sub": ("Ten Denver med spas, ranked by the numbers — not by the Instagram grid. Each score "
                     "is a <strong>review-count-weighted composite</strong> of Google and Yelp ratings. "
                     "Read the method note before you book: some of Denver's highest-rated spas on Google "
                     "are missing here, and we say why."),
        "sec_sub": ("10 med spas, Denver city-proper locations only, one location per business. "
                    "Composite = review-count-weighted average across the platforms with verified data. "
                    "A spa needed verified ratings on <strong>at least 2 platforms</strong> to rank — "
                    "no invented Top 10."),
        "race_extra": (" #3 and #4 are effectively tied at 4.984, separated by less than a ten-thousandth "
                       "of a point before rounding."),
        "method_extra": (
            "<p><strong>TripAdvisor was verified for none of these 10</strong> — no med spa here had a "
            "TripAdvisor rating and exact review count we could verify, so every composite on this page "
            "runs on Google + Yelp only.</p>"
            "<p><strong>Who is missing, and why:</strong> several of Denver's highest-Google-rated med "
            "spas are absent purely because we could not verify an exact second-platform (Yelp or "
            "TripAdvisor) rating and count for them — among them The Luxe Room South Denver (Google 5.0 "
            "on 1,488 reviews), Rejuvenate MedSpa (Google 5.0 on about 333), GATTONI (Google 5.0 on "
            "about 261), Cheeky Denver (Google 4.9 on 542), OVME Cherry Creek (Google 4.9 on 458), "
            "PREVA (Google 4.8 on 614), and VITAHL Cherry Creek (Google 4.8 on 238). Their absence is "
            "a sourcing limit, not a quality verdict, and a live second-platform check on them could "
            "materially change this ranking. Single-service laser-hair-removal-only chains are also "
            "excluded — that is not a med spa menu. Two category flags stay in and are labeled on their "
            "cards: #3 is skincare-led with injectables not established, and #8 is a facial-bar format "
            "with a medical menu; a strict full-menu cut would be 8 deep.</p>"),
        "yelp_note": ("Yelp figures are from Yelp's own pages where available; exceptions are flagged on "
                      "the entry — Apple Maps pages explicitly labeled Yelp, and Yelp search, question-page, "
                      "or nearby-business snippets where the direct page did not surface."),
    },
    "best-dog-parks": {
        "title": "Best Dog Parks", "noun": "off-leash dog parks", "schema": "Park",
        "page_title": "Best Dog Parks in Denver — Hello Denver",
        "desc": ("The 3 best-rated off-leash dog parks in Denver, Colorado that cleared our two-platform "
                 "bar, ranked by a review-count-weighted composite of Google, Yelp, and TripAdvisor "
                 f"ratings — plus unranked Google-only near-misses. Snapshot: {CHECKED}."),
        "hero_sub": ("An honest top 3 — because only three of Denver's official off-leash dog parks "
                     "cleared our bar. Each score is a <strong>review-count-weighted composite</strong> "
                     "of Google, Yelp, and TripAdvisor ratings, and a park needed verified ratings on "
                     "at least 2 platforms to rank. The popular parks that fell short on sourcing are "
                     "listed unranked below, not padded into the ranking."),
        "sec_sub": ("3 off-leash dog parks — every official Denver Parks &amp; Recreation off-leash park "
                    "was checked, and only these three had verified ratings (rating <em>and</em> exact "
                    "review count) on <strong>at least 2 platforms</strong>. Yelp and TripAdvisor "
                    "coverage of city dog parks is very sparse, so this is an honest top 3, not a padded "
                    "Top 10. We did not relax the rule to make the list longer."),
        "race_extra": (" #2 Kennedy Dog Park's composite is effectively Google-driven — its TripAdvisor "
                       "base is just 2 reviews — so read its score as a Google score with a footnote."),
        "method_extra": (
            "<p>Scope, plainly: official Denver Parks &amp; Recreation off-leash dog parks only, with "
            "dog-park-specific listings only — a whole park's rating was never treated as its dog "
            "park's rating. TripAdvisor coverage is thin here too: only 1 of these 3 had a verified "
            "TripAdvisor rating and count. State-park off-leash areas (Cherry Creek, Chatfield), "
            "suburban dog parks, and private dog bars are out of scope for this list.</p>"),
        "yelp_note": ("Yelp figures are from Yelp's own pages where available; the one exception is "
                      "flagged on its entry (an Apple Maps page explicitly labeled Yelp)."),
    },
}

# Google-only near-misses for dog parks (batch-a-notes.md): unranked, single-platform.
DOG_NEAR_MISSES = [
    ("Berkeley Dog Park", "W 46th Ave & Sheridan · Google 4.4 (814 reviews) — single platform, unranked",
     "About 2 acres of gravel with separate high- and low-energy areas. No Yelp or TripAdvisor rating "
     "and exact count could be verified, so it cannot rank under our two-platform rule — Google only."),
    ("Lowry Dog Park", "E 4th Pl & S Yosemite · Google 4.4 (762 reviews) — single platform, unranked",
     "Denver's largest off-leash park at 4.1 acres, with agility features and no water on site. "
     "No verifiable second platform — Google only."),
    ("Fuller Dog Park", "E 29th Ave & Franklin · Google 4.4 (554 reviews) — single platform, unranked",
     "About 0.7 acre of sand with separate areas. No verifiable second platform — Google only."),
]

def total(r):
    return sum(int(r[k + "_reviews"]) for k, _ in PLAT if r[k + "_rating"])

def plats_used(r):
    return [n for k, n in PLAT if r[k + "_rating"]]

batch_rows = []
for slug, cfg in GUIDES.items():
    rows = list(csv.DictReader(open(ROOT / "research/day4" / f"{slug}.csv")))
    rows.sort(key=lambda r: int(r["rank"]))
    batch_rows += rows
    n = len(rows)
    # verify composite math, min-2-platforms, ranking order
    for r in rows:
        assert r["guide"] == slug, (slug, r["business"])
        assert r["checked_date"] == "2026-12-26", (slug, r["business"])
        c = sum(float(r[k + "_rating"]) * int(r[k + "_reviews"])
                for k, _ in PLAT if r[k + "_rating"]) / total(r)
        assert abs(c - float(r["composite"])) < 0.0015, (slug, r["business"], c)
        assert len(plats_used(r)) >= 2, (slug, r["business"])
    assert [int(r["rank"]) for r in rows] == list(range(1, n + 1)), slug
    assert [float(r["composite"]) for r in rows] == \
        sorted((float(r["composite"]) for r in rows), reverse=True), slug

    cards = []
    for r in rows:
        brk = " · ".join(f"<b>{name}</b> {r[k + '_rating']} ({int(r[k + '_reviews']):,} reviews)"
                          for k, name in PLAT if r[k + "_rating"])
        cards.append(f"""          <li class="rank-card">
            <div class="rank-num" aria-hidden="true">{r['rank']}</div>
            <div class="rank-body">
              <div class="rank-name">{esc(r['business'])}</div>
              <div class="rank-addr">{esc(r['address'])}</div>
              <span class="rank-comp">Composite <strong>{float(r['composite']):.3f}</strong></span>
              <div class="rank-break">{brk}</div>
              <p class="rank-note">{esc(r['note'])}</p>
            </div>
          </li>""")

    top, second = rows[0], rows[1]
    gap = float(top["composite"]) - float(second["composite"])
    race = (f"<strong>Read the top as a close race.</strong> #1 {esc(top['business'])} "
            f"({float(top['composite']):.3f}, {total(top):,} reviews across "
            f"{' + '.join(plats_used(top))}) leads #2 {esc(second['business'])} "
            f"({float(second['composite']):.3f}) by {gap:.3f} of a point. "
            f"Review counts move daily, so treat small gaps as ties, not verdicts."
            + cfg["race_extra"])

    method = f"""<div class="full-method" id="method">
          <h3>How this ranking was built</h3>
          <span class="formula">Composite = Σ(rating × review count) ÷ Σ(review count)</span>
          <p>The composite is a review-count-weighted average across the platforms with verified data — a rating backed by 3,000 reviews counts for far more than one backed by 30. A place needed verified ratings (both the rating <em>and</em> the exact review count) on at least 2 of the 3 platforms (Google, Yelp, TripAdvisor) to rank. Where a platform figure could not be verified, it is excluded from that place's composite and noted on its entry, which is why some entries run on two platforms instead of three. Rounded counts were never used, one location per business, Denver city-proper only, and permanently closed places are excluded.</p>
          <p>Honest sourcing note: Google figures here come from aggregator pages that explicitly label them as Google or Google Maps ratings and review counts, checked {CHECKED}; aggregator crawl dates vary, so counts drift between sources and material conflicts are flagged on the entry. {cfg['yelp_note']} TripAdvisor figures are from TripAdvisor's own pages where verified. Every entry, rating, count, composite, and source is logged in our research file before it ships.</p>
          {cfg['method_extra']}
          <p>Review counts drift daily. This page is a snapshot of <strong>{CHECKED}</strong> — not a permanent verdict. Places open, close, and gain or lose reviews, and the order here will move with them. Scores reflect each whole business, not one visit. Tell us who your favorite is in the comments when we post this guide.</p>
        </div>"""

    body = (f'<div class="race-box">{race}</div>\n\n'
            f'        <ol class="rank-list">\n' + "\n".join(cards) + "\n        </ol>\n\n"
            f"        {method}")

    streets = []
    for r in rows:
        m = re.sub(r"^\d+\s+", "", r["address"].split(",")[0])
        m = re.sub(r"\s+(Ste|Suite|#).*$", "", m)
        if m not in streets:
            streets.append(m)

    itemlist = {"@context": "https://schema.org", "@type": "ItemList",
                "name": f"{cfg['title']} in Denver", "description": cfg["desc"],
                "itemListElement": [
                    {"@type": "ListItem", "position": int(r["rank"]),
                     "item": {"@type": cfg["schema"], "name": r["business"],
                              "address": {"@type": "PostalAddress",
                                          "streetAddress": r["address"].split(",")[0],
                                          "addressLocality": "Denver", "addressRegion": "CO",
                                          "addressCountry": "US"},
                              "aggregateRating": {"@type": "AggregateRating",
                                                  "ratingValue": f"{float(r['composite']):.3f}",
                                                  "reviewCount": str(total(r)), "bestRating": "5"}}}
                    for r in rows]}

    main = pagekit.hero("Guides · Best Of", [cfg["title"], "in Denver"], cfg["hero_sub"],
                        streets[:6],
                        actions=(("See the ranking", "#ranking"),
                                 ("How the scores work", "#method")))
    main += "\n\n      " + pagekit.section(
        "No. 01", f"{cfg['title']} in Denver: the ranking", cfg["sec_sub"], body, sid="ranking")
    if slug == "best-dog-parks":
        main += "\n\n      " + pagekit.section(
            "No. 02", "Near-misses: popular, but unranked",
            "These three are well-loved and well-reviewed on Google — but Google is the <strong>only</strong> "
            "platform where we could verify a rating and exact count for them, so under our "
            "two-platform rule they are listed here unranked, with their Google figures labeled "
            "single-platform. Editorially they belong in any conversation about Denver's best dog "
            "parks; methodologically they do not clear the bar, and we would rather say that plainly "
            "than pad the ranking.",
            pagekit.cards(DOG_NEAR_MISSES), sid="near-misses")
    main += "\n\n      " + pagekit.CTA

    pagekit.build(slug, main, cfg["desc"], title=cfg["page_title"], jsonld=itemlist)
    print(slug, n, "entries; #1", top["business"], top["composite"])

# merge into guides-sources.csv: replace any rows for these guides, keep others untouched
fields = ["guide", "rank", "business", "address", "address_source_url", "google_rating",
          "google_reviews", "google_source_url", "yelp_rating", "yelp_reviews", "yelp_source_url",
          "tripadvisor_rating", "tripadvisor_reviews", "tripadvisor_source_url", "composite",
          "note", "checked_date"]
assert len(fields) == 17
src = ROOT / "research/guides-sources.csv"
with open(src, newline="") as f:
    reader = csv.DictReader(f)
    assert reader.fieldnames == fields, reader.fieldnames
    kept = [r for r in reader if r["guide"] not in GUIDES]
for r in batch_rows:
    assert set(r) == set(fields), r["business"]
with open(src, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader()
    for r in kept + batch_rows:
        w.writerow({k: r.get(k, "") for k in fields})
print("guides-sources.csv:", len(kept), "kept +", len(batch_rows), "batch A =",
      len(kept) + len(batch_rows), "rows")

# verify: no placeholder text, preview banner/noindex intact
for slug in GUIDES:
    page = (ROOT / slug / "index.html").read_text()
    for bad in ("Lakewood", "Belmar", "Casa Bonita", "Green Mountain"):
        assert bad.lower() not in page.lower(), (slug, bad)
    assert "noindex" in page and "PREVIEW" in page, slug
print("placeholder + preview checks passed")
