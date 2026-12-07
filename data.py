# -*- coding: utf-8 -*-
"""Content and catalogue for the AMRIEKY website rebuild."""

import re

BRAND = {
    "name": "AMRIEKY",
    "tagline": "ICLOUD OFF",
    "phone_display": "01202561266",
    "phone_tel": "+201202561266",
    "whatsapp": "201202561266",
    "email": "amrikey@gmail.com",
    "instagram": "https://www.instagram.com/amrikey.icloud/",
    "youtube": "https://www.youtube.com/@amrikeyiCloud",
    "tiktok": "https://www.tiktok.com/@amrkey1",
    "followers": "19,900+",
    "likes": "110,000+",
}

CATEGORIES = [
    {
        "key": "iphone",
        "name": {"ar": "iPhone", "en": "iPhone"},
        "label": {"ar": "فك iCloud", "en": "iCloud unlock"},
        "desc": {
            "ar": "من iPhone 5s لحد iPhone 17 Pro Max — فك قفل iCloud دائم، أونلاين بالكامل.",
            "en": "From iPhone 5s to iPhone 17 Pro Max — permanent iCloud unlock, fully online.",
        },
        "image": "43_detail",
        "stage": "cool",
        "icon": "phone",
    },
    {
        "key": "ipad",
        "name": {"ar": "iPad", "en": "iPad"},
        "label": {"ar": "فك iCloud", "en": "iCloud unlock"},
        "desc": {
            "ar": "كل موديلات iPad وiPad Pro، بما فيها الجيل الحادي عشر وiPad Pro.",
            "en": "Every iPad and iPad Pro model, including iPad 11th gen and iPad Pro.",
        },
        "image": "44_detail",
        "stage": "warm",
        "icon": "tablet",
    },
    {
        "key": "watch",
        "name": {"ar": "Apple Watch", "en": "Apple Watch"},
        "label": {"ar": "فك iCloud", "en": "iCloud unlock"},
        "desc": {
            "ar": "من Series 1 لحد Ultra — فك قفل iCloud لساعة Apple Watch.",
            "en": "From Series 1 to Ultra — iCloud unlock for Apple Watch.",
        },
        "image": "22_detail",
        "stage": "sage",
        "icon": "watch",
    },
    {
        "key": "network",
        "name": {"ar": "Network Unlock", "en": "Network unlock"},
        "label": {"ar": "فك قفل الشبكة", "en": "Carrier unlock"},
        "desc": {
            "ar": "افتك من قفل شبكات AT&T وT-Mobile وVerizon واستخدم أي شريحة SIM.",
            "en": "Free your phone from AT&T, T-Mobile, and Verizon — use any SIM.",
        },
        "image": "34",
        "stage": "dark",
        "icon": "signal",
    },
    {
        "key": "tools",
        "name": {"ar": "أدوات الفنيين", "en": "Pro tools"},
        "label": {"ar": "أدوات وتفعيل", "en": "Tools & activation"},
        "desc": {
            "ar": "أدوات تفعيل احترافية للفنيين — iRemoval Pro وHFZ وiEZPro.",
            "en": "Professional activation tools for technicians — iRemoval Pro, HFZ, and iEZPro.",
        },
        "image": "38_detail",
        "stage": "violet",
        "icon": "tool",
    },
]

# The catalogue intentionally mirrors the products and EGP prices on the
# existing store. Product images are the client's own assets.
_RAW = [
    # id, slug, category, display name (ar/en share model names), price, source image
    ("30", "iphone-5s-se-icloud-unlock", "iphone", "iPhone 5s / 5 / SE", 130, "30"),
    ("29", "iphone-4-icloud-unlock", "iphone", "iPhone 4", 200, "29"),
    ("2", "iphone-6-6s-plus-icloud-unlock", "iphone", "iPhone 6 / 6s Plus", 250, "2"),
    ("3", "iphone-7-7-plus-icloud-unlock", "iphone", "iPhone 7 / 7 Plus", 375, "3"),
    ("4", "iphone-8-8-plus-icloud-unlock", "iphone", "iPhone 8 / 8 Plus", 450, "4"),
    ("5", "iphone-x-icloud-unlock", "iphone", "iPhone X", 550, "5"),
    ("6", "iphone-xs-xs-max-icloud-unlock", "iphone", "iPhone XS / XS Max", 950, "6"),
    ("7", "iphone-xr-icloud-unlock", "iphone", "iPhone XR", 1100, "7"),
    ("8", "iphone-11-icloud-unlock", "iphone", "iPhone 11", 1300, "8"),
    ("9", "iphone-11-pro-max-icloud-unlock", "iphone", "iPhone 11 Pro / 11 Pro Max", 1450, "9"),
    ("10", "iphone-12-12-mini-icloud-unlock", "iphone", "iPhone 12 / 12 mini", 1650, "10"),
    ("11", "iphone-12-pro-max-icloud-unlock", "iphone", "iPhone 12 Pro / 12 Pro Max", 1850, "11"),
    ("12", "iphone-13-13-mini-icloud-unlock", "iphone", "iPhone 13 / 13 mini", 2150, "12"),
    ("13", "iphone-13-pro-max-icloud-unlock", "iphone", "iPhone 13 Pro / 13 Pro Max", 2350, "13"),
    ("14", "iphone-14-icloud-unlock", "iphone", "iPhone 14", 2600, "14"),
    ("15", "iphone-14-pro-max-icloud-unlock", "iphone", "iPhone 14 Pro / 14 Pro Max", 2850, "15"),
    ("16", "iphone-15-icloud-unlock", "iphone", "iPhone 15", 3200, "16"),
    ("17", "iphone-15-pro-max-icloud-unlock", "iphone", "iPhone 15 Pro / 15 Pro Max", 3600, "17"),
    ("28", "iphone-16-icloud-unlock", "iphone", "iPhone 16", 3499, "28"),
    ("37", "iphone-16e-icloud-unlock", "iphone", "iPhone 16e", 4000, "37"),
    ("27", "iphone-16-pro-max-icloud-unlock", "iphone", "iPhone 16 Pro / 16 Pro Max", 4500, "27"),
    ("41", "iphone-17-icloud-unlock", "iphone", "iPhone 17", 4100, "41"),
    ("42", "iphone-17-air-icloud-unlock", "iphone", "iPhone 17 Air", 4800, "42"),
    ("43", "iphone-17-pro-max-icloud-unlock", "iphone", "iPhone 17 Pro / 17 Pro Max", 5000, "43"),
    ("31", "ipad-1-2-3-icloud-unlock", "ipad", "iPad 1 / 2 / 3", 150, "31"),
    ("32", "ipad-4-5-6-icloud-unlock", "ipad", "iPad 4 / 5 / 6", 500, "32"),
    ("33", "ipad-11th-gen-icloud-unlock", "ipad", "iPad 11th gen", 2200, "33"),
    ("44", "ipad-pro-icloud-unlock", "ipad", "iPad Pro", 1850, "44"),
    ("18", "apple-watch-series-1-2-3-icloud-unlock", "watch", "Apple Watch Series 1 / 2 / 3", 600, "18"),
    ("19", "apple-watch-series-4-5-icloud-unlock", "watch", "Apple Watch Series 4 / 5", 850, "19"),
    ("20", "apple-watch-series-6-7-icloud-unlock", "watch", "Apple Watch Series 6 / 7", 1250, "20"),
    ("21", "apple-watch-series-8-9-icloud-unlock", "watch", "Apple Watch Series 8 / 9", 1850, "21"),
    ("22", "apple-watch-ultra-icloud-unlock", "watch", "Apple Watch Ultra", 2150, "22"),
    ("34", "unlock-at-t-network", "network", "AT&T", 700, "34"),
    ("35", "unlock-t-mobile-network", "network", "T-Mobile", 700, "35"),
    ("36", "unlock-verizon-network", "network", "Verizon", 700, "36"),
    ("38", "iremoval-pro-bypass", "tools", "iRemoval Pro — Bypass", 500, "38"),
    ("40", "hfz-activator-a12", "tools", "HFZ Activator A12+", 500, "40"),
    ("39", "iezpro-open-menu-off", "tools", "iEZPro — Open Menu OFF", 500, "39"),
]

