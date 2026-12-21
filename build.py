#!/usr/bin/env python3
"""Static site generator for Trinity Rent A Car. Run: python3 build.py
Bump VERSION on every release: it cache-busts the CSS, JS and logo links on all pages."""
import datetime
from urllib.parse import quote

VERSION = "1.3.0"
WA_NUM = "917045949883"          # WhatsApp number, country code first, digits only
PHONE_DISPLAY = "+91 70459 49883"
EMAILS = [
    ("Bookings", "bookings@trinityrac.com"),
    ("Sales", "sales@trinityrac.com"),
    ("Accounts", "accounts@trinityrac.com"),
    ("Complaints", "complaints@trinityrac.com"),
    ("Nelson", "nelson@trinityrac.com"),
]
PHONE2 = "022-31413830"
ADDRESS = "B-301, X-32, Mahavir Darshan Co-op. Hsg. Ltd, Shanti Park, Near Gokul Village, Mira Road (East), Thane District, Pin 401107, Maharashtra, India"
TAG = "We make Indian car rentals affordable, reliable and easy to book."
YEAR = datetime.date.today().year
V = f"?v={VERSION}"
EMAIL_LI = "".join(f'<li><a href="mailto:{e}">{e}</a></li>' for _, e in EMAILS)
EMAIL_LINKS = "<br>".join(f'{l}: <a href="mailto:{e}">{e}</a>' for l, e in EMAILS)

# ---------- icons (stroke icons; WhatsApp is the official brand glyph) ----------
ICONS = {
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "down": '<path d="m6 9 6 6 6-6"/>',
 "menu": '<path d="M4 6h16M4 12h16M4 18h16"/>',
 "close": '<path d="M6 6l12 12M18 6 6 18"/>',
 "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
 "pin": '<path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
 "car": '<path d="M5 17H3v-5l2-5h14l2 5v5h-2M3 12h18M9 17h6"/><circle cx="7" cy="17" r="2"/><circle cx="17" cy="17" r="2"/>',
 "calendar": '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18M8 15h.01M12 15h.01M16 15h.01"/>',
 "headset": '<path d="M3 14v-2a9 9 0 0 1 18 0v2M3 14h3v5H4a1 1 0 0 1-1-1zM21 14h-3v5h2a1 1 0 0 0 1-1zM18 19v1a2 2 0 0 1-2 2h-3"/>',
 "plane": '<path d="M17.8 19.2 16 11l3.5-3.5C21 6 21.5 4 21 3c-1-.5-3 0-4.5 1.5L13 8 4.8 6.2c-.5-.1-.9.1-1.1.5l-.3.5c-.2.5-.1 1 .3 1.3L9 12l-2 3H4l-1 1 3 2 2 3 1-1v-3l3-2 3.5 5.3c.3.4.8.5 1.3.3l.5-.2c.4-.3.6-.7.5-1.2z"/>',
 "briefcase": '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>',
 "bus": '<rect x="4" y="3" width="16" height="14" rx="2"/><path d="M4 11h16M8 21v-4M16 21v-4M8 14h.01M16 14h.01"/>',
 "sign": '<path d="M12 3v18M5 5h12l2 2.5-2 2.5H5zM19 14H7l-2 2.5L7 19h12z"/>',
 "users": '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM23 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/>',
 "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
 "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 "star": '<path d="m12 2 3.1 6.3 6.9 1-5 4.9 1.2 6.8-6.2-3.3-6.2 3.3L7 14.2 2 9.3l6.9-1z"/>',
 "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
 "check": '<path d="M20 6 9 17l-5-5"/>',
 "route": '<circle cx="6" cy="19" r="3"/><circle cx="18" cy="5" r="3"/><path d="M9 19h8.5a3.5 3.5 0 0 0 0-7h-11a3.5 3.5 0 0 1 0-7H15"/>',
 "card": '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20M6 15h4"/>',
 "globe": '<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 0 1 0 20M12 2a15 15 0 0 0 0 20"/>',
 "bag": '<rect x="5" y="8" width="14" height="13" rx="2"/><path d="M9 8V5a3 3 0 0 1 6 0v3"/>',
 "wa": '<path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.3-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/>',
}
SPRITE = '<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">' + "".join(
    f'<symbol id="i-{k}" viewBox="0 0 24 24">{v}</symbol>' for k, v in ICONS.items()) + "</svg>"

def ic(name, cls=""):
    c = "i i-wa" if name == "wa" else "i"
    c += f" i-{name}" if name == "arrow" else ""
    return f'<svg class="{c} {cls}".strip() aria-hidden="true" focusable="false"><use href="#i-{name}"/></svg>'.replace('".strip()', '"')

def wa(msg=""):
    return f"https://wa.me/{WA_NUM}?text={quote(msg)}"

