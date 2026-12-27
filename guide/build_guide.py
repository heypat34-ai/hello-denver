#!/usr/bin/env python3
"""Build guide/hello-denver-guide.pdf from verified Hello Denver guide content.
Content compiled Dec 26, 2026 from repo guides (food ratings checked Dec 25, 2026;
neighborhoods/things/directory Dec 26, 2026; oldest legends verified Dec 26, 2026).
Run: python3 guide/build_guide.py  (needs reportlab)
"""
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor, white
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                TableStyle, PageBreak, HRFlowable, KeepTogether)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT
import os

BRICK = HexColor('#a63d2a'); DEEP = HexColor('#8c3222'); SAND = HexColor('#f7ead6')
SKY = HexColor('#1d6fa5'); PINE = HexColor('#27594a'); SUN = HexColor('#e8871e')
INK = HexColor('#241a14'); MUTED = HexColor('#6b5d52')

OUT = os.path.join(os.path.dirname(__file__), 'hello-denver-guide.pdf')

def S(name, **kw):
    base = dict(fontName='Helvetica', textColor=INK, alignment=TA_LEFT, leading=15)
    base.update(kw); return ParagraphStyle(name, **base)

h1 = S('h1', fontName='Helvetica-Bold', fontSize=30, leading=32, textColor=BRICK)
h2 = S('h2', fontName='Helvetica-Bold', fontSize=19, leading=22, textColor=BRICK, spaceBefore=6, spaceAfter=4)
h3 = S('h3', fontName='Helvetica-Bold', fontSize=12.5, leading=15, textColor=PINE, spaceBefore=10, spaceAfter=2)
body = S('body', fontSize=10.5, leading=15, spaceAfter=6)
small = S('small', fontSize=8.5, leading=11.5, textColor=MUTED, spaceAfter=4)
card_t = S('ct', fontName='Helvetica-Bold', fontSize=11, leading=13)
card_a = S('ca', fontSize=8.5, leading=10.5, textColor=SKY)
card_n = S('cn', fontSize=9.5, leading=13)

def cards(items):
    rows = []
    for i, (name, addr, note) in enumerate(items, 1):
        rows.append([Paragraph(f'<font color="#e8871e"><b>{i}</b></font>', card_t),
                     Paragraph(f'{name}<br/><font color="#1d6fa5" size="8.5">{addr}</font><br/>{note}', card_n)])
    t = Table(rows, colWidths=[0.35*inch, 6.65*inch])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), white),
        ('BOX', (0,0), (-1,-1), 0.75, BRICK),
        ('INNERGRID', (0,0), (-1,-1), 0.4, HexColor('#e4d5bd')),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 6), ('BOTTOMPADDING', (0,0), (-1,-1), 6),
        ('LEFTPADDING', (0,0), (-1,-1), 8), ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ]))
    return t

def section(title, intro, items, source):
    return [Paragraph(title, h2), Paragraph(intro, body), cards(items),
            Spacer(1, 6), Paragraph(source, small)]