# Hand-picked merchandising order and badges.
RANK = {
    "43": 1, "27": 2, "17": 3, "12": 4, "44": 5, "22": 6,
    "8": 7, "14": 8, "34": 9, "38": 10, "41": 11, "16": 12,
}
BADGES = {
    "43": "hot", "27": "hot", "17": "popular", "12": "popular",
    "8": "popular", "41": "new", "42": "new", "37": "new", "22": "hot",
    "38": "pro", "40": "pro", "39": "pro",
}

LEGACY = {
    "30": "iphone-5s-5-se-30", "31": "icloud-ipad-1-2-3-gen-31",
    "29": "icloud-iphone-4-4-29", "2": "icloud-off-iphone-6-6s-plus-2",
    "3": "icloud-off-iphone-7-7-plus-3", "4": "icloud-off-iphone-8-8-plus-4",
    "40": "hfz-activator-a12-iphone-ipad-40", "32": "icloud-ipad-4-5-6-32",
    "38": "iremoval-pro-bypass-windows-mac-38", "39": "iezpro-open-menu-off-39",
    "5": "icloud-off-iphone-x-5", "18": "icloud-off-s1-s2-s3-18",
    "35": "unlock-t-mobile-network-35", "36": "unlock-verizon-network-36",
    "34": "unlock-at-t-network-34", "19": "icloud-off-s4-s5-19",
    "6": "icloud-off-iphone-xs-xs-max-6", "7": "icloud-off-iphone-xr-7",
    "20": "icloud-off-s6-s7-20", "8": "icloud-off-iphone-11-8",
    "9": "icloud-off-iphone-11-pro-11-pro-max-9",
    "10": "icloud-off-iphone-12-12-mini-10",
    "44": "icloud-off-ipad-pro-44", "21": "icloud-off-s8-s9-21",
    "11": "icloud-off-iphone-12-pro-12-pro-max-11",
    "22": "icloud-off-ultra-22", "12": "icloud-off-iphone-13-13-mini-12",
    "33": "icloud-ipad-11-gen-33", "13": "icloud-off-iphone-13-pro-13-pro-max-13",
    "14": "icloud-off-iphone-14-14", "15": "icloud-off-iphone-14-pro-14-pro-max-15",
    "16": "icloud-off-iphone-15-16", "28": "icloud-off-iphone-16-28",
    "17": "icloud-off-iphone-15-pro-15-pro-max-17",
    "37": "icloud-off-iphone-16e-37", "41": "icloud-off-iphone-17-41",
    "27": "icloud-off-iphone-16-pro-16-pro-max-27",
    "42": "icloud-off-iphone-17-air-42",
    "43": "icloud-off-iphone-17-pro-17-pro-max-43",
}

PRODUCTS = []
for pid, slug, cat, name, price, img in _RAW:
    PRODUCTS.append({
        "id": pid,
        "slug": slug,
        "category": cat,
        "name": name,
        "price": price,
        "image": img,
        "rank": RANK.get(pid, 50),
        "badge": BADGES.get(pid),
        "legacy": LEGACY.get(pid, ""),
        "url": f"product/{slug}.html",
    })

# Natural catalogue order: devices by model generation, then name.
# Keeps iPhone generations chronological (4, 5s, 6, …, X, XS, XR, 11 … 17)
# and puts each Pro / Pro Max / mini / e / Air variant next to its base model.
_CATEGORY_ORDER = {c["key"]: i for i, c in enumerate(CATEGORIES)}


def _device_sort_key(product):
    cat = product["category"]
    name = product["name"]
    cat_rank = _CATEGORY_ORDER.get(cat, 99)
    lower = name.lower()

    if cat == "iphone":
        if name == "iPhone X":
            return (cat_rank, 9, 0, name)
        if name.startswith("iPhone XS"):
            return (cat_rank, 10, 0, name)
        if name.startswith("iPhone XR"):
            return (cat_rank, 11, 0, name)
        match = re.match(r"iPhone\s+(\d+)([a-zA-Z]*)", name)
        if match:
            generation = int(match.group(1))
            # X, XS and XR occupy the 9–11 slots above.
            family = generation + 1 if generation >= 11 else generation
            if " pro" in lower:
                variant = 2
            elif lower.endswith("e") or " air" in lower:
                variant = 1
            else:
                variant = 0
            return (cat_rank, family, variant, name)

    if cat == "ipad":
        match = re.match(r"iPad\s+(\d+)", name)
        if match:
            return (cat_rank, int(match.group(1)), 0, name)
        if "11th" in lower:
            return (cat_rank, 11, 0, name)
        if "pro" in lower:
            return (cat_rank, 99, 0, name)

    if cat == "watch":
        match = re.search(r"Series\s+(\d+)", name)
        if match:
            return (cat_rank, int(match.group(1)), 0, name)
        if "ultra" in lower:
            return (cat_rank, 99, 0, name)

    return (cat_rank, 0, 0, lower)


PRODUCTS.sort(key=_device_sort_key)
for _order, _product in enumerate(PRODUCTS, start=1):
    _product["order"] = _order