# ---------- data (content from the company profile deck) ----------
FLEET = [
 dict(slug="mid-segment", name="Mid Segment", desc="Ideal for daily travel & city rides.", models="Maruti Dzire, Toyota Etios"),
 dict(slug="premium", name="Premium", desc="Comfort and style for business travel.", models="Toyota Corolla, Toyota Camry"),
 dict(slug="luxury", name="Luxury", desc="Premium travel with best-in-class comfort.", models="Mercedes E &amp; S Class, BMW, Audi"),
 dict(slug="muv", name="MUV", desc="Spacious and versatile for group travel.", models="Kia Carnival"),
 dict(slug="suv", name="SUV", desc="Comfortable and capable for city and outstation travel. 4-wheel drives available.", models="Ertiga, Invicto Hybrid, Toyota Rumion, Toyota Crysta, Toyota Hycross"),
 dict(slug="coach", name="Coaches", desc="Group travel for tours, conferences and delegations.", models="Luxury coaches, subject to availability"),
]
SERVICES = [
 ("airport", "plane", "Airport Transfers", "Reliable pick-ups and drops by uniformed, professionally trained chauffeurs.",
  ["Strict guidelines to report for duty on time", "Chauffeurs equipped with mobiles", "Fluent English-speaking chauffeurs on request"]),
 ("local", "pin", "Local Trips", "Chauffeur-driven cars for city travel, meetings and everyday business needs.",
  ["Mid Segment to Luxury cars", "Chauffeurs conversant with prominent destinations", "A pricing philosophy of no surprises or hidden costs"]),
 ("outstation", "route", "Outstation Trips", "Comfortable chauffeur-driven travel between cities.",
  ["Well-maintained vehicles for a safe, comfortable ride", "Chauffeurs trained and familiar with prominent destinations", "4-wheel drives available in the SUV range"]),
 ("meetings", "calendar", "Meeting Itinerary Assistance", "Ground transport arranged around your meeting schedule.",
  ["Cars planned to match your itinerary", "24-hour online service, 365 days a year", "No charges for amendments"]),
 ("business", "briefcase", "Business Travel", "Corporate tariffs designed for a long-lasting relationship.",
  ["Reasonable, transparent pricing", "Prestige cars with uniformed chauffeurs", "Air tickets and hotels through Sapphire Travel Solution LLP"]),
 ("rentals", "car", "Car Rentals", "Chauffeur-driven rentals across Mid Segment, Premium, Luxury and MUV, SUV categories.",
  ["A fleet of over 50 cars", "Cars on rental in Asia and Europe, subject to availability", "Best negotiated, competitive rental rates"]),
 ("coach", "bus", "Luxury Coach Tours", "Coaches for groups, tours and delegations.",
  ["Coaches included in our fleet", "Uniformed, professionally trained chauffeurs", "Special coordination for large requirements"]),
 ("tours", "sign", "Domestic & Inbound Tours", "Ground transport for visitors and teams travelling across India.",
  ["Chauffeurs conversant with prominent destinations", "English-speaking chauffeurs on request", "One-stop shop for cars, flights and hotels"]),
 ("events", "users", "Conferences & Event Management", "Special coordination and systems for conferences and delegations.",
  ["Fleet planning for large requirements", "Instantaneous booking", "Friendly, professional customer service staff"]),
]
GROUP_SPLIT = 4  # first 4 = "Our Services", the rest = "Our Activities"
CITIES = ["Mumbai", "Delhi", "Pune", "Kolkata", "Chennai", "Bangalore", "Hyderabad", "Ahmedabad", "Goa", "Kochi"]
TIER2 = ["Noida", "Raipur", "Indore", "Bhubaneswar", "Nagpur", "Nasik", "Kolhapur", "Aurangabad", "Surat", "Bharuch", "Baroda", "Rajkot", "Jamnagar", "Lucknow", "Varanasi", "Patna", "Guwahati", "Shimla", "Ratnagiri", "Mangalore", "Vizag", "Belgaum", "Madurai", "Pondicherry", "Rajahmundry", "Hubli", "Trivandrum", "Tirupati", "Calicut", "Coimbatore", "Jabalpur", "Dharwad", "Ranchi", "Udaipur", "Jaipur", "Jammu"]
CITY_DETAILS = {
    "Mumbai": ("Bandra Kurla Complex (BKC)", 35469883),
    "Delhi": ("Aerocity &amp; Gurugram business district", 37308276),
    "Pune": ("Hinjawadi &amp; Kharadi business districts", 1034989),
    "Kolkata": ("Salt Lake Sector V", 36289307),
    "Chennai": ("Old Mahabalipuram Road (OMR)", 12903051),
    "Bangalore": ("Outer Ring Road &amp; Whitefield", 36397550),
    "Hyderabad": ("HITEC City &amp; Gachibowli", 36926207),
    "Ahmedabad": ("SG Highway business district", 17391304),
    "Goa": ("Panaji commercial district", 31542728),
    "Kochi": ("Kakkanad &amp; Infopark corridor", 33217250),
}
# Cities with our own photos; the rest use the Pexels stock photo in CITY_DETAILS.
CITY_PHOTOS = {c: f"assets/img/cities/{c.lower()}.jpg" for c in ["Mumbai", "Pune", "Kolkata", "Chennai"]}
NAV = [("index.html", "Home"), ("about.html", "About Us"), ("fleet.html", "Our Fleet"), ("services.html", "Services"),
       ("presence.html", "Our Presence"), ("contact.html", "Contact")]

