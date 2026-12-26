#!/usr/bin/env python3
"""Day 4 (Dec 26, 2026) page builder kit: reuse each skeleton page's head/header/footer,
replace <main> with real Denver content. Preview banner + noindex asserted intact."""
import html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CHECKED = "Dec 26, 2026"
BROKER = """<div class="race-box"><strong>Patrick Smith, Independent Broker | CO Lic #033958</strong> · Denver Senior Property Solutions<br>
Call or text <a href="tel:+13035641831">303-564-1831</a> — a free, no-pressure conversation about the house and the options.</div>"""
CTA = """<div class="wrap">
        <div class="news-cta">
          <h2>Get Denver in your inbox — <span class="hl">free</span></h2>
          <p>One email a month: the free Denver guide, local events, new spots, and more best-of lists like this one.</p>
          <a class="btn" href="/join/">Sign up free</a>
          <div class="fine">Free · Monthly · No spam · Unsubscribe anytime</div>
        </div>
        <div class="hub-back">
          <a href="/guides/">← All Denver guides</a> · <a href="/">Back to the Hello Denver hub</a>
        </div>
      </div>"""

def esc(s): return html.escape(str(s), quote=False)

def hero(kicker, title_rows, sub, ticker_items, actions=(("See the guide", "#guide"),)):
    ticker = '<span class="dot">★</span>'.join(f"<span>{esc(t)}</span>" for t in ticker_items[:7])
    rows = "\n            ".join(
        f'<span class="row{" row-cream" if i == 1 else ""}">{esc(r)}</span>'
        for i, r in enumerate(title_rows))
    btns = "\n            ".join(
        f'<a class="btn{" alt" if i else ""}" href="{href}">{esc(label)}</a>'
        for i, (label, href) in enumerate(actions))
    return f"""<div class="hero" id="top">
        <div class="wrap hero-in">
          <div class="hero-meta">
            <span class="dateline">Denver, Colorado</span>
            <span class="edition">{esc(kicker)}</span>
            <span class="edition">Checked {CHECKED}</span>
          </div>
          <h1>
            {rows}
          </h1>
          <p class="hero-sub">{sub}</p>
          <div class="hero-actions">
            {btns}
          </div>
        </div>
        <div class="ticker" aria-hidden="true">{ticker}</div>
      </div>"""

def section(no, title, sub, body, sid="guide"):
    return f"""<section class="block wrap" id="{sid}">
        <div class="sec-head"><span class="no">{esc(no)}</span><h2>{esc(title)}</h2></div>
        {f'<p class="sec-sub">{sub}</p>' if sub else ''}
        {body}
      </section>"""

def cards(items):
    """items: (name, meta, body_html) -> rank-card style list without numbers"""
    out = []
    for name, meta, body in items:
        out.append(f"""<li class="rank-card"><div class="rank-body">
              <div class="rank-name">{esc(name)}</div>
              {f'<div class="rank-addr">{esc(meta)}</div>' if meta else ''}
              <p class="rank-note">{body}</p>
            </div></li>""")
    return '<ol class="rank-list">\n' + "\n".join(out) + "\n</ol>"

def faq(pairs):
    items = "\n".join(
        f'<div class="faq"><h3 class="faq-title">{esc(q)}</h3><div class="faq-body"><p>{a}</p></div></div>'
        for q, a in pairs)
    return section("FAQ", "Quick answers", "", items, sid="faq")

def sources_note(text):
    return f"""<div class="full-method" id="sources">
          <h3>Sources &amp; honesty note</h3>
          <p>{text}</p>
          <p>Checked {CHECKED}. Prices, hours, ratings, and seasons change — confirm on the source before you go or sign anything. Spotted something out of date? Tell us and we will fix it.</p>
        </div>"""

def build(slug, main_html, description, title=None, jsonld=None):
    path = ROOT / slug / "index.html"
    page = path.read_text()
    head, rest = page.split("<main>", 1)
    head = re.sub(r'\s*<div class="hero">.*$', "\n", head, flags=re.S)
    _, tail = rest.split("</main>", 1)
    desc = html.escape(description, quote=True)
    head = re.sub(r'(<meta name="description" content=")[^"]*(")', rf"\g<1>{desc}\g<2>", head)
    head = re.sub(r'(<meta property="og:description" content=")[^"]*(")', rf"\g<1>{desc}\g<2>", head)
    if title:
        t = html.escape(title, quote=True)
        head = re.sub(r"<title>.*?</title>", f"<title>{esc(title)}</title>", head, flags=re.S)
        head = re.sub(r'(<meta property="og:title" content=")[^"]*(")', rf"\g<1>{t}\g<2>", head)
    if jsonld is not None:
        block = ('<script type="application/ld+json">\n    '
                 + json.dumps(jsonld, indent=2, ensure_ascii=False) + '\n    </script>')
        head, n = re.subn(r'<script type="application/ld\+json">.*?</script>',
                          lambda m: block, head, count=1, flags=re.S)
        if n == 0:
            head = head.replace("</head>", "    " + block + "\n  </head>")
    assert "noindex" in head, slug
    assert "PREVIEW" in head, slug
    path.write_text(head + "<main>\n      " + main_html + "\n    </main>" + tail)
    print("built", slug)

def itemlist(name, desc, items, schema_type="Place"):
    return {"@context": "https://schema.org", "@type": "ItemList", "name": name,
            "description": desc,
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1,
                 "item": {"@type": schema_type, "name": n}} for i, n in enumerate(items)]}