PRODUCT_INDEX = {p["id"]: p for p in PRODUCTS}
CATEGORY_INDEX = {c["key"]: c for c in CATEGORIES}

# Product copy by category. {model} and {network} are filled by the builder.
CATEGORY_COPY = {
    "iphone": {
        "title": {
            "ar": "فك قفل iCloud لـ {model}",
            "en": "iCloud unlock for {model}",
        },
        "short": {
            "ar": "فك قفل iCloud دائم لجهاز {model}، أونلاين بالكامل وبدون إرسال الجهاز.",
            "en": "Permanent iCloud unlock for {model}, fully online with no shipping.",
        },
        "description": {
            "ar": "خدمة فك قفل iCloud لجهاز {model} بتتم أونلاين بالكامل، من غير ما تبعت الجهاز. بنشتغل على فك القفل بشكل دائم، والخدمة بتشمل متابعة معاك لحد ما تتأكد إن الجهاز فتح. المدة المتوقعة من 1 لـ 72 ساعة، ومعاك ضمان استرداد 7 أيام وفق الشروط. بنطلبش Apple ID أو كلمة السر — فقط بيانات الجهاز وإثبات الملكية.",
            "en": "A complete iCloud unlock for {model}, handled online — no shipping required. The unlock is permanent, and our team follows up with you until the device is confirmed unlocked. Typical turnaround is 1–72 hours, with a 7-day money-back guarantee under our terms. We never ask for your Apple ID or password — only device details and proof of ownership.",
        },
        "features": {
            "ar": ["فك دائم", "أونلاين 100%", "خلال 1–72 ساعة", "ضمان 7 أيام"],
            "en": ["Permanent unlock", "100% online", "1–72 hours", "7-day guarantee"],
        },
        "requirements": {
            "ar": ["الرقم التسلسلي أو IMEI", "إثبات ملكية الجهاز", "الجهاز غير مدرج كمسروق", "اتصال بالإنترنت لتنفيذ الخدمة"],
            "en": ["Serial number or IMEI", "Proof of device ownership", "Device is not reported stolen", "Internet connection for the service"],
        },
    },
    "ipad": {
        "title": {
            "ar": "فك قفل iCloud لـ {model}",
            "en": "iCloud unlock for {model}",
        },
        "short": {
            "ar": "فك قفل iCloud دائم لـ {model}، أونلاين بالكامل وبدون إرسال الجهاز.",
            "en": "Permanent iCloud unlock for {model}, fully online with no shipping.",
        },
        "description": {
            "ar": "خدمة فك قفل iCloud لـ {model} بتتم أونلاين بالكامل، من غير إرسال الجهاز. بنراجع بيانات الجهاز الأول، وبعدها بننفذ الفك بشكل دائم مع متابعة لحد التأكيد. المدة من 1 لـ 72 ساعة، مع ضمان استرداد 7 أيام وفق الشروط. مطلوب إثبات ملكية الجهاز، وما بنطلبش Apple ID أو كلمة السر.",
            "en": "A complete iCloud unlock for {model}, handled online — no shipping required. We verify the device details first, then complete a permanent unlock with follow-up until confirmation. Turnaround is 1–72 hours, with a 7-day money-back guarantee under our terms. Proof of ownership is required; we never ask for your Apple ID or password.",
        },
        "features": {
            "ar": ["فك دائم", "أونلاين 100%", "خلال 1–72 ساعة", "ضمان 7 أيام"],
            "en": ["Permanent unlock", "100% online", "1–72 hours", "7-day guarantee"],
        },
        "requirements": {
            "ar": ["الرقم التسلسلي أو IMEI", "إثبات ملكية الجهاز", "الجهاز غير مدرج كمسروق", "اتصال بالإنترنت لتنفيذ الخدمة"],
            "en": ["Serial number or IMEI", "Proof of device ownership", "Device is not reported stolen", "Internet connection for the service"],
        },
    },
    "watch": {
        "title": {
            "ar": "فك قفل iCloud لـ {model}",
            "en": "iCloud unlock for {model}",
        },
        "short": {
            "ar": "فك قفل iCloud لساعة {model}، أونلاين بالكامل وبدون إرسال الساعة.",
            "en": "iCloud unlock for {model}, fully online with no shipping.",
        },
        "description": {
            "ar": "خدمة فك قفل iCloud لساعة {model} بتتم أونلاين بالكامل، من غير إرسال الساعة. بنشتغل على فك القفل بشكل دائم مع متابعة لحد التأكيد. المدة من 1 لـ 72 ساعة، مع ضمان استرداد 7 أيام وفق الشروط. بنطلبش Apple ID أو كلمة السر، وبنحتاج إثبات ملكية الساعة.",
            "en": "A complete iCloud unlock for {model}, handled online — no shipping required. The unlock is permanent and includes follow-up until confirmation. Turnaround is 1–72 hours, with a 7-day money-back guarantee under our terms. We never ask for your Apple ID or password, and proof of ownership is required.",
        },
        "features": {
            "ar": ["فك دائم", "أونلاين 100%", "خلال 1–72 ساعة", "ضمان 7 أيام"],
            "en": ["Permanent unlock", "100% online", "1–72 hours", "7-day guarantee"],
        },
        "requirements": {
            "ar": ["الرقم التسلسلي أو IMEI", "إثبات ملكية الساعة", "الساعة غير مدرجة كمسروقة", "اتصال بالإنترنت لتنفيذ الخدمة"],
            "en": ["Serial number or IMEI", "Proof of watch ownership", "Watch is not reported stolen", "Internet connection for the service"],
        },
    },
    "network": {
        "title": {
            "ar": "فك قفل شبكة {model}",
            "en": "{model} network unlock",
        },
        "short": {
            "ar": "فك قفل شبكة {model} واستخدم أي شريحة SIM — أونلاين وبدون تغيير IMEI.",
            "en": "Unlock your {model} carrier lock and use any SIM — online, with no IMEI change.",
        },
        "description": {
            "ar": "خدمة فك قفل شبكة {model} بتخلي جهازك يقبل أي شريحة SIM مدعومة، من غير تغيير IMEI. الخدمة أونلاين بالكامل وبتتم خلال 1–72 ساعة، مع ضمان استرداد 7 أيام وفق الشروط. بنحتاج IMEI الجهاز والشبكة الحالية وإثبات الملكية. بنراجع التوافق قبل بدء التنفيذ.",
            "en": "A {model} carrier unlock that lets your device accept any supported SIM, with no IMEI change. The service is fully online and completed within 1–72 hours, backed by a 7-day money-back guarantee under our terms. We need the IMEI, current carrier, and proof of ownership. Compatibility is checked before we start.",
        },
        "features": {
            "ar": ["يفتح كل الشبكات", "بدون تغيير IMEI", "أونلاين 100%", "ضمان 7 أيام"],
            "en": ["Works with any carrier", "No IMEI change", "100% online", "7-day guarantee"],
        },
        "requirements": {
            "ar": ["IMEI الجهاز", "الشبكة الحالية", "إثبات ملكية الجهاز", "عدم وجود قفل iCloud"],
            "en": ["Device IMEI", "Current carrier", "Proof of device ownership", "No active iCloud lock"],
        },
    },
    "tools": {
        "title": {
            "ar": "{model}",
            "en": "{model}",
        },
        "short": {
            "ar": "أداة رقمية احترافية للفنيين — تنزيل فوري ودعم فني.",
            "en": "A professional digital tool for technicians — instant delivery and expert support.",
        },
        "description": {
            "ar": "أداة {model} نسخة رقمية مخصصة للفنيين والمتخصصين. بتشتغل على الأجهزة المملوكة فقط، وبتشمل تنزيل فوري بعد تأكيد الطلب ودعم فني للإعداد. راجع قائمة التوافق قبل الشراء، والأداة غير قابلة للاسترداد بعد تفعيل الترخيص وفق سياسة الاسترداد.",
            "en": "The {model} digital edition is built for technicians and professionals. It is intended for owned devices only and includes instant delivery after order confirmation plus setup support. Check the compatibility list before purchase; digital licences are non-refundable once activated under our refund policy.",
        },
        "features": {
            "ar": ["تنزيل فوري", "دعم فني", "ترخيص رقمي", "ضمان 7 أيام"],
            "en": ["Instant delivery", "Expert support", "Digital licence", "7-day guarantee"],
        },
        "requirements": {
            "ar": ["كمبيوتر Windows أو Mac", "كابل بيانات", "جهاز مدعوم", "بريد إلكتروني لاستلام الترخيص"],
            "en": ["Windows or Mac computer", "Data cable", "Supported device", "Email address for the licence"],
        },
    },
}