PHOTO_IDS = {
    "mid segment car": 164634,
    "premium car": 5800943,
    "luxury car": 3024008,
    "muv car": 3024008,
    "suv car": 3024008,
    "coaches car": 26919330,
    "airport transfers": 26919330,
    "local trips": 164634,
    "outstation trips": 5800943,
    "meeting itinerary assistance": 3856436,
    "business travel": 4001508,
    "car rentals": 164634,
    "luxury coach tours": 15433376,
    "domestic & inbound tours": 12823666,
    "conferences & event management": 3856436,
}
def photo_url(alt):
    key = alt.lower().replace(" placeholder", "").strip()
    photo_id = PHOTO_IDS.get(key)
    if not photo_id:
        return "assets/img/placeholder.svg"
    return f"https://images.pexels.com/photos/{photo_id}/pexels-photo-{photo_id}.jpeg?auto=compress&cs=tinysrgb&w=1600"

def img(alt, w=800, h=500, eager=False):
    ld = "" if eager else ' loading="lazy"'
    src = photo_url(alt)
    alt_text = alt.replace(" placeholder", "") + (" (illustrative stock photo)" if src.startswith("https://") else "")
    return f'<img src="{src}" alt="{alt_text}" width="{w}" height="{h}"{ld} decoding="async">'

def city_opts():
    return '<option value="">Pickup City</option>' + "".join(f'<option>{c}</option>' for c in CITIES + TIER2) + "<option>Other city</option>"

def svc_opts():
    return '<option value="">Service Type</option>' + "".join(f"<option>{s[2].replace(' &', ' and')}</option>" for s in SERVICES)

def amp(t):
    return t.replace(" & ", " &amp; ")

# ---------- shared chrome ----------
def header(active):
    items = []
    for href, label in NAV:
        on = ' class="on"' if href == active else ""
        if label == "Services":
            dd = "".join(f'<a href="services.html#{s[0]}">{ic(s[1])}{amp(s[2])}</a>' for s in SERVICES)
            items.append(f'<li><button class="dd-btn{" on" if active == href else ""}" aria-expanded="false" aria-haspopup="true">Services {ic("down")}</button><div class="dd">{dd}</div></li>')
        else:
            items.append(f'<li><a href="{href}"{on}{" aria-current=page" if href == active else ""}>{label}</a></li>')
    return f'''<header class="hdr"><div class="wrap hdr-in">
<a class="logo" href="index.html" aria-label="Trinity Rent A Car, home"><img src="assets/img/logo.svg{V}" alt="Trinity Rent A Car" width="154" height="52"></a>
<ul class="nav" id="nav">{"".join(items)}</ul>
<div class="hdr-cta"><a class="hdr-phone" href="tel:+{WA_NUM}">{ic("phone")}{PHONE_DISPLAY}</a><a class="btn btn-sm" href="contact.html">Get a Quote</a></div>
<button class="burger" aria-label="Open menu" aria-expanded="false" aria-controls="nav">{ic("menu","m")}{ic("close","x")}</button>
</div></header>'''

def footer():
    q = "".join(f'<li><a href="{h}">{l}</a></li>' for h, l in NAV)
    s = "".join(f'<li><a href="services.html#{x[0]}">{amp(x[2])}</a></li>' for x in SERVICES[4:9])
    return f'''<footer class="ftr"><div class="wrap">
<div class="ftr-g">
<div><img class="fl" src="assets/img/logo.svg{V}" alt="Trinity Rent A Car" width="176" height="60" loading="lazy"><p>{TAG}</p>
<a class="btn btn-wa btn-sm" href="{wa("Hello Trinity Rent A Car, I would like to know more.")}" target="_blank" rel="noopener">{ic("wa")}Chat on WhatsApp</a></div>
<div><h4>Company</h4><ul>{q}</ul></div>
<div><h4>Services</h4><ul>{s}</ul></div>
<div><h4>Contact</h4><ul><li><a href="tel:+{WA_NUM}">{PHONE_DISPLAY}</a></li><li><a href="tel:+912231413830">{PHONE2}</a></li>{EMAIL_LI}<li>{ADDRESS}</li></ul></div>
</div>
<div class="ftr-b"><span>© {YEAR} Trinity Rent A Car. All rights reserved.</span><span>Version {VERSION}</span></div>
</div></footer>
<a class="wa-fab" href="{wa("Hello Trinity Rent A Car, I would like a quote.")}" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp">{ic("wa")}<span>Chat with us</span></a>'''