def footer(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(SAND); canvas.rect(0, 0, LETTER[0], LETTER[1], fill=1, stroke=0)
    canvas.setFillColor(MUTED); canvas.setFont('Helvetica', 8)
    canvas.drawString(0.75*inch, 0.5*inch, 'hello. denver  ·  hellodenver.co  ·  Hello Denver is part of Hello Directories.')
    canvas.drawRightString(LETTER[0]-0.75*inch, 0.5*inch, f'{doc.page}')
    canvas.restoreState()

story = []
# Cover
story += [Spacer(1, 1.2*inch),
          Paragraph('hello<font color="#e8871e">.</font> <font color="#1d6fa5">denver</font>', S('logo', fontName='Helvetica-Bold', fontSize=20)),
          Spacer(1, 0.25*inch),
          Paragraph('The Hello Denver<br/>Local Guide', h1),
          Spacer(1, 0.15*inch),
          Paragraph('Best restaurants, pizza, coffee, and breakfast. Neighborhoods worth knowing. '
                    'Things to do, restaurant legends older than most of the city, and who to call '
                    'when something at home breaks.', S('sub', fontSize=13, leading=18)),
          Spacer(1, 0.3*inch),
          Paragraph('Free guide · Compiled Dec 26, 2026 · hellodenver.co', card_a),
          Paragraph('Food rankings are review-count-weighted composites of Google, Yelp, and TripAdvisor '
                    'ratings checked Dec 25, 2026, Denver city-proper, one location per business. '
                    'Neighborhoods, things to do, and directory counts checked Dec 26, 2026. '
                    'Restaurant legends verified still open Dec 26, 2026. Prices, hours, and ratings '
                    'move, so check before you go. Full guides with scores and sources live at hellodenver.co/guides/.', small),
          PageBreak()]

story += section('Best restaurants in Denver',
    'Ten Denver restaurants ranked by the numbers, not by fame. The top is a close race: '
    '#1 Alma Fonda Fina (composite 4.780) leads #2 Temaki Den (4.753) by 0.027 of a point, so treat small gaps as ties.',
    [('Alma Fonda Fina', '2556 15th St · LoHi', 'Michelin-starred contemporary Mexican from chef Johnny Curiel. Composite 4.780.'),
     ('Temaki Den', '3350 Brighton Blvd Ste 100', 'Hand-roll sushi bar in the Source Market Hall, from the Sushi Den family. Composite 4.753.'),
     ('Wildflower', '3638 Navajo St · LoHi', 'Seasonal, plant-forward shared plates at Gravity Haus; Michelin-recommended. Composite 4.673.'),
     ('Beckon', '2843 Larimer St · RiNo', 'Michelin-starred tasting-menu restaurant. Composite 4.643.'),
     ('Tavernetta', '1889 16th St · Union Station', 'Regional Italian from Frasca Hospitality Group; Michelin Bib Gourmand. Composite 4.568.')],
    'Source: hellodenver.co/best-restaurants/, ratings checked Dec 25, 2026. Full Top 10 on the site.')
story += [PageBreak()]

story += section('Best pizza in Denver',
    'Nine pizzerias where pizza is the core business. The top is a photo finish between Blue Pan and Cart-Driver.',
    [('Blue Pan Pizza', '3509 E 12th Ave · Congress Park', 'Detroit-style, also NY and tavern styles. #1 by a whisker.'),
     ('Cart-Driver', '2500 Larimer St Ste 100 · RiNo', 'Wood-fired Neapolitan.'),
     ('Hops &amp; Pie', '3920 Tennyson St', 'NY and Detroit-style sourdough pies with a craft-beer bar.'),
     ('Joy Hill', '1229 S Broadway', 'Wood-fired, naturally leavened sourdough, neo-Neapolitan.'),
     ('Kaos Pizzeria', '1439 S Pearl St', 'Wood-fired, Naples artisan-style.')],
    'Source: hellodenver.co/best-pizza/, ratings checked Dec 25, 2026.')
story += [Spacer(1, 0.15*inch)]
story += section('Best coffee in Denver',
    'Roasters first. Denver takes coffee seriously, and most of the top of this list roasts its own.',
    [('Queen City Collective Coffee', '2962 Welton St · Five Points', 'Roastery and cafe, #1 on the composite.'),
     ('Kaladi Coffee Roasters', '1730 E Evans Ave', 'Independent Denver roaster and espresso bar near the University of Denver.'),
     ('Corvus Coffee Roasters', '1740 S Broadway', 'South Broadway roastery and cafe.'),
     ('Blue Sparrow Coffee', '3070 Blake St · RiNo', 'RiNo cafe from a local roaster.'),
     ('Huckleberry Roasters', '4301 Pecos St', 'Denver roaster and cafe in Sunnyside.')],
    'Source: hellodenver.co/best-coffee/, ratings checked Dec 25, 2026.')


story += section('Best breakfast in Denver',
    'Diners, morning plates, and weekend waits. Go early or expect a line at most of these.',
    [('Urban Egg', '6991 E Belleview Ave · DTC', 'Daytime breakfast and brunch, #1 on the composite.'),
     ("Lucile's Creole Cafe", '275 S Logan St', 'Creole breakfast: beignets, eggs Sardou and Pontchartrain.'),
     ('The Universal', '2911 W 38th Ave · Sunnyside', 'Known for cornbread rancheros and custard toast.'),
     ('Sassafras American Eatery', '3927 W 32nd Ave · Highlands', 'Southern-style brunch in a historic home.'),
     ('Denver Biscuit Company', '3237 E Colfax Ave', 'Mile-high biscuit sandwiches and biscuits and gravy.')],
    'Source: hellodenver.co/best-breakfast/, ratings checked Dec 25, 2026.')
story += [Spacer(1, 0.15*inch)]
story += section('Tacos, Mexican, and burgers',
    'The top pick from each of three more composite guides. Full Top 10s, and the honest fine print on each score, live on the site.',
    [('Adelitas Cocina y Cantina, best tacos #1', '1294 S Broadway', 'Michoacan cantina known for tacos and Taco Tuesday. Composite 4.592.'),
     ("Kiké's Red Tacos, best tacos #2", '1200 W 38th Ave', 'Birria and quesabirria specialist.'),
     ('Mezcaleria Alma, best Mexican #1', '2550 15th St · LoHi', 'Mexico City-inspired contemporary Mexican; Michelin-starred sibling of Alma Fonda Fina. Composite 4.881.'),
     ('Ni Tuyo, best Mexican #3', '730 S University Blvd', 'Near Wash Park, known for molcajetes and a deep mezcal and tequila list.'),
     ('Gaia Masala &amp; Burger, best burgers #1', '609 N Grant St · Capitol Hill', 'Indian-fusion tikka masala burgers. Honest note: its score covers the whole fusion menu, not burgers only. Composite 4.893.'),
     ('Atomic Cowboy, best burgers #2', '3237 E Colfax Ave', 'East Colfax bar housing Denver Biscuit Co. and Fat Sully\'s; smash burgers praised in reviews.')],
    'Sources: hellodenver.co/best-tacos/, /best-mexican-food/, /best-burgers/, ratings checked Dec 25, 2026.')
story += [Spacer(1, 0.15*inch)]
story += section('Neighborhoods worth knowing',
    'Ten neighborhoods, ten different lives. This is the short version; the full guide compares prices, character, and who each one suits.',
    [('Cherry Creek', 'Polished, walkable luxury', "Denver's upscale shopping-and-dining neighborhood southeast of downtown. Cherry Creek North is a 16-block open-air district."),
     ('Washington Park (Wash Park)', 'Classic park-side Denver', 'Historic bungalows, Denver Squares, and Tudors ringing Washington Park. Families and park-first buyers.'),
     ('Highlands / LoHi', 'Walkable dining, close to downtown', 'Victorians and bungalows mixed with newer builds northwest of downtown. Restaurants and walkability.'),
     ('RiNo (River North)', 'Art, food, nightlife', 'Former warehouse district along Larimer and Brighton: lofts, murals, breweries, restaurants.'),
     ('Capitol Hill', 'Urban living, lower entry price', 'Dense, historic, condo-heavy, near Cheesman Park and downtown. Walkability over space.'),
     ('Park Hill', 'Space, trees, history', 'Mature trees and larger lots near City Park, the Zoo, and the Museum of Nature &amp; Science.')],
    'Source: hellodenver.co/best-neighborhoods/, checked Dec 26, 2026. Unranked shortlist, medians labeled on the site.')


story += section('Things to do in Denver',
    'The staples, checked against organizer and venue pages. Reserve timed-entry spots in advance where noted.',
    [('Denver Art Museum', 'Golden Triangle', 'Open six days a week, closed Wednesdays. Visitors 18 and under free every day.'),
     ('Denver Museum of Nature &amp; Science', 'City Park · 2001 Colorado Blvd', 'Open daily 9 a.m. to 5 p.m., most Fridays until 9 p.m.'),
     ('Meow Wolf Denver, Convergence Station', '1338 1st St', 'Immersive art by 350+ artists across four floors, open 7 days a week.'),
     ('Denver Botanic Gardens, York Street', '1007 York St', 'Timed entry, reserve in advance. Adults $16.25 at last check.'),
     ('Molly Brown House Museum', '1340 Pennsylvania St · Capitol Hill', 'Victorian home built in 1889 telling Margaret "Molly" Brown\'s story.'),
     ('Downtown Aquarium Denver', '700 Water St', 'Exhibits daily, restaurant opens at 11 a.m.')],
    'Source: hellodenver.co/things-to-do-in-denver/, checked Dec 26, 2026. Hours and prices change; confirm before going.')
story += [Spacer(1, 0.15*inch)]
story += section('Restaurant legends, oldest first',
    'Denver-area spots with roots before 1975, verified still open Dec 26, 2026. Suburbs labeled honestly. '
    'The full guide lists 26 in chronological order.',
    [("My Brother's Bar, 1873", '2376 15th St · LoHi', "Denver's oldest continuously operating tavern, unmarked, classical music, current name since 1970."),
     ('Buckhorn Exchange, 1893', '1000 Osage St · Lincoln Park', 'Colorado Liquor License No. 1. Part steakhouse, part Old West museum.'),
     ("Sam's No. 3, 1927", '1500 Curtis St · Downtown', 'Retro diner, massive portions, Kickin\' Pork Green Chili.'),
     ("Bastien's, 1937 roots", '3503 E Colfax Ave', 'Family-run sugar steaks in a 1958 Googie-style building. Closed Mondays.'),
     ('Cherry Cricket, 1945', 'Cherry Creek', 'Customizable half-pound burgers and pork green chili in the middle of upscale Cherry Creek.'),
     ("Gaetano's, 1947", 'North Denver / Highlands', 'Red-sauce institution with mob-era lore and homemade pastas.'),
     ("Original Chubby's, 1967", 'West 38th Ave · Sunnyside', 'Smothered fries and Mexican hamburgers under cilantro-free green chili.'),
     ('Casa Bonita, 1974', 'Lakewood', 'Closed 2020, revived 2023. Reservations required.')],
    'Source: hellodenver.co/oldest-restaurants-in-denver/, verified Dec 26, 2026.')


story += [PageBreak(), Paragraph('Who to call', h2),
          Paragraph('The Hello Denver directory lists 42 top-rated home-service pros serving Denver across 14 categories, '
                    'picked from customer reviews. Compare ratings and services, then call or request help at '
                    'hellodenver.co/directory/. Listings are free for businesses while the directory builds; '
                    'featured spots, when they exist, are labeled.', body)]
cats = [('Plumbers', '4 pros'), ('Electricians', '4 pros'), ('HVAC', '4 pros'), ('Painters', '4 pros'),
        ('Landscapers', '4 pros'), ('Handyman', '3 pros'), ('Sewer &amp; drain', '3 pros'),
        ('Movers', '3 pros'), ('Cleanout &amp; hauling', '3 pros'), ('General contractors', '2 pros'),
        ('Appliance repair', '2 pros'), ('Pest control', '2 pros'), ('Senior move managers', '2 pros'),
        ('Estate sales', '2 pros')]
rows = []
for i in range(0, len(cats), 2):
    pair = cats[i:i+2]
    rows.append([Paragraph(f'<b>{n}</b><br/><font color="#6b5d52">{c}</font>', card_n) for n, c in pair])
t = Table(rows, colWidths=[3.5*inch, 3.5*inch])
t.setStyle(TableStyle([('BOX', (0,0), (-1,-1), 0.75, BRICK),
                       ('INNERGRID', (0,0), (-1,-1), 0.4, HexColor('#e4d5bd')),
                       ('BACKGROUND', (0,0), (-1,-1), white),
                       ('TOPPADDING', (0,0), (-1,-1), 7), ('BOTTOMPADDING', (0,0), (-1,-1), 7),
                       ('LEFTPADDING', (0,0), (-1,-1), 9)]))
story += [t, Spacer(1, 8),
          Paragraph('Counts checked Dec 26, 2026. Do your own due diligence before hiring; the directory says how each pro was checked.', small),
          Spacer(1, 0.2*inch),
          Paragraph('One email a month', h2),
          Paragraph('That is the deal: this guide, plus one free email a month with Denver events, new spots, '
                    'best-of lists, and directory updates. No daily newsletter, no spam, unsubscribe anytime. '
                    'You are on the list because you signed up at hellodenver.co/join/.', body),
          Paragraph('Run a Denver business? The free AI Snapshot shows whether ChatGPT and Google AI name your '
                    'business when residents ask who to call, and who they name instead: hellodenver.co/ai-snapshot/.', body),
          Spacer(1, 0.15*inch),
          HRFlowable(width='100%', color=BRICK, thickness=1.2),
          Paragraph('Hello Denver is part of Hello Directories. Guide compiled Dec 26, 2026 from hellodenver.co guides; '
                    'ratings checked Dec 25, 2026, other details Dec 26, 2026. Found something closed or changed? '
                    'Email hello@hellodenver.co and we will fix it.', small)]

doc = SimpleDocTemplate(OUT, pagesize=LETTER, leftMargin=0.75*inch, rightMargin=0.75*inch,
                        topMargin=0.7*inch, bottomMargin=0.75*inch,
                        title='The Hello Denver Local Guide', author='Hello Denver')
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print('built', OUT)