FAQ = [
    {
        "q": {"ar": "هل فك قفل iCloud دائم؟", "en": "Is the iCloud unlock permanent?"},
        "a": {
            "ar": "الخدمة المقدمة دائمة على الجهاز، وبتفضل شغالة بعد التحديث وإعادة التهيئة. فريقنا بيأكد نوع الخدمة والتفاصيل قبل بدء التنفيذ.",
            "en": "The unlock is permanent on the device and remains in place after updates and resets. Our team confirms the exact service and details before we begin.",
        },
    },
    {
        "q": {"ar": "هل لازم أبعت الجهاز؟", "en": "Do I need to ship my device?"},
        "a": {
            "ar": "لا. الخدمة أونلاين بالكامل، وكل التعامل بيتم عبر واتساب — من تأكيد الطلب لحد استلام تأكيد الفك.",
            "en": "No. The service is fully online and handled over WhatsApp — from order confirmation to receiving your unlock confirmation.",
        },
    },
    {
        "q": {"ar": "مدة التنفيذ قد إيه؟", "en": "How long does it take?"},
        "a": {
            "ar": "من 1 لـ 72 ساعة حسب الموديل ونوع الخدمة. بنبلغك بالتحديثات أول بأول، ولو في أي تأخير بيتم توضيح السبب.",
            "en": "Between 1 and 72 hours depending on the model and service. We keep you updated and explain any delay.",
        },
    },
    {
        "q": {"ar": "هل الخدمة آمنة؟", "en": "Is the service safe?"},
        "a": {
            "ar": "بنطلبش Apple ID أو كلمة السر. بنحتاج بيانات الجهاز وإثبات الملكية فقط، وبنتبع خطوات واضحة وموثقة.",
            "en": "We never ask for your Apple ID or password. We only need device details and proof of ownership, and we follow clear, documented steps.",
        },
    },
    {
        "q": {"ar": "إيه إثبات الملكية المطلوب؟", "en": "What proof of ownership do you need?"},
        "a": {
            "ar": "فاتورة الشراء، علبة الجهاز، أو صورة من إعدادات الجهاز/حساب iCloud — حسب الحالة. بنراجع الإثبات قبل بدء التنفيذ.",
            "en": "A purchase invoice, the device box, or a photo of the device settings/iCloud account — depending on the case. We review proof before starting.",
        },
    },
    {
        "q": {"ar": "هل بتشتغلوا على أجهزة مسروقة؟", "en": "Do you unlock stolen devices?"},
        "a": {
            "ar": "لا. بنخدم الأجهزة المملوكة لأصحابها فقط، وبنرفض أي طلب مش واضح فيه إثبات الملكية.",
            "en": "No. We only serve devices owned by the customer and refuse any request without clear proof of ownership.",
        },
    },
    {
        "q": {"ar": "هل فك الشبكة بيفتح أي شريحة؟", "en": "Will a carrier unlock accept any SIM?"},
        "a": {
            "ar": "بعد فك قفل الشبكة، الجهاز بيقبل شرائح الشبكات المدعومة. بنراجع التوافق مع موديل الجهاز والشبكة قبل الطلب.",
            "en": "After a carrier unlock, the device accepts supported network SIMs. We check compatibility with your model and carrier before ordering.",
        },
    },
    {
        "q": {"ar": "طرق الدفع المتاحة إيه؟", "en": "Which payment methods are available?"},
        "a": {
            "ar": "إنستاباي، فودافون كاش، أو تحويل بنكي. بيانات الدفع والتأكيد بيتم إرسالها عبر واتساب بعد تسجيل الطلب.",
            "en": "InstaPay, Vodafone Cash, or bank transfer. Payment details and confirmation are sent over WhatsApp after you place your order.",
        },
    },
    {
        "q": {"ar": "لو الخدمة ما اشتغلتش؟", "en": "What if the service does not work?"},
        "a": {
            "ar": "بنراجع الحالة الأول. لو المشكلة من عندنا وما قدرناش ننفذ، بنرجع المبلغ وفق سياسة الاسترداد خلال 7 أيام.",
            "en": "We review the case first. If the issue is on our side and we cannot complete the service, we refund you under our 7-day refund policy.",
        },
    },
    {
        "q": {"ar": "هل AMRIEKY تابعة لشركة Apple؟", "en": "Is AMRIEKY affiliated with Apple?"},
        "a": {
            "ar": "لا. AMRIEKY خدمة مستقلة وغير تابعة لشركة Apple Inc. أو أي من شركاتها. أسماء المنتجات trademarks لأصحابها.",
            "en": "No. AMRIEKY is an independent service and is not affiliated with Apple Inc. or its subsidiaries. Product names are trademarks of their owners.",
        },
    },
]

