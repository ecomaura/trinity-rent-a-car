# Trinity Rent A Car website

Static multi-page site (HTML, CSS, vanilla JS). Pages: Home, About, Fleet, Services, Presence, Contact, 404.

- **Edit content / regenerate pages:** `python3 build.py` (header, footer and all pages are generated from it).
- **Release version:** bump `VERSION` in `build.py` and rebuild. It cache-busts the CSS, JS and logo links on every page.
- **WhatsApp number, email:** `WA_NUM`, `PHONE_DISPLAY`, `EMAILS` at the top of `build.py`.
- **Images:** every image is a placeholder. Replace `assets/img/placeholder.svg` usages with real photos, and swap `assets/img/hero-bg.svg` (used as the hero background via CSS) with a real hero photo.
- Content comes from the Trinity company profile deck (company, fleet, services, commitments, presence, contact).