def page(fname, title, desc, hero, main):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0c1a30">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website">
<link rel="icon" href="assets/img/favicon.svg{V}" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Playfair+Display:wght@600;700&display=swap">
<link rel="stylesheet" href="assets/css/style.css{V}">
<script>document.documentElement.classList.add("js")</script>
</head>
<body data-wa="{WA_NUM}">
{SPRITE}
<a class="skip" href="#main">Skip to content</a>
<div class="progress" aria-hidden="true"></div>
{header(fname)}
<main id="main">
{hero}
{main}
</main>
{footer()}
<script src="assets/js/main.js{V}" defer></script>
</body>
</html>
'''

# ---------- reusable blocks ----------
def hero_small(h1, lead, crumb):
    return f'''<section class="hero hero-sm"><div class="hero-bg" aria-hidden="true"></div><div class="wrap hero-in">
<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a>{ic("arrow","")}<span>{crumb}</span></nav>
<h1>{h1}</h1><p class="lead">{lead}</p></div></section>'''

def cta(title="Plan your next journey with us", text="Tell us where and when. We reply with a clear quote."):
    return f'''<section class="sec" style="padding-top:0"><div class="wrap"><div class="cta rv"><div><h2>{title}</h2><p>{text}</p></div>
<div class="cta-b"><a class="btn" href="contact.html">Request a Quote {ic("arrow")}</a><a class="btn btn-wa" href="{wa("Hello Trinity Rent A Car, I would like a quote.")}" target="_blank" rel="noopener">{ic("wa")}WhatsApp us</a></div></div></div></section>'''

def sh(h2, p, left=False):
    return f'<div class="sh{" left" if left else ""} rv"><h2>{h2}</h2><p>{p}</p></div>'

def faq(items):
    return '<div class="faq" data-stagger>' + "".join(
        f'<details class="rv"><summary>{q}{ic("down")}</summary><div>{a}</div></details>' for q, a in items) + "</div>"

def feats(items, cls="grid3"):
    return f'<div class="{cls}" data-stagger>' + "".join(f'<div class="feat rv"><div class="svc-ico">{ic(i)}</div><h3>{t}</h3><p>{p}</p></div>' for i, t, p in items) + "</div>"

FAQS = [
 ("How do I get a quote?", "Use the quick enquiry form, the contact page, call us or message us on WhatsApp. Share your pickup city, service type and dates and we will reply with a quote."),
 ("What if I need to cancel?", "Full advance refundable in case of a day prior cancellation. There are no charges for amendments."),
 ("Is service available at any time?", "Yes. A 24-hour online service is maintained 365 days a year, with 24/7 access counters and instantaneous booking."),
 ("Do your chauffeurs speak English?", "All chauffeurs are uniformed and well versed in English. Fluent English-speaking chauffeurs are also provided on request."),
 ("Which cities do you cover?", "Our registered and corporate offices are in Mumbai and Delhi, with branches in Pune, Bangalore, Hyderabad, Chennai, Ahmedabad, Kolkata and Goa, and a network across Tier II and III cities."),
 ("Can you book flights and hotels?", "Yes. Sapphire Travel Solution LLP, in joint venture with Trinity Rent A Car, offers air ticketing and hotel reservations across India and globally."),
]

def fleet_home_card(f):
    return f'''<a class="fcard rv" href="fleet.html#{f["slug"]}"><div class="ph">{img(f["name"] + " car placeholder", 600, 375)}</div>
<div class="fbody"><div class="fhead"><h3>{f["name"]}</h3>{ic("arrow")}</div><p class="d">{f["desc"]}</p><p class="models">{f["models"]}</p></div></a>'''

def fleet_full_card(f):
    msg = f"Hello Trinity Rent A Car, I would like a quote for the {f['name']} category ({f['models']})."
    return f'''<article class="fcard rv" id="{f["slug"]}" data-cat="{f["slug"]}"><div class="ph">{img(f["name"] + " car placeholder", 600, 375)}</div>
<div class="fbody"><h3>{f["name"]}</h3><p>{f["desc"]}</p>
<div class="chips"><span class="chip">{ic("check")}Chauffeur-driven</span><span class="chip">{ic("check")}Well maintained</span></div>
<p class="models">{f["models"]}</p>
<a class="btn btn-sm btn-line" href="{wa(msg.replace("&amp;", "&"))}" target="_blank" rel="noopener">{ic("wa")}Get a quote</a></div></article>'''

def city_cards(cities):
    cards = []
    for c in cities:
        hub, photo_id = CITY_DETAILS[c]
        src = f"https://images.pexels.com/photos/{photo_id}/pexels-photo-{photo_id}.jpeg?auto=compress&cs=tinysrgb&w=1000"
        alt = f"{c} business district (illustrative stock photo)"
        if c in CITY_PHOTOS:
            src, alt = CITY_PHOTOS[c], f"{c} business district"
        cards.append(f'''<a class="city-card" href="{wa(f"Hello Trinity Rent A Car, I need a car in {c}.")}" target="_blank" rel="noopener">
