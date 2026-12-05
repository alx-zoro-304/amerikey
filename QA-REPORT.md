# AMRIEKY Redesign — QA Report

Date: 2026-12-05
Scope: New static storefront built from the old Odoo site audit — `https://amrikey1.odoo.com/`

## 1. Audit scope (old site)

Pages reviewed and evidence captured in `source/`:

- Home, Shop, Product detail, Cart (empty + filled), Checkout, Pricing, FAQ, About, Contact, Login.
- Blog index + posts, Policies (privacy/terms/refund), How-it-works, Success/thank-you flows.
- Legacy slug groups: `shop/…`, `web/…`, `shop-page-2.html`, `blog/…`.

Findings that drove the redesign:

- Checkout was not functional end-to-end (no clear order/payment handling).
- Several sections/pages were empty or contained placeholder copy.
- Branding/copy inconsistencies (naming, currency, legal positioning).
- Missing modern SEO/structural markup for the catalogue.

## 2. New build

- Generated files: **166 HTML** pages.
- Catalogue: **39 products**, prices **130–5,000 EGP** (iPhone 16 = 3,499 EGP, 16e = 4,000 EGP, 17 = 4,100 EGP, 17 Air = 4,800 EGP, 17 Pro Max = 5,000 EGP).
- Categories: iPhone / iPad / Apple Watch / Network / Tools (service groups).
- Languages: Arabic (root) with English mirror under `/en/`.
- Content: FAQ JSON-LD, 3 guides, policies, blog, about, contact, pricing, how-it-works.

## 3. Validation results (final run)

| Check | Result |
| --- | --- |
| Internal links / assets (all HTML + CSS `url()`) | **7,593 references checked — 0 missing** |
| JSON-LD validity | **OK** (fixed FAQ block; all others valid) |
| Single H1 on content pages | **OK** after fixes (redirect stubs excepted) |
| Placeholder text / empty hash / alt-less images | **OK** |
| Legacy redirects | **52 generated — 0 broken** |
| Sitemap (`site/sitemap.xml`) | **106 URLs, valid** |
| Web manifest (`site/manifest.webmanifest`) | **valid** |
| AR ↔ EN page coverage | All new content pages mirrored (legacy redirect stubs intentionally AR-only) |
| Cart badge / cart rows / subtotal | **passed** |
| Checkout validation | **passed** (empty-submit shows required errors; success flow generates `AMR-…` order and WhatsApp link) |
| Search → shop filter (`?q=`) | **passed** (results, filtered count, clear) |
| Category chips / sorting | **passed** (iPhone chip = 24 services, watch chip = 5) |
| Mobile overflow | **0** (390px and 500px viewports) |
| Desktop horizontal overflow | **0** (1440px) |

### E2E highlights

- Add 2 products → badge = 2, cart rows = 2, subtotal correct (9,500 EGP), quantity increment works.
- Empty cart/checkout/success states behave correctly.
- Order flow: `order-success.html?order=AMR-261205-XXXX` → success card → WhatsApp confirmation deep link contains order ID → reload works.
- English cart mirror works.

### Visual QA

- Category cards restructured (image area + bottom body) so titles/descriptions don’t overlap images; body-top ≥ image-bottom verified programmatically.
- Bento “7 day guarantee” card: added large gold numeral + dashed ring behind content, stacked above copy to avoid overlap.
- Mobile header search button visible and functional; mobile menu now includes a search entry.
- Phone numbers forced `dir="ltr"` (no reversed rendering on mobile).
- Add-to-cart buttons verified after card visual fix.

### Known / open items

- Real payment gateway (InstaPay / Vodafone Cash / bank transfer) integration pending — static build collects payment choice + ownership proof and sends WhatsApp confirmation.
- Production domain / `SITE_URL` to be set in `build.py` and deployed.
- Odoo backend admin order sync (when backend is used).
- Email / SMS notification providers.
- Google Analytics / Search Console verification keys.
