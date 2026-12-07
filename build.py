#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the static AMRIEKY site from data.py + Jinja templates.

Usage:  python3 build.py
Output: ./site
"""
from __future__ import annotations

import json
import os
import re
import shutil
from datetime import date
from pathlib import Path
from urllib.parse import quote

from jinja2 import Environment, FileSystemLoader, select_autoescape

from data import (
    BRAND, CATEGORIES, CATEGORY_COPY, CATEGORY_INDEX, FAQ, POLICIES, POSTS,
    PRODUCTS, PRODUCT_INDEX,
)
from i18n import S

ROOT = Path(__file__).resolve().parent
SITE = ROOT / "site"
TEMPLATES = ROOT / "templates"
SITE_URL = os.environ.get(
    "SITE_URL", "https://alx-zoro-304.github.io/amerikey"
).rstrip("/")

AR_MONTHS = [
    "يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو",
    "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر",
]
EN_MONTHS = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
]


def money(value):
    try:
        return f"{int(round(float(value))):,}"
    except (TypeError, ValueError):
        return str(value)


def datefmt(value, lang="ar"):
    if isinstance(value, str):
        y, m, d = (int(x) for x in value.split("-"))
    else:
        y, m, d = value.year, value.month, value.day
    months = AR_MONTHS if lang == "ar" else EN_MONTHS
    return f"{d} {months[m - 1]} {y}"


def depth_of(path: str) -> int:
    return path.count("/")


def build_context(lang: str) -> dict:
    t = S[lang]
    products = []
    for p in PRODUCTS:
        p = dict(p)
        p["image_file"] = (p["image"] + ".svg") if p["image"] == "40" else (p["image"] + ".webp")
        products.append(p)
        p["url"] = f"product/{p['slug']}.html"

    product_index = {p["id"]: p for p in products}
    categories = []
    for c in CATEGORIES:
        c = dict(c)
        c["image_file"] = (
            c["image"].replace("_detail", "-detail") + ".webp"
            if c["image"].endswith("_detail")
            else c["image"] + ".webp"
        )
        members = [p for p in products if p["category"] == c["key"]]
        c["_count"] = len(members)
        c["_min"] = min((p["price"] for p in members), default=0)
        categories.append(c)
    category_index = {c["key"]: c for c in categories}

    posts = []
    for post in POSTS:
        post = dict(post)
        post["image_file"] = (
            post["image"].replace("_detail", "-detail") + ".webp"
            if post["image"].endswith("_detail")
            else post["image"] + ".webp"
        )
        posts.append(post)

    pricing_groups = []
    for c in categories:
        members = [p for p in products if p["category"] == c["key"]]
        pricing_groups.append({"cat": c, "products": members})

    featured = sorted(products, key=lambda p: (p["rank"], p["price"]))[:8]
    cross_ids = ["43", "44", "22"]
    cross_sell = [product_index[i] for i in cross_ids if i in product_index]

    return {
        "lang": lang,
        "t": t,
        "brand": BRAND,
        "products": products,
        "product_index": product_index,
        "categories": categories,
        "category_index": category_index,
        "category_copy": CATEGORY_COPY,
        "featured": featured,
        "cross_sell": cross_sell,
        "faq": FAQ,
        "faq_home": FAQ[:6],
        "posts": posts,
        "pricing_groups": pricing_groups,
    }


def absolute(page_path: str, lang: str) -> str:
    path = page_path
    if path == "index.html":
        path = ""
    if lang == "en":
        return f"{SITE_URL}/en/{path}"
    return f"{SITE_URL}/{path}"


def rel_bases(page_path: str, lang: str):
    depth = depth_of(page_path)
    lang_base = "../" * depth
    asset_base = "../" * (depth + (1 if lang == "en" else 0))
    if lang == "ar":
        alt_href = asset_base + "en/" + page_path
        alt_abs = f"{SITE_URL}/en/" + page_path
    else:
        alt_href = asset_base + page_path
        alt_abs = f"{SITE_URL}/" + page_path
    return lang_base, asset_base, alt_href, alt_abs


def js_config(lang, lang_base, asset_base):
    t = S[lang]
    labels = dict(t["js"])
    labels.update({
        "payment_instapay": t["checkout"]["payment_instapay"],
        "payment_vodafone": t["checkout"]["payment_vodafone"],
        "payment_bank": t["checkout"]["payment_bank"],
        "subtotal": t["cart"]["subtotal"],
        "total": t["cart"]["total"],
        "cart_title": t["cart"]["title"],
        "checkout_title": t["checkout"]["title"],
        "remove": t["cart"]["remove"],
        "qty": t["cart"]["qty"],
        "price": t["cart"]["price"],
        "summary": t["cart"]["summary"],
        "checkout": t["cart"]["checkout"],
        "empty_title": t["cart"]["empty_title"],
        "empty_sub": t["cart"]["empty_sub"],
        "empty_cta": t["cart"]["empty_cta"],
        "free": t["cart"]["free"],
        "items": t["checkout"]["items"],
        "err_name": t["checkout"]["err_name"],
        "err_phone": t["checkout"]["err_phone"],
        "err_email": t["checkout"]["err_email"],
        "err_device": t["checkout"]["err_device"],
        "err_payment": t["checkout"]["err_payment"],
        "err_ownership": t["checkout"]["err_ownership"],
        "err_terms": t["checkout"]["err_terms"],
        "err_generic": t["checkout"]["err_generic"],
        "success_redirect": t["checkout"]["success_redirect"],
        "missing": t["success"]["missing"],
        "next_steps": t["success"]["next_steps"],
        "order_number": t["success"]["order_number"],
        "order_date": t["success"]["order_date"],
        "payment": t["success"]["payment"],
        "success_total": t["success"]["total"],
        "whatsapp": t["whatsapp_us"],
        "contact_required": t["contact"]["form_required"],
        "contact_intro": (
            "مرحبًا AMRIEKY،\n" if lang == "ar" else "Hi AMRIEKY,\n"
        ),
        "contact_name": t["contact"]["form_name"],
        "contact_phone": t["contact"]["form_phone"],
        "contact_subject": t["contact"]["form_subject"],
        "contact_message": t["contact"]["form_message"],
        "search_empty": t["search_modal"]["empty"],
        "search_all": t["search_modal"]["all"],
    })
    return {
        "lang": lang,
        "dir": t["dir"],
        "langBase": lang_base,
        "assetBase": asset_base,
        "currency": t["currency"],
        "whatsapp": BRAND["whatsapp"],
        "phone": BRAND["phone_display"],
        "email": BRAND["email"],
        "shopUrl": lang_base + "shop.html",
        "cartUrl": lang_base + "cart.html",
        "checkoutUrl": lang_base + "checkout.html",
        "successUrl": lang_base + "order-success.html",
        "productPattern": lang_base + "product/{slug}.html",
        "storage": {
            "cart": "amrikey_cart_v1",
            "order": "amrikey_last_order",
            "orders": "amrikey_orders_v1",
        },
        "labels": labels,
    }


def make_env():
    env = Environment(
        loader=FileSystemLoader(str(TEMPLATES)),
        autoescape=select_autoescape(["html", "xml"]),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    env.filters["price"] = money
    env.filters["datefmt"] = datefmt
    return env


PAGE_META = {
    "home": {
        "title": {
            "ar": "AMRIEKY — فك قفل iCloud لأجهزة iPhone وiPad وApple Watch",
            "en": "AMRIEKY — iCloud Unlock for iPhone, iPad & Apple Watch",
        },
        "desc": {
            "ar": "فك قفل iCloud وفك قفل الشبكة لأجهزة Apple — خدمة رقمية بالكامل، خلال 1–72 ساعة، بضمان استرداد 7 أيام ودعم واتساب 24/7.",
            "en": "Permanent iCloud and carrier unlock for Apple devices — fully online, completed in 1–72 hours, with a 7-day guarantee and 24/7 WhatsApp support.",
        },
    },
    "shop": {
        "title": {"ar": "المتجر — خدمات فك القفل والأدوات | AMRIEKY", "en": "Shop — Unlock Services & Tools | AMRIEKY"},
        "desc": {
            "ar": "تسوق خدمات فك قفل iCloud وشبكات الاتصال وأدوات التفعيل لأجهزة Apple. أسعار واضحة بالجنيه المصري وتنفيذ أونلاين.",
            "en": "Shop iCloud unlock, carrier unlock, and activation tools for Apple devices. Clear EGP pricing and online delivery.",
        },
    },
    "about": {
        "title": {"ar": "من نحن | AMRIEKY", "en": "About us | AMRIEKY"},
        "desc": {
            "ar": "AMRIEKY خدمة مصرية متخصصة في فك قفل iCloud وشبكات الاتصال لأجهزة Apple — أونلاين بالكامل وبشفافية.",
            "en": "AMRIEKY is an Egyptian service specialised in iCloud and carrier unlock for Apple devices — fully online and transparent.",
        },
    },
    "contact": {
        "title": {"ar": "تواصل معنا | AMRIEKY", "en": "Contact us | AMRIEKY"},
        "desc": {
            "ar": "كلم فريق AMRIEKY على واتساب أو الهاتف أو البريد. دعم 24/7 لأسئلة فك قفل iCloud والشبكات.",
            "en": "Reach the AMRIEKY team on WhatsApp, phone, or email. 24/7 support for iCloud and carrier unlock questions.",
        },
    },
    "faq": {
        "title": {"ar": "الأسئلة الشائعة | AMRIEKY", "en": "FAQ | AMRIEKY"},
        "desc": {
            "ar": "إجابات واضحة عن فك قفل iCloud، فك قفل الشبكات، المدة، الضمان، وإثبات الملكية.",
            "en": "Clear answers about iCloud unlock, carrier unlock, timelines, guarantees, and proof of ownership.",
        },
    },
    "how": {
        "title": {"ar": "كيف تعمل الخدمة؟ | AMRIEKY", "en": "How it works | AMRIEKY"},
        "desc": {
            "ar": "اعرف خطوات فك قفل iCloud والشبكات: اختيار الخدمة، تأكيد الطلب، بيانات الجهاز، والتنفيذ خلال 1–72 ساعة.",
            "en": "Learn the iCloud and carrier unlock process: choose a service, confirm, send device details, and get it done in 1–72 hours.",
        },
    },
    "pricing": {
        "title": {"ar": "الأسعار | AMRIEKY", "en": "Pricing | AMRIEKY"},
        "desc": {
            "ar": "قائمة أسعار فك قفل iCloud لجميع موديلات iPhone وiPad وApple Watch، وفك قفل الشبكات والأدوات.",
            "en": "Full pricing for iCloud unlock on iPhone, iPad, and Apple Watch, plus carrier unlock and tools.",
        },
    },
    "blog": {
        "title": {"ar": "الأدلة | AMRIEKY", "en": "Guides | AMRIEKY"},
        "desc": {
            "ar": "أدلة AMRIEKY لفهم قفل iCloud، فك قفل الشبكة، وتجهيز جهازك قبل الطلب.",
            "en": "AMRIEKY guides to understand iCloud lock, carrier unlock, and preparing your device before ordering.",
        },
    },
    "cart": {
        "title": {"ar": "سلة الطلب | AMRIEKY", "en": "Your cart | AMRIEKY"},
        "desc": {"ar": "راجع خدماتك قبل إتمام الطلب.", "en": "Review your services before checkout."},
    },
    "checkout": {
        "title": {"ar": "إتمام الطلب | AMRIEKY", "en": "Checkout | AMRIEKY"},
        "desc": {"ar": "أكمل طلبك في خطوة واحدة آمنة.", "en": "Complete your order in one secure step."},
    },
    "success": {
        "title": {"ar": "تم استلام طلبك | AMRIEKY", "en": "Order received | AMRIEKY"},
        "desc": {"ar": "تم استلام طلبك بنجاح.", "en": "Your order has been received."},
    },
    "notfound": {
        "title": {"ar": "الصفحة غير موجودة | AMRIEKY", "en": "Page not found | AMRIEKY"},
        "desc": {"ar": "الصفحة غير موجودة.", "en": "Page not found."},
    },
}


def render_page(env, lang, template, page_path, active=None, **extra):
    lang_base, asset_base, alt_href, alt_abs = rel_bases(page_path, lang)
    canonical = absolute(page_path, lang)
    ctx = build_context(lang)
    meta = extra.pop("meta", None)
    if meta is None:
        meta = PAGE_META.get(extra.get("page", "home"), PAGE_META["home"])
    page_title = extra.pop("page_title", meta["title"][lang])
    meta_desc = extra.pop("meta_desc", meta["desc"][lang])
    page = extra.pop("page", os.path.splitext(page_path)[0].replace("/", "-"))
    noindex = extra.pop("noindex", page in {"cart", "checkout", "success", "notfound"})
    ctx.update({
        "page_title": page_title,
        "meta_desc": meta_desc,
        "page": page,
        "active": active,
        "lang_base": lang_base,
        "base": asset_base,
        "alt_href": alt_href,
        "alt_abs": alt_abs,
        "canonical": canonical,
        "noindex": noindex,
        "js_config": js_config(lang, lang_base, asset_base),
        "site_url": SITE_URL,
    })
    ctx.update(extra)

    html = env.get_template(template).render(**ctx)
    target = SITE / ("en/" if lang == "en" else "") / page_path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html, encoding="utf-8")
    return target


def build_pages(env):
    root_pages = [
        ("index.html", "home.html", "home", None),
        ("shop.html", "shop.html", "shop", "shop"),
        ("how-it-works.html", "how.html", "how", "how"),
        ("pricing.html", "pricing.html", "pricing", "pricing"),
        ("faq.html", "faq.html", "faq", "faq"),
        ("about.html", "about.html", "about", "about"),
        ("contact.html", "contact.html", "contact", "contact"),
        ("cart.html", "cart.html", "cart", None),
        ("checkout.html", "checkout.html", "checkout", None),
        ("order-success.html", "success.html", "success", None),
        ("blog.html", "blog.html", "blog", None),
        ("privacy.html", "policy.html", "privacy", None),
        ("terms.html", "policy.html", "terms", None),
        ("refund.html", "policy.html", "refund", None),
        ("404.html", "notfound.html", "notfound", None),
    ]
    for lang in ("ar", "en"):
        for path, template, page, active in root_pages:
            extra = {"page": page}
            if page in ("privacy", "terms", "refund"):
                p = POLICIES[page]
                loc = {
                    "title": p["title"][lang],
                    "intro": p["intro"][lang],
                    "updated": p["updated"],
                    "sections": [
                        {"h": s["h"][lang], "p": s["p"][lang]} for s in p["sections"]
                    ],
                }
                extra.update({
                    "policy": loc,
                    "page_title": f"{loc['title']} | AMRIEKY",
                    "meta_desc": loc["intro"],
                })
            if page == "faq":
                faq_ld = {
                    "@context": "https://schema.org",
                    "@type": "FAQPage",
                    "mainEntity": [
                        {
                            "@type": "Question",
                            "name": item["q"][lang],
                            "acceptedAnswer": {"@type": "Answer", "text": item["a"][lang]},
                        }
                        for item in FAQ
                    ],
                }
                extra["faq_jsonld"] = json.dumps(faq_ld, ensure_ascii=False).replace("</", "<\\/")
            render_page(env, lang, template, path, active=active, **extra)

        # Product pages
        for p in PRODUCTS:
            cat = CATEGORY_INDEX[p["category"]]
            copy_src = CATEGORY_COPY[p["category"]]
            headline = copy_src["title"][lang].format(model=p["name"])
            copy = {
                "title": headline,
                "short": copy_src["short"][lang].format(model=p["name"]),
                "description": copy_src["description"][lang].format(model=p["name"]),
                "features": copy_src["features"][lang],
                "requirements": copy_src["requirements"][lang],
            }
            siblings = [x for x in PRODUCTS if x["category"] == p["category"]]
            position = next(
                (i for i, x in enumerate(siblings) if x["id"] == p["id"]),
                0,
            )
            after = siblings[position + 1:position + 5]
            before = siblings[max(0, position - 4):position]
            related = (after + list(reversed(before)))[:4]
            detail_file = "40.svg" if p["image"] == "40" else p["image"] + "-detail.webp"
            price_label = f"{money(p['price'])} {'ج.م' if lang == 'ar' else 'EGP'}"
            if lang == "ar":
                wa_msg = f"مرحبًا AMRIEKY، عايز أطلب {p['name']} بسعر {price_label}."
            else:
                wa_msg = f"Hi AMRIEKY, I would like to order {p['name']} for {price_label}."
            product_jsonld = {
                "@context": "https://schema.org",
                "@type": "Product",
                "name": headline,
                "description": copy["short"],
                "sku": p["id"],
                "brand": {"@type": "Brand", "name": "AMRIEKY"},
                "image": f"{SITE_URL}/assets/products/{detail_file}",
                "offers": {
                    "@type": "Offer",
                    "url": absolute(p["url"], lang),
                    "priceCurrency": "EGP",
                    "price": p["price"],
                    "availability": "https://schema.org/InStock",
                },
            }
            render_page(
                env, lang, "product.html", p["url"], active="shop",
                page="product",
                product={**p, "image_file": detail_file},
                cat={**cat, **build_context(lang)["category_index"][cat["key"]]},
                copy=copy,
                related=related,
                wa_product=f"https://wa.me/{BRAND['whatsapp']}?text={quote(wa_msg)}",
                product_jsonld=json.dumps(product_jsonld, ensure_ascii=False),
                page_title=f"{headline} | AMRIEKY",
                meta_desc=copy["short"],
            )

        # Guide / article pages
        for i, post in enumerate(POSTS):
            related = [x for x in POSTS if x["slug"] != post["slug"]][:2]
            article_jsonld = {
                "@context": "https://schema.org",
                "@type": "Article",
                "headline": post["title"][lang],
                "description": post["excerpt"][lang],
                "datePublished": post["date"],
                "dateModified": post["date"],
                "author": {"@type": "Organization", "name": "AMRIEKY"},
                "publisher": {"@type": "Organization", "name": "AMRIEKY"},
                "mainEntityOfPage": absolute(f"guides/{post['slug']}.html", lang),
            }
            render_page(
                env, lang, "article.html", f"guides/{post['slug']}.html",
                page="article",
                post={**post, "image_file": (
                    post["image"].replace("_detail", "-detail") + ".webp"
                    if post["image"].endswith("_detail")
                    else post["image"] + ".webp"
                )},
                related=related,
                article_jsonld=json.dumps(article_jsonld, ensure_ascii=False),
                page_title=f"{post['title'][lang]} | AMRIEKY",
                meta_desc=post["excerpt"][lang],
            )


def build_products_js():
    cats = []
    for c in CATEGORIES:
        cats.append({
            "key": c["key"],
            "nameAr": c["name"]["ar"],
            "nameEn": c["name"]["en"],
            "labelAr": c["label"]["ar"],
            "labelEn": c["label"]["en"],
        })
    cat_index = {c["key"]: c for c in cats}
    synonyms = {
        "iphone": "ايفون آيفون ايفون موبايل phone mobile iphone",
        "ipad": "ايباد آيباد تاب تابلت ipad tablet",
        "watch": "ساعة ساعه واتش watch apple watch",
        "network": "شبكة شبكه سيم شريحة فك قفل carrier sim unlock network",
        "tools": "أداة اداة برنامج أداة تفعيل tools software iremoval hfz iezpro",
    }
    data = []
    for p in PRODUCTS:
        c = cat_index[p["category"]]
        image = (p["image"] + ".svg") if p["image"] == "40" else (p["image"] + ".webp")
        search = " ".join([
            p["name"], p["slug"], c["nameAr"], c["nameEn"], c["labelAr"],
            c["labelEn"], synonyms[p["category"]], p["id"],
        ]).lower()
        data.append({
            "id": p["id"],
            "slug": p["slug"],
            "name": p["name"],
            "price": p["price"],
            "category": p["category"],
            "catAr": c["labelAr"],
            "catEn": c["labelEn"],
            "catNameAr": c["nameAr"],
            "catNameEn": c["nameEn"],
            "image": f"assets/products/{image}",
            "badge": p["badge"],
            "search": search,
        })
    payload = "window.PRODUCTS = " + json.dumps(data, ensure_ascii=False, indent=2) + ";\n"
    payload += "window.CATEGORIES = " + json.dumps(cats, ensure_ascii=False, indent=2) + ";\n"
    (SITE / "assets/js/products.js").write_text(payload, encoding="utf-8")


def build_manifest():
    manifest = {
        "name": "AMRIEKY — iCloud OFF",
        "short_name": "AMRIEKY",
        "description": "iCloud and carrier unlock for Apple devices.",
        "start_url": "./index.html",
        "display": "standalone",
        "background_color": "#08090B",
        "theme_color": "#08090B",
        "icons": [
            {"src": "./assets/brand/favicon.png", "sizes": "180x180", "type": "image/png"},
            {"src": "./assets/brand/favicon-64.png", "sizes": "64x64", "type": "image/png"},
        ],
    }
    (SITE / "manifest.webmanifest").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def build_sitemap():
    pages = [
        "index.html", "shop.html", "how-it-works.html", "pricing.html",
        "faq.html", "about.html", "contact.html", "blog.html",
        "privacy.html", "terms.html", "refund.html",
    ]
    urls = []
    for lang in ("ar", "en"):
        for page in pages:
            urls.append(absolute(page, lang))
        for p in PRODUCTS:
            urls.append(absolute(p["url"], lang))
        for post in POSTS:
            urls.append(absolute(f"guides/{post['slug']}.html", lang))
    today = date.today().isoformat()
    entries = "\n".join(
        f"  <url><loc>{u}</loc><lastmod>{today}</lastmod></url>" for u in urls
    )
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{entries}\n</urlset>\n"
    )
    (SITE / "sitemap.xml").write_text(xml, encoding="utf-8")
    robots = (
        "User-agent: *\n"
        "Allow: /\n"
        "Disallow: /cart.html\n"
        "Disallow: /checkout.html\n"
        "Disallow: /order-success.html\n"
        "Disallow: /en/cart.html\n"
        "Disallow: /en/checkout.html\n"
        "Disallow: /en/order-success.html\n\n"
        f"Sitemap: {SITE_URL}/sitemap.xml\n"
    )
    (SITE / "robots.txt").write_text(robots, encoding="utf-8")


def redirect_page(dest: str, title="Redirecting") -> str:
    return f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="robots" content="noindex,nofollow">
<meta http-equiv="refresh" content="0;url={dest}">
<link rel="canonical" href="{dest}">
<title>{title}</title>
<style>body{{background:#08090B;color:#F5F1E8;font-family:system-ui;display:grid;place-items:center;height:100vh;margin:0}}a{{color:#D8B878}}</style>
</head>
<body><p>{title}… <a href="{dest}">اضغط هنا</a></p><script>location.replace({json.dumps(dest)});</script></body>
</html>"""