<div class="city-card-photo"><img src="{src}" alt="{alt}" loading="lazy" decoding="async"></div>
<div class="city-card-copy"><strong>{c}</strong><span>{hub}</span><em>Enquire for this city {ic("arrow")}</em></div></a>''')
    return '<div class="city-cards">' + "".join(cards) + '</div>'

def city_names(cities):
    return '<ul class="city-name-list">' + "".join(f'<li>{c}</li>' for c in cities) + '</ul>'

# ---------- pages ----------
def home():
    hero = f'''<section class="hero"><div class="hero-bg" aria-hidden="true"></div><div class="wrap hero-in">
<h1>Reliable journeys. Thoughtfully managed.</h1>
<p class="lead">{TAG}</p>
<div class="hero-btns"><a class="btn" href="contact.html">Request a Quote {ic("arrow")}</a><a class="btn btn-ghost" href="fleet.html">Explore Our Fleet</a></div></div></section>'''
    enq = f'''<section class="enq"><div class="wrap"><div class="enq-card rv"><div><h2>Quick Enquiry</h2><p>Get a customised quote for your travel.</p></div>
<form class="enq-form" data-wa="Hello Trinity Rent A Car, I would like a quote." novalidate>
<div class="field">{ic("pin")}<select name="city" data-label="Pickup city" aria-label="Pickup city" required>{city_opts()}</select></div>
<div class="field">{ic("car")}<select name="service" data-label="Service" aria-label="Service type" required>{svc_opts()}</select></div>
<div class="field">{ic("phone")}<input type="tel" name="phone" data-label="Phone" placeholder="Your Phone Number" aria-label="Your phone number" inputmode="tel" autocomplete="tel" pattern="[0-9+\\-\\s]{{8,16}}" required></div>
<button class="btn" type="submit">Get Quote</button><p class="form-msg" role="status" style="grid-column:1/-1;margin:0"></p></form></div></div></section>
<section class="strip"><div class="wrap strip-g" data-stagger>
<div class="strip-i rv">{ic("car")}<div><b>50+ Vehicles</b><span>A diverse and well-maintained fleet</span></div></div>
<div class="strip-i rv">{ic("calendar")}<div><b>Established 2019</b><span>Trusted travel partner for corporates</span></div></div>
<div class="strip-i rv">{ic("headset")}<div><b>24/7 Assistance</b><span>Online service 365 days a year</span></div></div></div></section>'''
    welcome = f'''<section class="sec"><div class="wrap split"><div class="rv rv-l"><h2>Welcome to Trinity Rent A Car</h2>
<p>We are a leading car rental and corporate travel consultancy with our registered office in Mumbai, and presence across other metro cities and Tier II &amp; III cities. We are committed to service quality and aim to offer outstanding value for money.</p>
<p>To us, value for money means a reliable service at a low price. Well-maintained vehicles, the warmth of personalised attention and consistency of service will keep you coming back to us.</p>
<a class="btn btn-line btn-sm" href="about.html">About Us {ic("arrow")}</a></div>
<div class="rounded rv rv-r zoom"><div class="ph">{img("Trinity chauffeur and car placeholder", 800, 500)}</div></div></div></section>'''
    fleet = f'''<section class="sec sec-w"><div class="wrap">{sh("Our Fleet", "A carefully chosen fleet for every travel need, from business travel to executive movement.")}
<div class="fleet-grid compact" data-stagger>{"".join(fleet_home_card(f) for f in FLEET[:5])}</div>
<p style="text-align:center;margin:32px 0 0" class="rv"><a class="btn btn-line" href="fleet.html">See the full fleet {ic("arrow")}</a></p></div></section>'''
    tiles = "".join(f'<a class="svc rv" href="services.html#{s[0]}">{ic(s[1])}{amp(s[2])}</a>' for s in SERVICES)
    services = f'''<section class="sec"><div class="wrap svc-split"><div class="rv rv-l"><h2>Our Services &amp; Activities</h2><p>End-to-end travel solutions for corporates, events and leisure, across India and select international locations.</p>
<a class="btn btn-line btn-sm" href="services.html">View All Services {ic("arrow")}</a></div><div class="svc-grid" data-stagger>{tiles}</div></div></section>'''
    why = f'''<section class="sec sec-w"><div class="wrap">{sh("We are committed to you", "Customer satisfaction, services and competitive rates, in writing.")}
{feats([("shield", "Advance refund", "Full advance refundable in case of a day prior cancellation."), ("check", "No charges for amendments", "Change your plans without extra cost."),
        ("users", "Trained, uniformed chauffeurs", "Well versed in English, equipped with mobiles and given academic training."), ("card", "No surprises or hidden costs", "Best negotiated, guaranteed low car rental rates."),
        ("headset", "24/7 access, instant booking", "Access counters and friendly, professional staff at any hour."), ("clock", "On-time duty reporting", "Strict guidelines so your chauffeur arrives when expected.")])}</div></section>'''
    steps = [("Share your plan", "Send pickup city, service type and dates by form, call or WhatsApp."), ("Get your quote", "We reply with the right vehicle and a clear price."),
             ("Confirm the booking", "Approve the quote and receive chauffeur and vehicle details."), ("Travel with confidence", "Your chauffeur arrives on time, and our team stays on call.")]
    how = f'''<section class="sec sec-d"><div class="wrap">{sh("How it works", "Four steps from enquiry to journey.")}
