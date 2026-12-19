#!/usr/bin/env python3
"""Static site generator for Trinity Rent A Car. Run: python3 build.py
Bump VERSION on every release: it cache-busts the CSS, JS and logo links on all pages."""
import datetime
from urllib.parse import quote

VERSION = "1.0.1"
WA_NUM = "917045949883"          # WhatsApp number, country code first, digits only
PHONE_DISPLAY = "+91 70459 49883"
EMAIL = "info@example.com"       # replace with the real address
YEAR = datetime.date.today().year
V = f"?v={VERSION}"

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

# ---------- data ----------
FLEET = [
 dict(slug="executive", name="Executive", desc="Ideal for daily travel & city rides.", models="Maruti Dzire, Toyota Etios", seats="4 passengers", bags="2 bags"),
 dict(slug="premium", name="Premium", desc="Comfort and style for business travel.", models="Toyota Corolla, Toyota Camry", seats="4 passengers", bags="3 bags"),
 dict(slug="luxury", name="Luxury", desc="Premium travel with best-in-class comfort.", models="Mercedes E & S Class, BMW", seats="3 passengers", bags="3 bags"),
 dict(slug="suv-muv", name="SUV & MUV", desc="Spacious and versatile for group travel.", models="Innova Deluxe, Toyota Crysta, Kia Carnival", seats="6–7 passengers", bags="4 bags"),
 dict(slug="coach", name="Vans & Coaches", desc="Shared journeys for teams, delegates and tour groups.", models="Tempo Traveller, mini and full-size coaches", seats="12+ passengers", bags="Luggage hold"),
]
SERVICES = [
 ("airport", "plane", "Airport Transfers", "Punctual pick-ups and drops with a chauffeur who tracks your flight.",
  ["Meet-and-greet with name board", "Flight tracking for delays and early arrivals", "Fixed, transparent quotes"]),
 ("business", "briefcase", "Business Travel", "Daily, weekly and monthly rentals for teams, executives and visiting guests.",
  ["Dedicated account manager", "Consolidated monthly billing", "Reliable chauffeurs for regular routes"]),
 ("rentals", "car", "Car Rentals", "Chauffeur-driven cars for local runs, outstation trips and multi-day travel.",
  ["Local, outstation and multi-day plans", "Choose from Executive to Luxury", "One driver for the whole trip on request"]),
 ("coach", "bus", "Luxury Coach Tours", "Comfortable coaches and vans for group travel, offsites and pilgrimages.",
  ["Vans and coaches for 12+ guests", "Experienced long-distance drivers", "Route and halt planning"]),
 ("tours", "sign", "Domestic & Inbound Tours", "Planned itineraries and ground transport for visitors exploring India.",
  ["Custom multi-city itineraries", "Ground handling for international guests", "Assistance from arrival to departure"]),
 ("events", "users", "Conferences & Event Travel", "Fleet coordination for delegates, weddings, launches and corporate events.",
  ["Shuttle plans for large groups", "On-ground coordinator", "Branded and VIP movement"]),
]
CITIES = ["Mumbai", "Delhi", "Pune", "Bengaluru", "Hyderabad", "Chennai", "Ahmedabad", "Kolkata", "Goa", "Kochi"]
NAV = [("index.html", "Home"), ("about.html", "About Us"), ("fleet.html", "Our Fleet"), ("services.html", "Services"),
       ("presence.html", "Our Presence"), ("contact.html", "Contact")]

