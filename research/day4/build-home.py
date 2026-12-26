#!/usr/bin/env python3
"""Day 4: homepage placeholders -> real Denver; guides hub + join + llms fixes."""
import re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]

def sub(pat, repl, text, name, flags=re.S):
    text, n = re.subn(pat, lambda m: repl, text, count=1, flags=flags)
    assert n == 1, name
    return text

h = (ROOT / "index.html").read_text()

h = sub(r'<div class="wordmap".*?</div>', """<div class="wordmap" aria-hidden="true">
    <span class="a">Cherry Creek</span><span class="d">Washington Park</span><span class="c">RiNo</span>
    <span class="b">LoHi</span><span class="e">Capitol Hill</span><span class="d">Park Hill</span>
    <span class="c">Baker</span><span class="b">Platt Park</span><span class="a">Colfax</span>
    <span class="d">Central Park</span><span class="c">University Park</span><span class="b">Sloan&rsquo;s Lake</span>
    <span class="e">Union Station</span><span class="a">16th Street</span><span class="d">Larimer Square</span>
    <span class="c">City Park</span><span class="b">Cheesman Park</span>
  </div>""", h, "wordmap")

h = sub(r'<section id="top-stories">.*?</section>', """<section id="top-stories">
  <div class="sec-head"><span class="sec-num">No. 01</span><h2 class="poster">Top stories</h2></div>
  <div class="rule"></div>
  <div class="tldr">
    <div class="tldr-head"><h3>TL;DR</h3><span class="tldr-note">Too long; didn't read</span></div>
    <ul>
      <li>Post-Christmas weekend, sorted: Zoo Lights, Blossoms of Light, the Mile High Tree, and the Nutcracker all run Sat Dec 26 – Sun Dec 27, 2026.</li>
      <li>Sunny and mild for late December: 46&deg; Saturday, 53&deg; Sunday (weather.com, checked Dec 26, 2026).</li>
      <li>Denver home prices cooled in Nov 2026: metro median $560,000, down 3.45% from a year ago (DMAR).</li>
      <li>Nuggets host the Pacers Sunday, Dec 27 at 6:00 PM MT.</li>
    </ul>
  </div>
  <div class="feature">
    <div>
      <h3>The lights are still on this weekend</h3>
      <p>Christmas Day is behind us, but Denver&rsquo;s big holiday light shows run through the weekend of Dec 26–27, 2026: Zoo Lights at the Denver Zoo, Blossoms of Light at Denver Botanic Gardens, and the Mile High Tree with drone shows at the Tivoli Quad on the Auraria Campus.</p>
      <p>Our weekend guide lists 11 verified listings for Saturday and Sunday — times, places, and prices checked against organizer pages on Dec 26, 2026 — plus two honest warnings: the Christkindlmarket ended Dec 23, and the Skyline Park rink is closed this season.</p>
      <p><a href="/things-to-do-this-weekend/">See the weekend guide &rarr;</a></p>
    </div>
    <div class="stats">
      <div class="stat"><b>11</b><span>verified weekend listings</span></div>
      <div class="stat"><b>53&deg;</b><span>Sunday high, Dec 27</span></div>
      <div class="stat"><b>$560K</b><span>metro median, Nov 2026</span></div>
    </div>
  </div>
</section>""", h, "top stories")

h = sub(r'<section>\n  <div class="sec-head"><span class="sec-num">No\. 02</span>.*?</section>', """<section>
  <div class="sec-head"><span class="sec-num">No. 02</span><h2 class="poster">This week</h2></div>
  <p class="sec-lede">Sat Dec 26, 2026 – Fri Jan 1, 2027. A mild, sunny stretch to close out the year — no snow in this forecast.</p>
  <div class="weather">
    <div class="day"><div class="dow">Sat</div><div class="hi">46&deg;</div><div class="lo">Low 27&deg;</div><div class="cond">Sunny</div></div>
    <div class="day warm"><div class="dow">Sun</div><div class="hi">53&deg;</div><div class="lo">Low 25&deg;</div><div class="cond">Mostly sunny</div></div>
    <div class="day warm"><div class="dow">Mon</div><div class="hi">50&deg;</div><div class="lo">Low 26&deg;</div><div class="cond">Mostly sunny</div></div>
    <div class="day"><div class="dow">Tue</div><div class="hi">46&deg;</div><div class="lo">Low 29&deg;</div><div class="cond">Partly cloudy</div></div>
    <div class="day warm"><div class="dow">Wed</div><div class="hi">53&deg;</div><div class="lo">Low 37&deg;</div><div class="cond">Partly cloudy</div></div>
    <div class="day warm"><div class="dow">Thu</div><div class="hi">59&deg;</div><div class="lo">Low 37&deg;</div><div class="cond">Mostly cloudy</div></div>
    <div class="day warm"><div class="dow">Fri</div><div class="hi">58&deg;</div><div class="lo">Low 37&deg;</div><div class="cond">Mostly sunny</div></div>
  </div>
  <p class="fineprint">Saturday sunset 4:41 PM. Warmest day: Thursday, Dec 31 at 59&deg;. Forecast: weather.com, checked Dec 26, 2026 — refresh before relying on it.</p>
</section>""", h, "this week")

