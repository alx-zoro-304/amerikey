# AMRIEKY — iCloud OFF · Modern Static Redesign

A complete, premium, mobile-first storefront for **AMRIEKY / ICloud OFF** — an independent
iCloud & carrier unlock service for Apple devices, delivered fully online in Egypt with EGP pricing.

This is a **standalone static website**: no backend, no Odoo dependency, no database. The whole
storefront (home, catalog, product pages, guides, FAQ, policies, blog, cart, checkout, success)
is generated from source-of-truth data files and Jinja2 templates, then served as plain HTML/CSS/JS.

The visual and functional redesign of the existing client site (`https://amrikey1.odoo.com/`) into a
more modern, stable, premium storefront.

---

## Quick start

```bash
cd /home/zoro/amrikey-redesign

python3 -m pip install jinja2      # build dependency
python3 build.py                    # generates ./site
python3 -m http.server 8000 --directory site
# open http://127.0.0.1:8000/
```

### Commands

| Command | Purpose |
| --- | --- |
| `python3 build.py` | Renders all Jinja2 templates into static HTML in `site/`. |
| `node --check site/assets/js/app.js` | JS syntax check (generated `site/assets/js/products.js` included). |

### Generated output

`python3 build.py` produces **166 HTML files**:

- `site/index.html` — home (Arabic root)
- `site/shop.html` — full catalog
- `site/product/<slug>.html` — 39 product pages
- `site/guides/*.html` — 3 long-form guides
- `site/{about,faq,how-it-works,pricing,blog,blog/...,contact,checkout,cart,order-success,privacy,terms,refund,404}.html`
- `site/en/...` — English mirror of all primary pages/products/guides
- `site/robots.txt`, `site/sitemap.xml`, `site/manifest.webmanifest`, `site/_redirects`
- `site/assets/` — brand, fonts (WOFF2), product images, CSS, JS

---

## What's inside

### Storefront

- Premium dark/black identity with warm gold accents (client branding assets, local fonts, no external CDN fonts).
- Hero with value props, interactive device finder, social-proof panel, category bento, guarantee/visual modules.
- Catalog: 39 services + tools, category filters, full-text search, sorting, result counts, empty states.
- Product pages: media stage, specs/service details, quantity, add-to-cart, WhatsApp ordering.
- Cart: localStorage persistence (`amrikey_cart_v1`), quantity controls, subtotal, totals.
- Checkout: customer info + device serial/IMEI + ownership confirmation + payment method choice (InstaPay / Vodafone Cash / bank transfer) + terms acceptance.
- Order success: generated order reference (`AMR-…`), WhatsApp confirmation deep link, local order persistence (`amrikey_orders_v1`).

### Content

- AR-first copy with complete English mirror (`i18n.py`).
- FAQs with schema.org `FAQPage` JSON-LD.
- 3 long-form guides (planned slugs: `how-to-know-icloud-locked`, `icloud-unlock-vs-carrier-unlock`, `prepare-before-unlock`).
- Policies: privacy, terms, refund.
- Blog section.

### Technical

- Static generation via Python `jinja2`.
- Design system: single concatenated `site/assets/css/main.css` (vanilla CSS custom properties).
- App behaviour: `site/assets/js/app.js` (cart, checkout, success, search, filters, menu, forms, toasts) + generated `site/assets/js/products.js`.
- No framework dependencies on the front end.

---

## Brand & legal content preserved from the old site

- Independent-service positioning: **not affiliated with Apple Inc.** — disclaimer present on site.
- Real claims preserved: 72-hour service, signal/official unlock or bypass without signal, 7-day money-back guarantee, 1–3 working days delivery, Cairo/Egypt.
- Real contact: `01202561266` (WhatsApp `201202561266`), `amrikey@gmail.com`, Instagram `amrikey.icloud`, YouTube `@amrikeyiCloud`, TikTok `@amrkey1`.
- Real social proof: 19,900+ followers, 110,000+ likes.

---

## Pricing / catalogue

- Exact catalogue preserved from the old store: **39 products**, prices from **130 EGP to 5,000 EGP**.
- EGP only; payment confirmed through WhatsApp (InstaPay / Vodafone Cash / bank transfer options captured in checkout).

---

## Checkout & payment

- All data is captured client-side and orders are stored in the visitor's `localStorage`.
- Order success page generates references like `AMR-261205-XXXX` and deep-links WhatsApp with the order summary.
- **No real payment gateway is processed by this static build.** Payment confirmation flows through WhatsApp until a production gateway is integrated.

---

## Deployment

The output in `site/` is fully static and can be hosted anywhere (Netlify, Vercel, GitHub Pages, S3 + CloudFront, nginx, Apache…).

1. `SITE_URL` defaults to `https://alx-zoro-304.github.io/amerikey` and can be overridden for a custom domain:
   `SITE_URL=https://example.com python3 build.py`.
2. Update `site/_redirects` if needed (SPA-style fallback is not required for the current file-based routing).
3. Upload contents of `site/` to the web root.
4. Keep `sitemap.xml`, `robots.txt`, `manifest.webmanifest` at root.

GitHub Pages deploys automatically from `main` through `.github/workflows/deploy.yml`, publishing `./site`.

```text
/ -> /index.html
/shop.html -> /shop.html
/product/<slug>.html -> /product/<slug>.html
/guides/<slug>.html -> /guides/<slug>.html
/en/<page>      -> English mirror
```

---

## Quality / QA status

See [QA-REPORT.md](./QA-REPORT.md).

- 166 generated HTML files, all local links/assets validated (0 broken).
- JSON-LD blocks validated; single H1 per content page.
- Cart / checkout / order-success E2E (add → cart → qty → validate → checkout → success → WhatsApp link) passed.
- Search / filters / sort E2E passed.
- Legacy URL redirects validated (0 broken).
- Mobile overflow checks passed at 390px and 500px viewports.

### Delivery package

- `deliverables/AMRIEKY-Redesign-Site-2026-12-07.zip` — deployable static site (`site/` contents, ~6.1 MB).
- `deliverables/AMRIEKY-Site-Screenshots-2026-12-07.pdf` — client-delivery screenshots PDF (10 pages, updated 7 Dec 2026).

Upload the ZIP content to any static host, e.g. Netlify/Vercel/GitHub Pages drag & drop.

---

## License / disclaimer

This is a client project for AMRIEKY. Apple Inc. is not affiliated with or endorsed by AMRIEKY.
Product names, marks and images belong to their respective owners.