PHOTO_IDS = {
    "executive car": 164634,
    "premium car": 5800943,
    "luxury car": 3024008,
    "suv & muv car": 3024008,
    "vans & coaches car": 26919330,
    "airport transfers": 26919330,
    "business travel": 4001508,
    "car rentals": 164634,
    "luxury coach tours": 15433376,
    "domestic & inbound tours": 12823666,
    "conferences & event travel": 3856436,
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
    return '<option value="">Pickup City</option>' + "".join(f'<option>{c}</option>' for c in CITIES) + "<option>Other city</option>"

def svc_opts():
    return '<option value="">Service Type</option>' + "".join(f"<option>{s[2]}</option>" for s in SERVICES)

# ---------- shared chrome ----------
def header(active):
    items = []
    for href, label in NAV:
        on = ' class="on"' if href == active else ""
        if label == "Services":
            dd = "".join(f'<a href="services.html#{s[0]}">{ic(s[1])}{s[2]}</a>' for s in SERVICES)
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
    s = "".join(f'<li><a href="services.html#{x[0]}">{x[2]}</a></li>' for x in SERVICES[:5])
    return f'''<footer class="ftr"><div class="wrap">
<div class="ftr-g">
<div><img class="fl" src="assets/img/logo.svg{V}" alt="Trinity Rent A Car" width="176" height="60" loading="lazy"><p>Corporate car rentals and chauffeur-driven travel across India. Headquartered in Mumbai.</p>
<a class="btn btn-wa btn-sm" href="{wa("Hello Trinity Rent A Car, I would like to know more.")}" target="_blank" rel="noopener">{ic("wa")}Chat on WhatsApp</a></div>
<div><h4>Company</h4><ul>{q}</ul></div>
<div><h4>Services</h4><ul>{s}</ul></div>
<div><h4>Contact</h4><ul><li><a href="tel:+{WA_NUM}">{PHONE_DISPLAY}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Mumbai, Maharashtra, India</li><li>Booking support 24/7</li></ul></div>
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

FAQS = [
 ("How do I get a quote?", "Use the quick enquiry form, the contact page or WhatsApp. Share your pickup city, service type and travel dates and we will reply with a clear quote."),
 ("Do you offer monthly corporate rentals?", "Yes. We set up daily, weekly and monthly plans for companies, with a dedicated account manager and consolidated billing."),
 ("Are all cars chauffeur-driven?", "Our services are chauffeur-driven. Every driver is trained, courteous and familiar with city and highway routes."),
 ("Which cities do you cover?", "We are headquartered in Mumbai and operate across major cities and Tier II and III locations. See the Our Presence page for the list."),
 ("Can I book on short notice?", "Call or message us on WhatsApp any time. Our team is available 24/7 and will confirm what we can arrange."),
]

def fleet_home_card(f):
    return f'''<a class="fcard rv" href="fleet.html#{f["slug"]}"><div class="ph">{img(f["name"] + " car placeholder", 600, 375)}</div>
<div class="fbody"><div class="fhead"><h3>{f["name"]}</h3>{ic("arrow")}</div><p class="d">{f["desc"]}</p><p class="models">{f["models"]}</p></div></a>'''

def fleet_full_card(f):
    msg = f"Hello Trinity Rent A Car, I would like a quote for the {f['name']} category ({f['models']})."
    return f'''<article class="fcard rv" id="{f["slug"]}" data-cat="{f["slug"]}"><div class="ph">{img(f["name"] + " car placeholder", 600, 375)}</div>
<div class="fbody"><h3>{f["name"]}</h3><p>{f["desc"]}</p>
<div class="chips"><span class="chip">{ic("users")}{f["seats"]}</span><span class="chip">{ic("bag")}{f["bags"]}</span><span class="chip">{ic("check")}Air-conditioned</span></div>
<p class="models">{f["models"]}</p>
<a class="btn btn-sm btn-line" href="{wa(msg)}" target="_blank" rel="noopener">{ic("wa")}Get a quote</a></div></article>'''

# ---------- pages ----------
def home():
    hero = f'''<section class="hero"><div class="hero-bg" aria-hidden="true"></div><div class="wrap hero-in">
<h1>Reliable journeys. Thoughtfully managed.</h1>
<p class="lead">Corporate car rentals and chauffeur-driven travel across India.</p>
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
<div class="strip-i rv">{ic("headset")}<div><b>24/7 Assistance</b><span>Round-the-clock booking and support</span></div></div></div></section>'''
    fleet = f'''<section class="sec"><div class="wrap">{sh("Our Fleet", "A carefully chosen fleet for every travel need, from business travel to executive movement.")}
<div class="fleet-grid compact" data-stagger>{"".join(fleet_home_card(f) for f in FLEET[:4])}</div>
<p style="text-align:center;margin:32px 0 0" class="rv"><a class="btn btn-line" href="fleet.html">See the full fleet {ic("arrow")}</a></p></div></section>'''
    svc_icons = {"airport": "plane", "business": "briefcase", "rentals": "car", "coach": "bus", "tours": "sign", "events": "calendar"}
    tiles = "".join(f'<a class="svc rv" href="services.html#{s[0]}">{ic(svc_icons[s[0]])}{s[2].replace(" & ", " &amp; ")}</a>' for s in SERVICES)
    services = f'''<section class="sec sec-w"><div class="wrap svc-split"><div class="rv rv-l"><h2>Our Services</h2><p>End-to-end travel solutions for corporates, events and leisure, across India and select international locations.</p>
<a class="btn btn-line btn-sm" href="services.html">View All Services {ic("arrow")}</a></div><div class="svc-grid" data-stagger>{tiles}</div></div></section>'''
    why_items = [("users", "Dedicated account manager", "One point of contact who knows your travel patterns and handles changes quickly."),
                 ("card", "Consolidated billing", "A single monthly invoice for all trips, built for finance and travel desks."),
                 ("shield", "Trained chauffeurs", "Courteous, punctual and familiar with city and highway routes."),
                 ("car", "Well-maintained fleet", "Clean, air-conditioned vehicles serviced on schedule."),
                 ("route", "Trip updates on WhatsApp", "Driver details and pickup confirmations sent straight to your phone."),
                 ("headset", "24/7 support", "Reach a real person any time for changes, delays or emergencies.")]
    why = f'''<section class="sec"><div class="wrap">{sh("Why companies choose Trinity", "Travel that runs on time, so your people can focus on the work ahead.")}
<div class="grid3" data-stagger>{"".join(f'<div class="feat rv"><div class="svc-ico">{ic(i)}</div><h3>{t}</h3><p>{p}</p></div>' for i, t, p in why_items)}</div></div></section>'''
    steps = [("Share your plan", "Send pickup city, service type and dates by form, call or WhatsApp."), ("Get your quote", "We reply with the right vehicle and a clear price."),
             ("Confirm the booking", "Approve the quote and receive chauffeur and vehicle details."), ("Travel with confidence", "Your chauffeur arrives on time, and our team stays on call.")]
    how = f'''<section class="sec sec-d"><div class="wrap">{sh("How it works", "Four steps from enquiry to journey.")}
<div class="steps" data-stagger>{"".join(f'<div class="step rv"><h3>{t}</h3><p>{p}</p></div>' for t, p in steps)}</div></div></section>'''
    stats = f'''<section class="sec sec-w"><div class="wrap stats" data-stagger>
<div class="stat rv"><b data-count="50" data-suffix="+">0</b><span>Vehicles</span></div>
<div class="stat rv"><b data-count="7" data-suffix="+">0</b><span>Years of service</span></div>
<div class="stat rv"><b data-count="10" data-suffix="+">0</b><span>Cities and growing</span></div>
<div class="stat rv"><b data-count="24" data-suffix="/7">0</b><span>Assistance</span></div></div></section>'''
    pres = f'''<section class="sec pres"><div class="wrap pres-g"><div class="pres-img rv rv-l zoom"><div class="ph">{img("Mumbai skyline placeholder", 800, 500)}</div></div>
<div class="rv rv-r"><h2>Our Presence</h2><p>Headquartered in Mumbai with a strong network across major cities and Tier II &amp; III locations in India.</p>
<div class="cities">{"".join(f'<span class="city{" hq" if c == "Mumbai" else ""}">{ic("pin")}{c}</span>' for c in CITIES)}</div>
<a class="btn btn-ghost" href="presence.html">View Our Coverage {ic("arrow")}</a></div></div></section>'''
    quotes = [("Punctual every time, and the billing is simple for our finance team.", "Travel desk lead", "Mid-size IT services company"),
              ("Our visiting delegates were met at the airport and looked after throughout.", "Events manager", "Corporate events agency"),
              ("One number to call for every city we operate in. That saves us real time.", "Admin head", "Manufacturing company")]
    q = f'''<section class="sec"><div class="wrap">{sh("What clients say", "Feedback from teams who travel with us.")}
<!-- PLACEHOLDER testimonials: replace with real client feedback before launch -->
<div class="grid3" data-stagger>{"".join(f'<figure class="quote rv" style="margin:0"><div class="stars" aria-label="5 out of 5 stars">{ic("star")*5}</div><p>{a}</p><footer><b>{b}</b>{c}</footer></figure>' for a, b, c in quotes)}</div></div></section>'''
    f = f'<section class="sec sec-w"><div class="wrap">{sh("Questions, answered", "Quick answers to what corporate travellers ask most.")}{faq(FAQS)}</div></section>'
    return page("index.html", "Trinity Rent A Car | Corporate Car Rentals & Chauffeur-Driven Travel in India",
                "Corporate car rentals and chauffeur-driven travel across India. 50+ vehicles, 24/7 assistance, headquartered in Mumbai.",
                hero, enq + fleet + services + why + how + stats + pres + q + f + cta())

def about():
    hero = hero_small("Travel partner to India's corporates", "Established in 2019, we manage the journeys so your teams can focus on what matters.", "About Us")
    story = f'''<section class="sec"><div class="wrap split"><div class="rv rv-l"><h2>Our story</h2>
<p>Trinity Rent A Car was established in 2019 in Mumbai with a simple promise: reliable journeys, thoughtfully managed.</p>
<p>Today we operate a diverse, well-maintained fleet of 50+ vehicles and support corporates, event organisers and visitors across major cities and Tier II &amp; III locations.</p>
<ul class="ticks"><li>{ic("check")}Chauffeur-driven, every trip</li><li>{ic("check")}One point of contact for every city</li><li>{ic("check")}Support round the clock</li></ul></div>
<div class="rounded rv rv-r zoom"><div class="ph">{img("Trinity team placeholder", 800, 500)}</div></div></div></section>'''
    vals = [("clock", "Punctuality", "We plan routes and buffers so you arrive when you said you would."), ("shield", "Safety", "Maintained vehicles, trained chauffeurs and live trip support."),
            ("users", "Courtesy", "Professional, discreet service for executives and guests."), ("route", "Transparency", "Clear quotes and consolidated billing, with no surprises.")]
    v = f'''<section class="sec sec-w"><div class="wrap">{sh("What we stand for", "Four principles behind every trip.")}
<div class="grid4" data-stagger>{"".join(f'<div class="feat rv"><div class="svc-ico">{ic(i)}</div><h3>{t}</h3><p>{p}</p></div>' for i, t, p in vals)}</div></div></section>'''
    tl = f'''<section class="sec"><div class="wrap">{sh("Our journey", "From a Mumbai start-up to a national network.")}
<div class="timeline" data-stagger>
<div class="tl rv"><b>2019</b><p>Trinity Rent A Car is established in Mumbai.</p></div>
<div class="tl rv"><b>Growing network</b><p>We extend coverage to more metro cities and Tier II &amp; III locations.</p></div>
<div class="tl rv"><b>Today</b><p>50+ vehicles and 24/7 assistance, serving corporates across India.</p></div></div></div></section>'''
    return page("about.html", "About Us | Trinity Rent A Car", "Learn about Trinity Rent A Car, a Mumbai-headquartered corporate car rental and chauffeur-driven travel partner established in 2019.",
                hero, story + v + tl + cta())

def fleet():
    hero = hero_small("A fleet for every journey", "From city rides to executive movement and group travel.", "Our Fleet")
    tabs = '<div class="tabs rv" role="group" aria-label="Filter vehicles"><button class="tab" data-filter="all" aria-pressed="true">All</button>' + "".join(
        f'<button class="tab" data-filter="{f["slug"]}" aria-pressed="false">{f["name"]}</button>' for f in FLEET) + "</div>"
    grid = f'''<section class="sec"><div class="wrap">{tabs}<div class="fleet-grid" data-stagger style="grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr))">{"".join(fleet_full_card(f) for f in FLEET)}</div>
<p class="form-note" style="text-align:center;margin-top:24px">Vehicle models are indicative and subject to availability in your city.</p></div></section>'''
    inc = [("shield", "Trained chauffeur", "Courteous and familiar with local routes."), ("car", "Clean and air-conditioned", "Sanitised between trips and serviced on schedule."),
           ("route", "Trip tracking", "Pickup and driver details shared before you travel."), ("headset", "24/7 support", "A real person on call for changes and delays.")]
    f = f'''<section class="sec sec-w"><div class="wrap">{sh("Included with every vehicle", "The basics, done properly.")}
<div class="grid4" data-stagger>{"".join(f'<div class="feat rv"><div class="svc-ico">{ic(i)}</div><h3>{t}</h3><p>{p}</p></div>' for i, t, p in inc)}</div></div></section>'''
    return page("fleet.html", "Our Fleet | Trinity Rent A Car", "Executive, Premium, Luxury, SUV & MUV and coach options for corporate and event travel across India.",
                hero, grid + f + cta("Not sure which vehicle fits?", "Tell us your group size and route and we will suggest the right one."))

def services():
    hero = hero_small("Travel solutions, end to end", "For corporates, events and leisure, across India and select international locations.", "Services")
    rows = ""
    for sid, icon, title, desc, ticks in SERVICES:
        t = "".join(f"<li>{ic('check')}{x}</li>" for x in ticks)
        rows += f'''<div class="svc-row" id="{sid}"><div class="svc-media rv zoom"><div class="ph">{img(title + " placeholder", 800, 500)}</div></div>
<div class="rv"><div class="svc-ico">{ic(icon)}</div><h2>{title}</h2><p>{desc}</p><ul class="ticks">{t}</ul>
<a class="btn btn-line btn-sm" href="{wa(f"Hello Trinity Rent A Car, I would like a quote for {title}.")}" target="_blank" rel="noopener">{ic("wa")}Enquire on WhatsApp</a></div></div>'''
    main = f'<section class="sec"><div class="wrap">{rows}</div></section>'
    steps = [("Share your plan", "Tell us what you need."), ("Get your quote", "We reply with options."), ("Confirm", "Approve and receive details."), ("Travel", "We stay on call throughout.")]
    how = f'''<section class="sec sec-d"><div class="wrap">{sh("How we work", "A simple process for every service.")}<div class="steps" data-stagger>{"".join(f'<div class="step rv"><h3>{t}</h3><p>{p}</p></div>' for t, p in steps)}</div></div></section>'''
    return page("services.html", "Services | Trinity Rent A Car", "Airport transfers, business travel, car rentals, luxury coach tours, domestic and inbound tours, and conference and event travel.",
                hero, main + how + cta())

def presence():
    hero = hero_small("Present where you travel", "Headquartered in Mumbai with a network across major cities and Tier II &amp; III locations.", "Our Presence")
    chips = "".join(f'<a class="city{" hq" if c == "Mumbai" else ""}" href="{wa(f"Hello Trinity Rent A Car, I need a car in {c}.")}" target="_blank" rel="noopener">{ic("pin")}{c}{" (HQ)" if c == "Mumbai" else ""}</a>' for c in CITIES)
    main = f'''<section class="sec light"><div class="wrap split"><div class="rv rv-l"><h2>Cities we serve</h2><p>Tap a city to message us on WhatsApp. Cities beyond this list are served on request, so ask us about your route.</p>
<div class="cities">{chips}</div></div><div class="rounded rv rv-r zoom"><div class="mapph ph">{img("Coverage map placeholder", 800, 500)}</div></div></div></section>'''
    cov = [("globe", "Metro cities", "Daily, monthly and airport services in India's largest business hubs."), ("pin", "Tier II & III", "Local support in growing business and industrial towns."), ("route", "Outstation & intercity", "Continuous chauffeur-driven travel between cities.")]
    c = f'''<section class="sec sec-w"><div class="wrap">{sh("Coverage at a glance", "One partner, whichever city you land in.")}
<div class="grid3" data-stagger>{"".join(f'<div class="feat rv"><div class="svc-ico">{ic(i)}</div><h3>{t.replace(" & ", " &amp; ")}</h3><p>{p}</p></div>' for i, t, p in cov)}</div></div></section>'''
    return page("presence.html", "Our Presence | Trinity Rent A Car", "Trinity Rent A Car operates from Mumbai across Delhi, Pune, Bengaluru, Hyderabad, Chennai, Ahmedabad, Kolkata, Goa, Kochi and more.",
                hero, main + c + cta("Need a car in another city?", "Ask us. We will confirm availability for your route."))

def contact():
    hero = hero_small("Request a quote", "Share your plan. We reply with a clear quote, usually the same day.", "Contact")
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
<li><div class="svc-ico">{ic("phone")}</div><div><b>Call us</b><a href="tel:+{WA_NUM}">{PHONE_DISPLAY}</a></div></li>
<li><div class="svc-ico">{ic("wa")}</div><div><b>WhatsApp</b><a href="{wa("Hello Trinity Rent A Car, I would like a quote.")}" target="_blank" rel="noopener">Message us</a></div></li>
<li><div class="svc-ico">{ic("mail")}</div><div><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
<li><div class="svc-ico">{ic("pin")}</div><div><b>Headquarters</b><span>Mumbai, Maharashtra, India</span></div></li>
<li><div class="svc-ico">{ic("clock")}</div><div><b>Support hours</b><span>24 hours, 7 days a week</span></div></li></ul>
<div class="rounded zoom" style="margin-top:20px"><div class="mapph ph">{img("Map placeholder", 800, 500)}</div></div></div>'''
    main = f'''<section class="sec"><div class="wrap contact-g">{form}{info}</div></section>
<section class="sec sec-w"><div class="wrap">{sh("Before you ask", "Common questions about booking.")}{faq(FAQS[:4])}</div></section>'''
    return page("contact.html", "Contact & Get a Quote | Trinity Rent A Car", "Request a quote from Trinity Rent A Car by form, phone or WhatsApp. Available 24/7.", hero, main)

def notfound():
    hero = f'''<section class="hero hero-sm"><div class="hero-bg" aria-hidden="true"></div><div class="wrap hero-in"><h1>Page not found</h1><p class="lead">The page you are looking for has moved or does not exist.</p>
<div class="hero-btns"><a class="btn" href="index.html">Back to home {ic("arrow")}</a></div></div></section>'''
    return page("404.html", "Page not found | Trinity Rent A Car", "Page not found.", hero, "")

for name, fn in [("index", home), ("about", about), ("fleet", fleet), ("services", services), ("presence", presence), ("contact", contact), ("404", notfound)]:
    open(f"{name}.html", "w", encoding="utf-8").write(fn())
print("built v" + VERSION)