h = sub(r'<section>\n  <div class="sec-head"><span class="sec-num">No\. 03</span>.*?</section>', """<section>
  <div class="sec-head"><span class="sec-num">No. 03</span><h2 class="poster">Good to know</h2></div>
  <div class="rule"></div>
  <ul class="notes">
    <li><strong>Farmers market season is over.</strong> Every Denver market we track has wrapped its 2026 season; our guide lists the usual seasons and days so you can plan for spring.</li>
    <li><strong>SchoolChoice Round 1 is open</strong> for Denver Public Schools, Dec 1, 2026 – Jan 19, 2027, with no advantage for applying early. See our schools guide.</li>
    <li><strong>St. Mary&rsquo;s snowfield melted completely in Sep 2026</strong> — the lake hike is still worth it, but do not go expecting a glacier.</li>
  </ul>
</section>""", h, "good to know")

h = sub(r'<section id="weekend">.*?</section>', """<section id="weekend">
  <div class="sec-head"><span class="sec-num">No. 04</span><h2 class="poster">This weekend</h2></div>
  <p class="sec-lede">Saturday &amp; Sunday, Dec 26, 2026–Dec 27, 2026. Eleven verified listings: holiday lights, the Nutcracker, skating, and Sunday-night Nuggets.</p>
  <div class="top3">
    <article class="pick"><div class="rank">1</div>
      <h3>Zoo Lights</h3>
      <p>Denver Zoo, both nights — peak pricing this weekend, $32.95 adult/senior. Book ahead; details in the weekend guide.</p></article>
    <article class="pick"><div class="rank">2</div>
      <h3>Blossoms of Light</h3>
      <p>Denver Botanic Gardens, both nights — the York Street gardens lit for the holidays.</p></article>
    <article class="pick"><div class="rank">3</div>
      <h3>Mile High Tree + drone shows</h3>
      <p>Tivoli Quad, Auraria Campus, both nights — note the 2026 location; it is not at Civic Center Park this year.</p></article>
  </div>
  <div class="daylist">
    <div>
      <h3>Saturday, Dec 26</h3>
      <ul>
        <li><span class="when">1:00 PM &amp; 6:30 PM</span> — The Nutcracker<br>Colorado Ballet performances Saturday; Sunday matinee 1:00 PM.</li>
        <li><span class="when">11:00 AM–9:00 PM</span> — McGregor Skate<br>McGregor Square ice rink; senior 65+ admission free.</li>
        <li>Plus A Christmas Carol and ELF The Musical at the Denver Center — see the full list.</li>
      </ul>
    </div>
    <div>
      <h3>Sunday, Dec 27</h3>
      <ul>
        <li><span class="when">6:00 PM</span> — Nuggets vs. Pacers<br>Ball Arena, Sunday night.</li>
        <li><span class="when">11:00 AM–6:00 PM</span> — McGregor Skate<br>Shorter Sunday hours.</li>
        <li>Zoo Lights, Blossoms of Light, and the Mile High Tree run again Sunday night.</li>
      </ul>
    </div>
  </div>
  <p style="margin-top:20px"><a class="btn ghost" href="/things-to-do-this-weekend/">All 11 weekend listings &rarr;</a></p>
</section>""", h, "weekend")

