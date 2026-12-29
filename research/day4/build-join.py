#!/usr/bin/env python3
"""Day 4: /join/, Denver email model (one list, monthly, guide+events), form placeholder."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pagekit import hero, section, cards, faq, build

main = hero("Join · Free", ["Join Hello", "Denver"],
    "One free email a month, the Denver guide, local events, new spots, best-of lists, and who to call. "
    "Sign up once and the free local guide comes with it. No spam, unsubscribe anytime.",
    ["Monthly email", "Free Denver guide", "Local events", "Best-of lists", "Who to call"],
    actions=(("Sign up free", "#signup"), ("What you get", "#what")))
main += section("No. 01", "What you get", "One list, one monthly email, not a daily newsletter.",
    cards([
        ("The free Denver guide", "Sent when you sign up",
         "Neighborhoods, parks, best-of lists, and the practical stuff, the pages on this site, gathered into one guide."),
        ("One email a month", "Events + what is new",
         "Local events worth leaving the house for, new openings we have verified, and new guides as they publish."),
        ("Who to call", "Directory updates",
         "When the Denver directory adds a trade or a pro, you will hear about it in the monthly email, not in a separate blast."),
    ]), sid="what")
main += section("No. 02", "Sign up", "",
    """<div class="race-box" id="signup"><strong>Signup form connects at launch.</strong>
    This preview page carries a placeholder form key (REPLACE_BEFORE_LAUNCH); the live form will deliver the
    free guide and add you to the one monthly Denver list.</div>
    <form method="post" action="#" aria-label="Hello Denver signup (preview placeholder)">
      <input type="hidden" name="access_key" value="REPLACE_BEFORE_LAUNCH">
      <input type="hidden" name="source" value="join-page">
      <p><label>Email address<br><input type="email" name="email" required placeholder="you@example.com"></label></p>
      <p><button class="btn" type="submit">Sign up free</button></p>
      <div class="fine">Free · Monthly · No spam · Unsubscribe anytime</div>
    </form>""", sid="signup-sec")
main += faq([
    ("How often will you email me?",
     "Once a month, plus the free guide when you sign up. Hello Denver does not run a daily or three-morning newsletter; that is our sister site in Lakewood."),
    ("Is it really free?",
     "Yes. The guide and the monthly email are free; local businesses support the site through the directory and clearly labeled featured spots."),
])
main += """<div class="wrap"><div class="hub-back">
  <a href="/guides/">← All Denver guides</a> · <a href="/">Back to the Hello Denver hub</a></div></div>"""
build("join", main,
      "Join Hello Denver free: the local guide plus one monthly email with Denver events, new spots, best-of lists, and who to call.",
      title="Join Hello Denver: Free Denver, Colorado Guide and Monthly Email")
