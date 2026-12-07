# AMRIEKY Redesign — QA Report

Date: 2026-12-05 · last validation: 2026-12-07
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
| Internal links / assets (all HTML + CSS `url()`) | **7,588 references checked — 0 missing** |
| JSON-LD validity | **OK** (86 blocks parsed, 0 invalid) |
| Single H1 on content pages | **OK** after fixes (redirect stubs excepted) |
| Placeholder text / empty hash / alt-less images | **OK** |
| Legacy redirects | **52 generated — 0 broken** |
| Sitemap (`site/sitemap.xml`) | **106 URLs, valid** |
| Web manifest (`site/manifest.webmanifest`) | **valid** |
| AR ↔ EN page coverage | All new content pages mirrored (legacy redirect stubs intentionally AR-only) |
| Cart badge / cart rows / subtotal | **passed** |
| Checkout validation | **passed** (empty-submit shows required errors; success flow generates `AMR-…` order and WhatsApp link) |
| Search → shop filter (`?q=`) | **passed** (results, filtered count, clear) |
| Category chips / sorting | **passed** (iPhone chip = 24 services, watch chip = 5; natural model order verified 4 → 17 Pro Max) |
| Mobile overflow | **0** (390px and 500px, home/shop/checkout/product) |
| Desktop horizontal overflow | **0** (1440px) |
| WhatsApp number | **new `201202561266` everywhere; old number 0 occurrences in built output** |
| Payment methods | **InstaPay + Vodafone Cash + bank transfer present in AR/EN checkout and order flow** |
| GitHub Pages | **live at `https://alx-zoro-304.github.io/amerikey/`; workflow deploys `./site`** |

### E2E highlights

- Add 2 products → badge = 2, cart rows = 2, subtotal correct (9,500 EGP), quantity increment works.
- Empty cart/checkout/success states behave correctly.
- Order flow: `order-success.html?order=AMR-261207-XXXX` → success card → WhatsApp confirmation deep link contains order ID → reload works.
- English cart mirror works.

### Visual QA

- Category cards restructured (image area + bottom body) so titles/descriptions don’t overlap images; body-top ≥ image-bottom verified programmatically.
- Bento “7 day guarantee” card: added large gold numeral + dashed ring behind content, stacked above copy to avoid overlap.
- Mobile header search button visible and functional; mobile menu now includes a search entry.
- Phone numbers forced `dir="ltr"` (no reversed rendering on mobile).
- Add-to-cart buttons verified after card visual fix.

### Known / open items

- Real payment gateway (InstaPay / Vodafone Cash / bank transfer) integration pending — static build collects payment choice + ownership proof and sends WhatsApp confirmation.
- Custom production domain (optional); the current canonical `SITE_URL` is the GitHub Pages address.
- Odoo backend admin order sync (when backend is used).
- Email / SMS notification providers.
- Google Analytics / Search Console verification keys.

---

## 4. Update — 2026-12-07

Changes requested by the client and verified in this build:

- **Payments**: kept **bank transfer** and confirmed **InstaPay** and **Vodafone Cash** are all available in the checkout (AR + EN), in the JS order payload, and on the success page.
- **WhatsApp**: changed to **01202561266** (international `201202561266`); all `wa.me` links, footer/contact labels, and legal copy use the new number. The old `201115867153` / `+20 111 586 7153` has **0 occurrences** in the generated site.
- **Natural catalogue order**: devices are ordered by model generation — iPhone 4, 5s, 6, 7, 8, X, XS, XR, 11 … 17 Pro Max, then iPad, Apple Watch, network services, and tools. Checkout/pricing/related products follow the same order. The shop’s default sort is “Model order”; price and “most requested” sorts still work.
- **Canonical URL**: `SITE_URL` now defaults to `https://alx-zoro-304.github.io/amerikey`.
- **Broken-page report**: the earlier GitHub Pages URL served a Jekyll placeholder instead of the storefront. Pages is now configured with `build_type=workflow` and the Actions workflow publishes `./site`; home, shop, CSS, JS, product, and checkout pages were re-checked live.

Re-validation after the update:

| Check | Result |
| --- | --- |
| `python3 build.py` | **166 HTML files** |
| Links/assets | **7,588 checked — 0 missing** |
| JSON-LD | **86 blocks — 0 invalid** |
| Legacy redirects | **52 — 0 broken** |
| Shop cards | **39**, default first card **iPhone 4**, last iPhone category **17 Pro / 17 Pro Max** |
| Sort controls | name / featured / price-asc / price-desc all **passed** |
| Checkout E2E | **passed**, order `AMR-261207-…`, WhatsApp link contains the order ID and new number |
| Empty checkout validation | **6 inline errors** shown |
| Mobile overflow | **0** at 390 px and 500 px |
| Delivery ZIP | `deliverables/AMRIEKY-Redesign-Site-2026-12-07.zip` (309 entries, root `index.html`) |
| Screenshots PDF | `deliverables/AMRIEKY-Site-Screenshots-2026-12-07.pdf` (10 pages) |