<div class="steps" data-stagger>{"".join(f'<div class="step rv"><h3>{t}</h3><p>{p}</p></div>' for t, p in steps)}</div></div></section>'''
    stats = '''<section class="sec sec-w"><div class="wrap stats" data-stagger>
<div class="stat rv"><b data-count="50" data-suffix="+">0</b><span>Cars in our fleet</span></div>
<div class="stat rv"><b data-count="2019">0</b><span>Year established</span></div>
<div class="stat rv"><b data-count="365">0</b><span>Days of online service a year</span></div>
<div class="stat rv"><b data-count="24" data-suffix="/7">0</b><span>Access counters</span></div></div></section>'''
    pres = f'''<section class="sec pres"><div class="wrap pres-g"><div class="pres-img rv rv-l zoom"><div class="ph">{img("Mumbai skyline placeholder", 800, 500)}</div></div>
<div class="rv rv-r"><h2>Our Presence</h2><p>Registered and corporate offices in Mumbai and Delhi, branches across metro cities, and a network covering Tier II &amp; III cities.</p>
{city_cards(CITIES[:6])}
<a class="btn btn-ghost" href="presence.html">View Our Coverage {ic("arrow")}</a></div></div></section>'''
    mv = f'''<section class="sec"><div class="wrap">{sh("Vision &amp; Mission", "What we work towards, every day.")}
<div class="grid3" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr))" data-stagger>
<div class="feat rv"><div class="svc-ico">{ic("star")}</div><h3>Our Vision</h3><p>To enhance our leadership stature, differentiate us from our competitors and bolster the cause of keeping the passenger vehicle economically viable and socially acceptable.</p></div>
<div class="feat rv"><div class="svc-ico">{ic("shield")}</div><h3>Our Mission</h3><p>We believe it's our responsibility to live what we promote, to work for positive change and to keep the greater good at the forefront of our practices, from the rental desk to corporate leadership.</p></div></div></div></section>'''
    f = f'<section class="sec sec-w"><div class="wrap">{sh("Questions, answered", "Quick answers to what corporate travellers ask most.")}{faq(FAQS)}</div></section>'
    return page("index.html", "Trinity Rent A Car | Corporate Car Rentals & Chauffeur-Driven Travel in India",
                "Affordable, reliable and easy-to-book car rentals and corporate travel across India. 50+ cars, 24/7 service, offices in Mumbai and Delhi.",
                hero, enq + welcome + fleet + services + why + how + stats + pres + mv + f + cta())

def about():
    hero = hero_small("Corporate profile", TAG, "About Us")
    story = f'''<section class="sec"><div class="wrap split"><div class="rv rv-l"><h2>Our company</h2>
<p>Established in 2019, we operate a fleet of over 50 cars. All our chauffeurs are in uniform and professionally trained to provide the highest standards of service in the industry. Fluent English-speaking chauffeurs are also provided on request.</p>
<p>Our fleet includes BMW, Audi, Mercedes, Toyota Camry, Toyota Corolla, Toyota Crysta, Dzire, Etios and coaches. Our clients include large and discerning corporate bodies, and we have integrated each element of travel under a one-stop-shop concept.</p>
<ul class="ticks"><li>{ic("check")}Corporate tariffs designed for a long-lasting relationship</li><li>{ic("check")}24-hour online service, 365 days a year</li><li>{ic("check")}Special coordination for conferences and delegations</li></ul></div>
<div class="rounded rv rv-r zoom"><div class="ph">{img("Trinity team placeholder", 800, 500)}</div></div></div></section>'''
    v = f'''<section class="sec sec-w"><div class="wrap">{sh("Value for money, done properly", "How we keep car rentals affordable, reliable and easy to book.")}
{feats([("card", "Affordable", "We simplify the product, use our purchasing power and pass the benefits on to corporates as lower prices."), ("shield", "Reliable", "Well-maintained vehicles and consistency of service that keep you coming back."),
        ("clock", "Easy to book", "24-hour online service, 365 days a year, with instantaneous booking."), ("users", "Personal", "The warmth of personalised attention, from friendly and professional staff.")], "grid4")}</div></section>'''
    mv = f'''<section class="sec"><div class="wrap">{sh("Vision &amp; Mission", "Our guiding principles.")}
<div class="grid3" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr))" data-stagger>
<div class="feat rv"><div class="svc-ico">{ic("star")}</div><h3>Vision</h3><p>To enhance our leadership stature, differentiate us from our competitors and bolster the cause of keeping the passenger vehicle economically viable and socially acceptable.</p></div>
<div class="feat rv"><div class="svc-ico">{ic("shield")}</div><h3>Mission</h3><p>We believe it's our responsibility to live what we promote, to work for positive change and to keep the greater good in the very forefront of our practices. You'll see it at every level, from the rental desk to corporate leadership. With an internal Cultural Compass to guide us, encouraging and implementing new ideas is part of our philosophy and our culture.</p></div></div></div></section>'''
    sap = f'''<section class="sec sec-d"><div class="wrap split"><div class="rv rv-l"><h2>In partnership with Sapphire Travel Solution LLP</h2>
<p style="color:#c3cfe2">Sapphire Travel Solution LLP is in joint venture with Trinity Rent A Car, offering air ticketing and hotel reservations across India and globally.</p>
<p style="color:#c3cfe2">Cars are also available on rental in the Asian and European continents, subject to availability.</p></div>
<div class="rv rv-r">{feats([("plane", "Air ticketing", "Pan-India and global."), ("globe", "Hotel reservations", "Pan-India and global.")], "grid3")}</div></div></section>'''
    return page("about.html", "About Us | Trinity Rent A Car", "Established in 2019, Trinity Rent A Car runs a fleet of 50+ cars with uniformed, trained chauffeurs, with offices in Mumbai and Delhi.",
                hero, story + v + mv + sap + cta())