# Blog / guides. Bodies are trusted HTML.
POSTS = [
    {
        "slug": "how-to-know-icloud-locked",
        "date": "2026-11-28",
        "read": 5,
        "category": {"ar": "دليل", "en": "Guide"},
        "title": {
            "ar": "إزاي تعرف إن جهازك مقفول بـ iCloud؟ 5 علامات",
            "en": "How to tell if your device is iCloud locked: 5 signs",
        },
        "excerpt": {
            "ar": "شاشة Activation Lock، رسالة Apple ID، أو جهاز بيرجع لشاشة القفل بعد التهيئة؟ دي العلامات اللي لازم تعرفها قبل أي طلب.",
            "en": "Activation Lock screen, a persistent Apple ID prompt, or a device that returns to the lock screen after a reset? Here are the signs to know before ordering.",
        },
        "image": "43_detail",
        "body": {
            "ar": """
<p class="lead">قفل iCloud أو Activation Lock هو طبقة حماية بتربط جهاز Apple بحساب iCloud صاحبه. لما الجهاز يتقفل، مش بينفع تستخدمه بشكل كامل حتى بعد إعادة التهيئة. قبل أي خدمة فك قفل، محتاج تتأكد إن المشكلة فعلًا iCloud مش مشكلة تانية.</p>
<h2>1. شاشة Activation Lock بعد التهيئة</h2>
<p>لو الجهاز رجع لشاشة بتطلب Apple ID وكلمة السر بعد ما عملت Reset، دي أقوى علامة على وجود Activation Lock. الشاشة غالبًا بتظهر عليها عبارة Activation Lock أو Find My iPhone.</p>
<h2>2. رسالة “This iPhone is linked to an Apple ID”</h2>
<p>بعض الأجهزة بتظهر فيها رسالة إن الجهاز مرتبط بحساب Apple ID أثناء الإعداد. الرسالة دي معناها إن القفل لسه مفعّل، حتى لو الجهاز بيفتح للشاشة الرئيسية.</p>
<h2>3. الجهاز بيرجع لشاشة القفل بعد إعادة التشغيل</h2>
<p>لو كل مرة تعمل فيها Restart أو Update بيرجع يطلب بيانات الحساب، فده مؤشر واضح. التحديث مش بيفك القفل، وأحيانًا بيخلي المطالبة تظهر بشكل أوضح.</p>
<h2>4. مفيش وصول كامل لإعدادات Apple ID</h2>
<p>لما تحاول تسجل دخول بحساب جديد أو تشيل الحساب القديم وتلاقي خيارات مقفولة أو رسائل خطأ متكررة، فغالبًا فيه قفل مرتبط بالجهاز.</p>
<h2>5. الجهاز اشتريته مستعمل ومفيش فاتورة</h2>
<p>لو اشتريت جهاز مستعمل ومش متأكد من حالة iCloud، الأفضل تتأكد من الرقم التسلسلي وبيانات البائع قبل الدفع. إثبات الملكية مهم جدًا لأي خدمة فك قفل.</p>
<h2>إيه الخطوة الجاية؟</h2>
<p>لو لقيت واحدة أو أكثر من العلامات دي، ابعتلنا موديل الجهاز والرقم التسلسلي على واتساب. فريق AMRIEKY هيراجع الحالة ويقولك نوع الخدمة المناسب والسعر والمدة قبل ما تدفع أي حاجة.</p>
<p class="note">مهم: بنخدم الأجهزة المملوكة لأصحابها فقط. مبنشتغلش على أجهزة مسروقة أو مجهولة المصدر.</p>
""",
            "en": """
<p class="lead">iCloud Lock, or Activation Lock, ties an Apple device to its owner's iCloud account. Once active, the device cannot be fully used even after a reset. Before ordering any unlock, confirm the issue is really iCloud and not something else.</p>
<h2>1. Activation Lock appears after a reset</h2>
<p>If the device returns to a screen asking for an Apple ID and password after a reset, that is the strongest sign of Activation Lock. The screen often mentions Activation Lock or Find My iPhone.</p>
<h2>2. “This iPhone is linked to an Apple ID”</h2>
<p>Some devices show a message that the device is linked to an Apple ID during setup. That means the lock is still active, even if the device reaches the Home Screen.</p>
<h2>3. The lock returns after every restart</h2>
<p>If a restart or update brings back the account prompt, that is a clear indicator. Updates do not remove the lock, and they often make the prompt more visible.</p>
<h2>4. Apple ID settings are restricted</h2>
<p>If you cannot sign in with a new account or remove the old one because options are greyed out or errors keep appearing, the device is likely locked.</p>
<h2>5. You bought it second-hand without an invoice</h2>
<p>If you bought a used device and are unsure about iCloud status, verify the serial number and the seller's details before paying. Proof of ownership matters for any unlock service.</p>
<h2>What next?</h2>
<p>If you recognise one or more signs, send us the model and serial number on WhatsApp. The AMRIEKY team will review the case and confirm the right service, price, and timeline before you pay.</p>
<p class="note">Important: we only serve devices owned by our customers. We do not work on stolen or unverified devices.</p>
""",
        },
    },
    {
        "slug": "icloud-unlock-vs-carrier-unlock",
        "date": "2026-11-20",
        "read": 4,
        "category": {"ar": "شرح", "en": "Explainer"},
        "title": {
            "ar": "الفرق بين فك iCloud وفك قفل الشبكة",
            "en": "iCloud unlock vs. carrier unlock: what is the difference?",
        },
        "excerpt": {
            "ar": "الاتنين بيتقال عليهم “فك قفل”، لكن كل واحد بيحل مشكلة مختلفة تمامًا. اعرف الفرق قبل ما تطلب الخدمة.",
            "en": "Both are called “unlocking”, but they solve completely different problems. Know the difference before ordering.",
        },
        "image": "34",
        "body": {
            "ar": """
<p class="lead">كتير من العملاء بيخلطوا بين فك قفل iCloud وفك قفل الشبكة. الاتنين خدمات مختلفة، وكل واحدة ليها متطلبات وسعر ومدة تنفيذ مختلفة.</p>
<h2>فك قفل iCloud</h2>
<p>ده بيفك Activation Lock المرتبط بحساب iCloud. المشكلة هنا إن الجهاز مش قادر يكمل الإعداد أو استخدام حساب جديد بسبب قفل الحساب القديم. الخدمة بتحتاج بيانات الجهاز وإثبات ملكية، وبتتم أونلاين.</p>
<h2>فك قفل الشبكة (Carrier Unlock)</h2>
<p>ده بيفك ارتباط الجهاز بشبكة اتصال معينة زي AT&T أو T-Mobile أو Verizon. الجهاز بيكون شغال عادي، لكنه مش بيقبل شرائح شبكات تانية. بعد الفك، بيقبل أي شريحة SIM مدعومة، من غير تغيير IMEI.</p>
<h2>إزاي تعرف إنت محتاج أنهي خدمة؟</h2>
<ul>
<li>لو الجهاز واقف على شاشة Apple ID أو Activation Lock → محتاج فك iCloud.</li>
<li>لو الجهاز بيفتح عادي لكن شريحة شبكة تانية مش شغالة → محتاج فك قفل الشبكة.</li>
<li>لو الاتنين موجودين → بنراجع الحالة وبنحدد ترتيب الخطوات المناسب.</li>
</ul>
<h2>هل ممكن أحتاج الاتنين؟</h2>
<p>أحيانًا آه. جهاز مستورد ممكن يكون مقفول iCloud وفي نفس الوقت مقفول على شبكة. في الحالة دي بنبدأ بفك iCloud لأنه شرط أساسي، وبعدها بنراجع قفل الشبكة.</p>
<h2>الخلاصة</h2>
<p>قبل الطلب، ابعتلنا صورة من شاشة الجهاز أو رسالة الخطأ والرقم التسلسلي. التشخيص الصح بيوفر وقت وفلوس، وبيضمن إن الخدمة المنفذة هي اللي جهازك محتاجها فعلًا.</p>
""",
            "en": """
<p class="lead">Many customers confuse iCloud unlock with carrier unlock. They are different services, with different requirements, prices, and timelines.</p>
<h2>iCloud unlock</h2>
<p>This removes the Activation Lock tied to an iCloud account. The device cannot finish setup or use a new account because of the old account lock. The service requires device details and proof of ownership and is handled online.</p>
<h2>Carrier unlock</h2>
<p>This removes the device's tie to a carrier such as AT&T, T-Mobile, or Verizon. The phone works normally but rejects SIMs from other carriers. After unlocking, it accepts any supported SIM with no IMEI change.</p>
<h2>Which service do you need?</h2>
<ul>
<li>Stuck on an Apple ID or Activation Lock screen → iCloud unlock.</li>
<li>Phone works, but another carrier's SIM does not → carrier unlock.</li>
<li>Both issues → we review the case and define the right order.</li>
</ul>
<h2>Can you need both?</h2>
<p>Sometimes. An imported device may be iCloud locked and carrier locked at the same time. In that case we start with iCloud unlock because it is the prerequisite, then review the carrier lock.</p>
<h2>Bottom line</h2>
<p>Before ordering, send us a photo of the screen or error message and the serial number. The right diagnosis saves time and money and ensures the service actually matches your device.</p>
""",
        },
    },
    {
        "slug": "prepare-before-unlock",
        "date": "2026-11-12",
        "read": 3,
        "category": {"ar": "قائمة", "en": "Checklist"},
        "title": {
            "ar": "قبل ما تطلب فك القفل: 5 حاجات جهّزها",
            "en": "Before you order an unlock: 5 things to prepare",
        },
        "excerpt": {
            "ar": "خمس خطوات بسيطة بتخلي الطلب أسرع وأسهل، وبتحميك من أي مفاجآت أثناء التنفيذ.",
            "en": "Five simple steps that make your order faster and smoother, and protect you from surprises during the process.",
        },
        "image": "42_detail",
        "body": {
            "ar": """
<p class="lead">التحضير الصح قبل الطلب بيوفر وقت كبير. دي قائمة مختصرة بالأساسيات اللي محتاجها فريقنا عشان يبدأ من أول مرة.</p>
<h2>1. الرقم التسلسلي أو IMEI</h2>
<p>هتلاقي الرقم التسلسلي في Settings → General → About، أو على علبة الجهاز. الـ IMEI موجود في نفس المكان، وأحيانًا على الشريحة أو العلبة. صور الرقم بوضوح.</p>
<h2>2. إثبات الملكية</h2>
<p>فاتورة الشراء، علبة الجهاز، أو صورة من إعدادات الجهاز. لو الجهاز مستعمل، ممكن يكون عندك محادثة الشراء أو إيصال. إثبات الملكية شرط أساسي.</p>
<h2>3. حالة الجهاز</h2>
<p>وضح هل الجهاز بيفتح عادي، واقف على شاشة Activation Lock، أو بيعمل Restart. اذكر أي مشاكل تانية زي شاشة مكسورة أو بطارية.</p>
<h2>4. الشبكة الحالية</h2>
<p>لو المطلوب فك قفل شبكة، اكتب اسم الشبكة (AT&T / T-Mobile / Verizon) وهل الجهاز بيقرأ الشريحة ولا لأ.</p>
<h2>5. طريقة التواصل والدفع</h2>
<p>حدد رقم واتساب شغال، واختار طريقة الدفع المناسبة. بيانات الدفع بتتأكد معاك قبل بدء التنفيذ، ومفيش أي رسوم مخفية.</p>
<h2>جاهز تبدأ؟</h2>
<p>ابعت البيانات على واتساب أو اطلب من المتجر مباشرة. فريقنا هيراجع الحالة ويأكد السعر والمدة قبل التنفيذ.</p>
""",
            "en": """
<p class="lead">Good preparation saves time. Here is a short checklist of what our team needs to start on the first attempt.</p>
<h2>1. Serial number or IMEI</h2>
<p>Find the serial number in Settings → General → About, or on the box. The IMEI is in the same place and sometimes on the SIM tray or box. Send clear photos.</p>
<h2>2. Proof of ownership</h2>
<p>A purchase invoice, the device box, or a photo of the device settings. For a used device, a purchase conversation or receipt can help. Proof of ownership is mandatory.</p>
<h2>3. Device condition</h2>
<p>Explain whether the device boots normally, is stuck on Activation Lock, or keeps restarting. Mention any other issues such as a broken screen or battery.</p>
<h2>4. Current carrier</h2>
<p>If you need a carrier unlock, include the carrier name (AT&T, T-Mobile, Verizon) and whether the SIM is recognised.</p>
<h2>5. Contact and payment</h2>
<p>Provide a working WhatsApp number and choose a payment method. Payment details are confirmed before we start, with no hidden fees.</p>
<h2>Ready to begin?</h2>
<p>Send the details on WhatsApp or order directly from the shop. Our team will confirm the price and timeline before starting.</p>
""",
        },
    },
]