for old, new in [
    ("From Bear Creek Lake Park to the top of Green Mountain — the trails, lakes, and picnic spots worth your Saturday.",
     "City Park to Sloan&rsquo;s Lake, Cherry Creek Trail to the High Line Canal — Denver&rsquo;s parks and trails, with acreage and lengths."),
    ("Six areas, six different lives — prices, schools, and who each one suits, from walkable Cherry Creek to Green Mountain.",
     "Ten neighborhoods, ten different lives — prices, character, and who each one suits, from Cherry Creek to Park Hill."),
    ("Programs, discounts, rides, and help for older adults — from Clements to Medicare open enrollment.",
     "Programs, rides, and help for older adults — Denver Office on Aging, RTD Access-a-Ride, and the senior property-tax exemption."),
    ("Bear Creek Lake Park, Green Mountain, Cherry Creek, Heritage Denver, the Cultural Center, Casa Bonita, and the 40 West Arts District.",
     "The Art Museum, Botanic Gardens, Union Station, RiNo murals, Larimer Square, and 10 more Denver staples."),
]:
    assert old in h, old[:40]
    h = h.replace(old, new)

h = sub(r'<section>\n  <div class="sec-head"><span class="sec-num">No\. 07</span>.*?</section>', """<section>
  <div class="sec-head"><span class="sec-num">No. 07</span><h2 class="poster">Start here</h2></div>
  <div class="rule"></div>
  <ul class="notes">
    <li><strong>Just moved to Denver?</strong> Our <a href="/new-resident-101/">New Resident 101</a> covers utilities, trash, DMV, voting, and the library card — official sources only.</li>
    <li><strong>House-hunting?</strong> Start with <a href="/best-neighborhoods/">ten neighborhoods compared</a>, then the <a href="/denver-housing-market/">Nov 2026 market numbers</a>.</li>
    <li>Spot something new going in near you? <a href="/join/">Sign up</a> and send us a tip — openings only land here once they&rsquo;re verified.</li>
  </ul>
</section>""", h, "start here")

h = sub(r'<div class="price">.*?</p>\n    <p><a href="/real-estate/">', """<div class="price">$560,000</div>
    <p><strong>Metro median sale price, Nov 2026</strong> — down 3.45% year over year (DMAR, 11-county metro). Inside the city, Redfin put the median at $575,000. Neighborhood medians vary widely — Cherry Creek runs well past $1.6 million — so the citywide figure is a starting point, not a price for any one street.</p>
    <p><a href="/real-estate/">""", h, "real estate price")

h = sub(r'<p class="poster big">Know.*?</div>\n\n</main>', """<p class="poster big">Know<br><span class="o">Den</span><span class="t">ver.</span></p>
  <p>One free email a month: the Denver guide, local events, new spots, best-of lists, and who to call. No spam.</p>
  <a class="btn" href="/join/">Get Hello Denver free</a>
</div>

</main>""", h, "close")

assert "noindex" in h and "PREVIEW" in h
(ROOT / "index.html").write_text(h)
print("homepage done")

# guides hub fixes
g = (ROOT / "guides/index.html").read_text()
for old, new in [
    ("Cherry Creek, Bear Creek, Casa Bonita, 40 West.", "Museums, gardens, Union Station, RiNo, and more."),
    ("Bear Creek to Green Mountain.", "City Park, Wash Park, Cherry Creek Trail, and more."),
    ("Six areas, six different lives.", "Ten neighborhoods, ten different lives."),
    ("Want all of this and more in your inbox three mornings a week? Join free and get Denver news, events, new openings, guides, and who to call, in five minutes. No spam.",
     "One free email a month: the Denver guide, local events, new spots, best-of lists, and who to call. No spam."),
    ("Free · Mon / Wed / Fri · Unsubscribe anytime", "Free · Monthly · Unsubscribe anytime"),
    ("Guides · Dec 22, 2026", "Guides · Dec 26, 2026"),
]:
    if old in g:
        g = g.replace(old, new)
    else:
        print("guides: NOT FOUND:", old[:50])
assert "noindex" in g
(ROOT / "guides/index.html").write_text(g)
print("guides hub done")

# llms.txt fixes
l = (ROOT / "llms.txt").read_text()
l = l.replace("Companion to the free Hello Denver email (Mon/Wed/Fri). Wake up to Denver.",
              "Companion to the free Hello Denver monthly email and local guide.")
l = l.replace("14 kinds of home help, local pros picked from customer reviews. Featured referral partners are labeled.",
              "14 kinds of home help, 42 local pros picked from customer reviews. No featured or referral partners in Denver at launch; any future featured spots will be labeled.")
(ROOT / "llms.txt").write_text(l)
print("llms done")