def fleet():
    hero = hero_small("Carefully chosen fleet", "Fleet available across different categories.", "Our Fleet")
    tabs = '<div class="tabs rv" role="group" aria-label="Filter vehicles"><button class="tab" data-filter="all" aria-pressed="true">All</button>' + "".join(
        f'<button class="tab" data-filter="{f["slug"]}" aria-pressed="false">{f["name"]}</button>' for f in FLEET) + "</div>"
    grid = f'''<section class="sec"><div class="wrap">{tabs}<div class="fleet-grid" data-stagger style="grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr))">{"".join(fleet_full_card(f) for f in FLEET)}</div>
<p class="form-note" style="text-align:center;margin-top:24px">Availability varies by city. 4-wheel drives available in the SUV range.</p></div></section>'''
    inc = [("users", "Uniformed chauffeurs", "Professionally trained and well versed in English."), ("car", "Well-maintained vehicles", "Everything you need for a comfortable and safe ride."),
           ("phone", "Chauffeurs with mobiles", "Easy to reach, on time at pickup."), ("headset", "24/7 support", "Online service 365 days a year.")]
    f = f'<section class="sec sec-w"><div class="wrap">{sh("With every vehicle", "The standards behind every trip.")}{feats(inc, "grid4")}</div></section>'
    return page("fleet.html", "Our Fleet | Trinity Rent A Car", "Mid Segment, Premium, Luxury, MUV, SUV and coach options for corporate and event travel across India.",
                hero, grid + f + cta("Not sure which vehicle fits?", "Tell us your group size and route and we will suggest the right one."))

def services():
    hero = hero_small("Services &amp; activities", TAG, "Services")
    rows = ""
    for n, (sid, icon, title, desc, ticks) in enumerate(SERVICES):
        if n in (0, GROUP_SPLIT):
            rows += f'<div class="sh left rv" style="margin:{"0" if n == 0 else "56px"} 0 0"><h2>{"Our Services" if n == 0 else "Our Activities"}</h2></div>'
        t = "".join(f"<li>{ic('check')}{x}</li>" for x in ticks)
        rows += f'''<div class="svc-row" id="{sid}"><div class="svc-media rv zoom"><div class="ph">{img(title + " placeholder", 800, 500)}</div></div>
<div class="rv"><div class="svc-ico">{ic(icon)}</div><h2>{amp(title)}</h2><p>{desc}</p><ul class="ticks">{t}</ul>
<a class="btn btn-line btn-sm" href="{wa(f"Hello Trinity Rent A Car, I would like a quote for {title}.")}" target="_blank" rel="noopener">{ic("wa")}Enquire on WhatsApp</a></div></div>'''
    main = f'<section class="sec"><div class="wrap">{rows}</div></section>'
    sap = f'''<section class="sec sec-d"><div class="wrap"><div class="sh rv"><h2>Flights and hotels, handled</h2><p>Sapphire Travel Solution LLP, in joint venture with Trinity Rent A Car, offers air ticketing and hotel reservations across India and globally.</p></div></div></section>'''
    return page("services.html", "Services | Trinity Rent A Car", "Airport transfers, local and outstation trips, meeting itinerary assistance, business travel, car rentals, coach tours, inbound and domestic tours, conferences and events.",
                hero, main + sap + cta())