POLICIES = {
    "privacy": {
        "title": {"ar": "سياسة الخصوصية", "en": "Privacy policy"},
        "intro": {
            "ar": "خصوصيتك مهمة عندنا. الصفحة دي بتوضح إيه البيانات اللي بنجمعها، وليه، وإزاي بنحافظ عليها.",
            "en": "Your privacy matters. This page explains what data we collect, why, and how we protect it.",
        },
        "updated": "2026-12-01",
        "sections": [
            {
                "h": {"ar": "البيانات التي نجمعها", "en": "Data we collect"},
                "p": {
                    "ar": "بنجمع البيانات اللي بتقدمها لنا عند الطلب أو التواصل: الاسم، رقم الهاتف/واتساب، البريد الإلكتروني (اختياري)، بيانات الجهاز (الموديل، الرقم التسلسلي أو IMEI)، تفاصيل الطلب، وأي رسائل أو مرفقات تشاركها معنا.",
                    "en": "We collect the information you provide when ordering or contacting us: name, phone/WhatsApp number, email (optional), device details (model, serial number or IMEI), order details, and any messages or attachments you share.",
                },
            },
            {
                "h": {"ar": "كيف نستخدم البيانات", "en": "How we use data"},
                "p": {
                    "ar": "بنستخدم بياناتك لتنفيذ الطلب، التحقق من ملكية الجهاز، التواصل معاك بخصوص الحالة، إرسال تأكيد الخدمة، وتحسين جودة الدعم. مبنستخدمش بياناتك في تسويق غير موافق عليه.",
                    "en": "We use your data to fulfil the order, verify device ownership, communicate about the case, send service confirmation, and improve support quality. We do not use your data for unsolicited marketing.",
                },
            },
            {
                "h": {"ar": "مشاركة البيانات", "en": "Data sharing"},
                "p": {
                    "ar": "مبنبيعش بياناتك. ممكن نشارك الحد الأدنى الضروري مع مزودي الدفع أو أدوات الدعم الفني المساعدة، وبنلتزم بطلبات القانون المصري عند وجود التزام قانوني.",
                    "en": "We do not sell your data. We may share the minimum necessary with payment providers or support tooling, and we comply with Egyptian legal requirements where applicable.",
                },
            },
            {
                "h": {"ar": "الاحتفاظ والأمان", "en": "Retention and security"},
                "p": {
                    "ar": "بنحتفظ ببيانات الطلب للمدة اللازمة لتنفيذ الخدمة والضمان، وبعدها للمدة القانونية المطلوبة. بنستخدم إجراءات تقنية وتنظيمية معقولة لحماية البيانات من الوصول غير المصرح به.",
                    "en": "We retain order data for the period needed to deliver the service and guarantee, then for any legally required period. We use reasonable technical and organisational measures to protect data from unauthorised access.",
                },
            },
            {
                "h": {"ar": "الكوكيز والتخزين المحلي", "en": "Cookies and local storage"},
                "p": {
                    "ar": "الموقع بيستخدم التخزين المحلي في المتصفح لحفظ السلة وتفضيل اللغة. مبنستخدمش كوكيز تتبع إعلاني من طرف ثالث. تقدر تمسح التخزين من إعدادات المتصفح في أي وقت.",
                    "en": "The site uses browser local storage to keep your cart and language preference. We do not use third-party advertising tracking cookies. You can clear storage from your browser settings at any time.",
                },
            },
            {
                "h": {"ar": "حقوقك", "en": "Your rights"},
                "p": {
                    "ar": "تقدر تطلب الوصول لبياناتك أو تصحيحها أو حذفها، مع مراعاة التزاماتنا القانونية والضمان. للتواصل: amrikey@gmail.com أو واتساب 01202561266.",
                    "en": "You can request access, correction, or deletion of your data, subject to our legal and warranty obligations. Contact: amrikey@gmail.com or WhatsApp 01202561266.",
                },
            },
        ],
    },
    "terms": {
        "title": {"ar": "الشروط والأحكام", "en": "Terms & conditions"},
        "intro": {
            "ar": "باستخدامك للموقع أو طلب أي خدمة من AMRIEKY، إنت بتوافق على الشروط دي. اقرأها قبل الطلب.",
            "en": "By using this site or ordering any AMRIEKY service, you agree to these terms. Please read them before ordering.",
        },
        "updated": "2026-12-01",
        "sections": [
            {
                "h": {"ar": "نطاق الخدمة", "en": "Scope of service"},
                "p": {
                    "ar": "AMRIEKY بتقدم خدمات رقمية لفك قفل iCloud وشبكات الاتصال وأدوات التفعيل. الخدمة أونلاين بالكامل، وبنشتغل فقط على الأجهزة المملوكة للعميل مع إثبات ملكية واضح.",
                    "en": "AMRIEKY provides digital services for iCloud unlock, carrier unlock, and activation tools. Services are fully online and only available for customer-owned devices with clear proof of ownership.",
                },
            },
            {
                "h": {"ar": "الأهلية والملكية", "en": "Eligibility and ownership"},
                "p": {
                    "ar": "لازم تكون 18 سنة أو أكثر، ومالك الجهاز أو مفوض من المالك. بنرفض أي طلب لأجهزة مسروقة أو مجهولة المصدر، وبنحتفظ بحق إلغاء الطلب واسترداد البيانات.",
                    "en": "You must be 18 or older and the device owner or authorised by the owner. We refuse requests for stolen or unverified devices and reserve the right to cancel an order and return data.",
                },
            },
            {
                "h": {"ar": "الطلب والتأكيد", "en": "Orders and confirmation"},
                "p": {
                    "ar": "الطلب بيتم تأكيده بعد مراجعة بيانات الجهاز وإثبات الملكية وتأكيد طريقة الدفع عبر واتساب. أي بيانات غير صحيحة قد تؤدي لتأخير أو رفض الطلب.",
                    "en": "An order is confirmed after we review the device details, proof of ownership, and payment method over WhatsApp. Incorrect details may delay or cancel the order.",
                },
            },
            {
                "h": {"ar": "الأسعار والدفع", "en": "Pricing and payment"},
                "p": {
                    "ar": "الأسعار المعروضة بالجنيه المصري وقد تتغير بدون إشعار. السعر النهائي بيتأكد قبل التنفيذ. طرق الدفع المتاحة: إنستاباي، فودافون كاش، أو تحويل بنكي، وبيتم الاتفاق على التفاصيل عبر واتساب.",
                    "en": "Prices are shown in Egyptian pounds and may change without notice. The final price is confirmed before work begins. Available methods include InstaPay, Vodafone Cash, or bank transfer; details are agreed over WhatsApp.",
                },
            },
            {
                "h": {"ar": "مدة التنفيذ", "en": "Turnaround"},
                "p": {
                    "ar": "المدة المتوقعة من 1 لـ 72 ساعة حسب الموديل ونوع الخدمة. المدة تقديرية وبتتأثر بسرعة استجابة العميل وحالة الجهاز. بنبلغك بأي تأخير.",
                    "en": "Typical turnaround is 1–72 hours depending on the model and service. Timelines are estimates and depend on customer response time and device condition. We notify you of delays.",
                },
            },
            {
                "h": {"ar": "الضمان والاسترداد", "en": "Guarantee and refunds"},
                "p": {
                    "ar": "الخدمة مشمولة بضمان استرداد 7 أيام وفق سياسة الاسترداد. الخدمات الرقمية المفعلة أو الأدوات التي تم تسليم ترخيصها قد تكون غير قابلة للاسترداد.",
                    "en": "Services are covered by a 7-day money-back guarantee under our refund policy. Activated digital services or tools whose licence has been delivered may be non-refundable.",
                },
            },
            {
                "h": {"ar": "الاستخدام المحظور", "en": "Prohibited use"},
                "p": {
                    "ar": "ممنوع استخدام خدماتنا لأجهزة مسروقة، أو الاحتيال، أو مخالفة القانون. بنحتفظ بحق رفض أو إلغاء أي طلب مشتبه فيه، وبالتعاون مع الجهات المختصة عند الحاجة.",
                    "en": "Using our services for stolen devices, fraud, or illegal activity is prohibited. We reserve the right to refuse or cancel suspicious orders and to cooperate with authorities where required.",
                },
            },
            {
                "h": {"ar": "حدود المسؤولية", "en": "Limitation of liability"},
                "p": {
                    "ar": "أقصى مسؤولية لـ AMRIEKY عن أي طلب هي قيمة الخدمة المدفوعة. مش مسؤولين عن فقدان بيانات أو أضرار غير مباشرة ناتجة عن سوء استخدام الجهاز أو معلومات غير صحيحة.",
                    "en": "AMRIEKY's maximum liability for any order is the amount paid for that service. We are not liable for data loss or indirect damages caused by device misuse or incorrect information.",
                },
            },
            {
                "h": {"ar": "القانون والتعديلات", "en": "Governing law and changes"},
                "p": {
                    "ar": "الشروط دي محكومة بقوانين جمهورية مصر العربية. ممكن نحدّث الشروط من وقت لآخر، والنسخة المنشورة على الموقع هي السارية. استمرار استخدام الموقع بعد التحديث يعني الموافقة.",
                    "en": "These terms are governed by the laws of the Arab Republic of Egypt. We may update the terms from time to time; the version published on the site is effective. Continued use after an update constitutes acceptance.",
                },
            },
            {
                "h": {"ar": "إخلاء مسؤولية العلامات التجارية", "en": "Trademark disclaimer"},
                "p": {
                    "ar": "AMRIEKY خدمة مستقلة وغير تابعة لشركة Apple Inc. ولا معتمدة منها. iPhone وiPad وApple Watch وiCloud علامات تجارية لشركة Apple Inc. أسماء الشبكات وعلاماتها تخص أصحابها.",
                    "en": "AMRIEKY is an independent service, not affiliated with or endorsed by Apple Inc. iPhone, iPad, Apple Watch, and iCloud are trademarks of Apple Inc. Carrier names and marks belong to their owners.",
                },
            },
        ],
    },
    "refund": {
        "title": {"ar": "سياسة الاسترداد", "en": "Refund policy"},
        "intro": {
            "ar": "بنقدم ضمان استرداد 7 أيام على خدماتنا وفق الشروط دي. هدفنا إن تجربتك تكون واضحة وعادلة.",
            "en": "We offer a 7-day money-back guarantee on our services under these terms. Our goal is a clear and fair experience.",
        },
        "updated": "2026-12-01",
        "sections": [
            {
                "h": {"ar": "مدة الضمان", "en": "Guarantee period"},
                "p": {
                    "ar": "الضمان 7 أيام من تاريخ تأكيد تنفيذ الخدمة أو تسليم الترخيص الرقمي، أيهما ينطبق. لازم يكون طلب الاسترداد مقدم خلال المدة دي.",
                    "en": "The guarantee is valid for 7 days from service completion confirmation or digital licence delivery, whichever applies. Refund requests must be submitted within that period.",
                },
            },
            {
                "h": {"ar": "الحالات المشمولة", "en": "Covered cases"},
                "p": {
                    "ar": "لو الخدمة ما اتنفذتش أو النتيجة مختلفة عن الوصف، واتأكد إن المشكلة من طرفنا، بنراجع الحالة ونرجع المبلغ أو نعيد التنفيذ. لازم تتوفر بيانات صحيحة وإثبات ملكية.",
                    "en": "If the service was not completed, or the result differs from the description and the issue is confirmed to be on our side, we review the case and refund or redo the service. Correct details and proof of ownership are required.",
                },
            },
            {
                "h": {"ar": "الحالات غير المشمولة", "en": "Excluded cases"},
                "p": {
                    "ar": "مش مشمول: البيانات الخاطئة، جهاز غير مؤهل أو مسروق، تغيير الجهاز بعد الطلب، أضرار ناتجة عن سوء الاستخدام، أو تفعيل ترخيص أداة رقمية. القرار النهائي بيتم توضيحه معاك قبل الطلب.",
                    "en": "Excluded: incorrect details, an ineligible or stolen device, changing the device after ordering, misuse damage, or activation of a digital tool licence. The final decision is explained before ordering.",
                },
            },
            {
                "h": {"ar": "خطوات طلب الاسترداد", "en": "How to request a refund"},
                "p": {
                    "ar": "ابعت رقم الطلب وسبب الاسترداد على واتساب أو البريد. فريقنا هيرد خلال 24 ساعة وبيطلب أي مستندات لازمة. بعد الموافقة، بيتم الاسترداد بنفس طريقة الدفع خلال 3–7 أيام عمل.",
                    "en": "Send your order number and reason via WhatsApp or email. Our team replies within 24 hours and requests any needed documents. After approval, the refund is issued via the original payment method within 3–7 business days.",
                },
            },
            {
                "h": {"ar": "التواصل", "en": "Contact"},
                "p": {
                    "ar": "لأي استفسار عن الاسترداد: amrikey@gmail.com أو واتساب 01202561266. بنرد 24/7.",
                    "en": "For refund questions: amrikey@gmail.com or WhatsApp 01202561266. We reply 24/7.",
                },
            },
        ],
    },
}