def build_redirects():
    pairs = {
        "about-us.html": ("about.html", "Redirecting to About"),
        "contactus.html": ("contact.html", "Redirecting to Contact"),
        "contactus-thank-you.html": ("contact.html", "Redirecting"),
        "shop/index.html": ("../shop.html", "Redirecting to Shop"),
        "shop/page/2.html": ("../../shop.html", "Redirecting to Shop"),
        "shop/cart.html": ("../cart.html", "Redirecting to Cart"),
        "shop/checkout.html": ("../checkout.html", "Redirecting to Checkout"),
        "shop/address.html": ("../checkout.html", "Redirecting to Checkout"),
        "shop/confirm_order.html": ("../checkout.html", "Redirecting to Checkout"),
        "web/login.html": ("../shop.html", "Redirecting to Shop"),
        "blog/index.html": ("../blog.html", "Redirecting to Guides"),
        "blog/news-2/index.html": ("../../blog.html", "Redirecting to Guides"),
        "blog/our-blog-1/index.html": ("../../blog.html", "Redirecting to Guides"),
    }
    for path, (dest, title) in pairs.items():
        target = SITE / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(redirect_page(dest, title), encoding="utf-8")

    for p in PRODUCTS:
        if not p["legacy"]:
            continue
        target = SITE / "shop" / (p["legacy"] + ".html")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(
            redirect_page("../product/" + p["slug"] + ".html", "Redirecting to product"),
            encoding="utf-8",
        )

    lines = []
    lines += [
        "/about-us /about.html 301",
        "/contactus /contact.html 301",
        "/contactus-thank-you /contact.html 301",
        "/shop/cart /cart.html 301",
        "/shop/checkout /checkout.html 301",
        "/shop/address /checkout.html 301",
        "/shop/confirm_order /checkout.html 301",
        "/shop/page/2 /shop.html 301",
        "/web/login /shop.html 301",
        "/blog /blog.html 301",
        "/blog/news-2 /blog.html 301",
        "/blog/our-blog-1 /blog.html 301",
    ]
    for p in PRODUCTS:
        if p["legacy"]:
            lines.append(f"/shop/{p['legacy']} /product/{p['slug']}.html 301")
    (SITE / "_redirects").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    env = make_env()
    build_pages(env)
    build_products_js()
    build_manifest()
    build_sitemap()
    build_redirects()
    print("Built", len(list(SITE.rglob("*.html"))), "HTML files in", SITE)


if __name__ == "__main__":
    main()