def presence():
    hero = hero_small("Present where you travel", "Registered and corporate offices in Mumbai and Delhi, with a network across India.", "Our Presence")
    main = f'''<section class="sec light"><div class="wrap">{sh("Major city coverage", "Choose a city to enquire about chauffeur-driven travel and corporate transport.")}{city_cards(CITIES)}</div></section>
<section class="sec sec-w light"><div class="wrap">{sh("Tier II &amp; III network", "Our wider network extends to these cities and more.")}{city_names(TIER2)}<p class="form-note" style="text-align:center;margin-top:18px">Availability is confirmed for each route when you enquire.</p></div></section>'''
    cov = [("briefcase", "Registered &amp; corporate offices", "Mumbai and Delhi."), ("pin", "Branches", "Pune, Bangalore, Hyderabad, Chennai, Ahmedabad, Kolkata and Goa."), ("globe", "Tier II &amp; III cities", "A network across all Tier II and III cities.")]
    c = f'<section class="sec"><div class="wrap">{sh("Coverage at a glance", "One partner, whichever city you land in.")}{feats(cov)}</div></section>'
    return page("presence.html", "Our Presence | Trinity Rent A Car", "Trinity Rent A Car has offices in Mumbai and Delhi, branches in major cities and a network across Tier II and III cities in India.",
                hero, main + c + cta("Need a car in another city?", "Ask us. We will confirm availability for your route."))

def contact():
    hero = hero_small("Contact us", TAG, "Contact")
    form = f'''<div class="panel rv rv-l"><h2 style="font-size:1.6rem">Send your enquiry</h2><p class="form-note" style="margin-top:0">Submitting opens WhatsApp with your details filled in.</p>
<form data-wa="Hello Trinity Rent A Car, I would like a quote." novalidate><div class="form-g">
<div class="field plain"><label class="label" for="n">Name</label><input id="n" name="name" data-label="Name" autocomplete="name" required></div>
<div class="field plain"><label class="label" for="c">Company</label><input id="c" name="company" data-label="Company" autocomplete="organization"></div>
<div class="field plain"><label class="label" for="p">Phone</label><input id="p" type="tel" name="phone" data-label="Phone" inputmode="tel" autocomplete="tel" pattern="[0-9+\\-\\s]{{8,16}}" required></div>
<div class="field plain"><label class="label" for="e">Email</label><input id="e" type="email" name="email" data-label="Email" autocomplete="email"></div>
<div class="field plain"><label class="label" for="ci">Pickup city</label><select id="ci" name="city" data-label="Pickup city" required>{city_opts()}</select></div>
<div class="field plain"><label class="label" for="s">Service type</label><select id="s" name="service" data-label="Service" required>{svc_opts()}</select></div>
<div class="field plain full"><label class="label" for="d">Travel date</label><input id="d" type="date" name="date" data-label="Travel date"></div>
<div class="field full"><label class="label" for="m">Trip details</label><textarea id="m" name="details" data-label="Details" placeholder="Route, number of passengers, vehicle preference"></textarea></div>
<div class="full"><button class="btn btn-wa btn-wide" type="submit">{ic("wa")}Send on WhatsApp</button><p class="form-msg" role="status"></p></div></div></form></div>'''
    info = f'''<div class="rv rv-r"><ul class="info panel">
<li><div class="svc-ico">{ic("pin")}</div><div><b>Registered Head &amp; Corporate Office</b><span>Trinity Rent a Car<br>{ADDRESS}</span></div></li>
<li><div class="svc-ico">{ic("users")}</div><div><b>Contacts</b><span>Mr. Nelson Reynold Devdas &amp; Ms. Minakshi Nelson Devdas</span></div></li>
<li><div class="svc-ico">{ic("phone")}</div><div><b>Call us</b><a href="tel:+{WA_NUM}">{PHONE_DISPLAY}</a><br><a href="tel:+912231413830">{PHONE2}</a></div></li>
<li><div class="svc-ico">{ic("wa")}</div><div><b>WhatsApp</b><a href="{wa("Hello Trinity Rent A Car, I would like a quote.")}" target="_blank" rel="noopener">Message us</a></div></li>
<li><div class="svc-ico">{ic("mail")}</div><div><b>Email</b>{EMAIL_LINKS}</div></li></ul>
<div class="rounded zoom" style="margin-top:20px"><div class="mapph ph">{img("Map placeholder", 800, 500)}</div></div></div>'''
    main = f'''<section class="sec"><div class="wrap contact-g">{form}{info}</div></section>
<section class="sec sec-w"><div class="wrap">{sh("Before you ask", "Common questions about booking.")}{faq(FAQS[:4])}</div></section>'''
    return page("contact.html", "Contact & Get a Quote | Trinity Rent A Car", "Contact Trinity Rent A Car in Mira Road, Mumbai by phone, WhatsApp or email. Online service 24 hours, 365 days a year.", hero, main)

def notfound():
    hero = f'''<section class="hero hero-sm"><div class="hero-bg" aria-hidden="true"></div><div class="wrap hero-in"><h1>Page not found</h1><p class="lead">The page you are looking for has moved or does not exist.</p>
<div class="hero-btns"><a class="btn" href="index.html">Back to home {ic("arrow")}</a></div></div></section>'''
    return page("404.html", "Page not found | Trinity Rent A Car", "Page not found.", hero, "")

for name, fn in [("index", home), ("about", about), ("fleet", fleet), ("services", services), ("presence", presence), ("contact", contact), ("404", notfound)]:
    open(f"{name}.html", "w", encoding="utf-8").write(fn())
print("built v" + VERSION)
