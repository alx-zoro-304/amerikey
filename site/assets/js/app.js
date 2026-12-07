/* =========================================================
   AMRIEKY storefront behaviour
   Vanilla JS. No dependencies. Cart + orders in localStorage.
   ========================================================= */
(function () {
  "use strict";

  var CFG = window.AMRIEKY || {};
  var L = CFG.labels || {};
  var PRODUCTS = window.PRODUCTS || [];
  var CART_KEY = (CFG.storage && CFG.storage.cart) || "amrikey_cart_v1";
  var ORDER_KEY = (CFG.storage && CFG.storage.order) || "amrikey_last_order";
  var ORDERS_KEY = (CFG.storage && CFG.storage.orders) || "amrikey_orders_v1";
  var memory = {};
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var byId = {};
  PRODUCTS.forEach(function (p) { byId[String(p.id)] = p; });

  /* ---------- storage ---------- */
  function storeGet(key) {
    try { return window.localStorage.getItem(key); }
    catch (e) { return memory[key] || null; }
  }
  function storeSet(key, value) {
    try { window.localStorage.setItem(key, value); }
    catch (e) { memory[key] = value; }
  }
  function readJSON(key, fallback) {
    var raw = storeGet(key);
    if (!raw) return fallback;
    try { return JSON.parse(raw); } catch (e) { return fallback; }
  }
  function writeJSON(key, value) {
    storeSet(key, JSON.stringify(value));
  }

  /* ---------- helpers ---------- */
  function money(n) {
    var num = Number(n) || 0;
    try {
      return new Intl.NumberFormat("en-US", { maximumFractionDigits: 0 }).format(num);
    } catch (e) { return String(num); }
  }
  function withCurrency(n) { return money(n) + " " + (CFG.currency || ""); }
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (ch) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[ch];
    });
  }
  function norm(s) {
    return String(s || "").toLowerCase()
      .replace(/[\u064B-\u0652\u0670]/g, "")
      .replace(/[أإآٱ]/g, "ا")
      .replace(/ة/g, "ه")
      .replace(/ى/g, "ي")
      .replace(/[\u200c-\u200f]/g, "")
      .replace(/\s+/g, " ")
      .trim();
  }
  function productUrl(p) {
    return (CFG.productPattern || "product/{slug}.html").replace("{slug}", p.slug);
  }
  function productImage(p) {
    return (CFG.assetBase || "") + p.image;
  }
  function label(key, fallback) { return L[key] || fallback || ""; }
  function discountLabel() { return (CFG.lang === "ar" ? "ج.م" : "EGP"); }
  function toast(msg, showLink) {
    var el = $("#toast");
    if (!el) return;
    var msgEl = $("[data-toast-msg]", el);
    var linkEl = $("[data-toast-link]", el);
    if (msgEl) msgEl.textContent = msg;
    if (linkEl) linkEl.style.display = showLink === false ? "none" : "";
    el.classList.add("is-visible");
    clearTimeout(toast._t);
    toast._t = setTimeout(function () { el.classList.remove("is-visible"); }, 3800);
  }

  /* ---------- cart ---------- */
  function readCart() {
    var items = readJSON(CART_KEY, []);
    if (!Array.isArray(items)) return [];
    return items.filter(function (it) {
      return it && byId[String(it.id)] && Number(it.qty) > 0;
    }).map(function (it) {
      return { id: String(it.id), qty: Math.min(20, Math.max(1, parseInt(it.qty, 10) || 1)) };
    });
  }
  function writeCart(items) {
    writeJSON(CART_KEY, items);
    updateBadge();
  }
  function cartDetails() {
    return readCart().map(function (it) {
      var p = byId[it.id];
      return { product: p, qty: it.qty, line: p.price * it.qty };
    });
  }
  function cartCount() {
    return readCart().reduce(function (n, it) { return n + it.qty; }, 0);
  }
  function cartSubtotal() {
    return cartDetails().reduce(function (n, it) { return n + it.line; }, 0);
  }
  function updateBadge() {
    var n = cartCount();
    $$("[data-cart-count]").forEach(function (el) {
      el.textContent = n > 99 ? "99+" : String(n);
      el.hidden = n === 0;
    });
  }
  function addToCart(id, qty, opts) {
    qty = Math.max(1, Math.min(20, parseInt(qty, 10) || 1));
    var p = byId[String(id)];
    if (!p) return;
    var items = readCart();
    var found = null;
    for (var i = 0; i < items.length; i++) {
      if (items[i].id === String(id)) { found = items[i]; break; }
    }
    if (found) found.qty = Math.min(20, found.qty + qty);
    else items.push({ id: String(id), qty: qty });
    writeCart(items);
    if (!opts || opts.silent !== true) {
      toast(label("product_added", "{name} added to cart").replace("{name}", p.name));
    }
    document.dispatchEvent(new CustomEvent("amrikey:cart", { detail: { id: String(id), qty: qty } }));
  }
  function setQty(id, qty) {
    qty = parseInt(qty, 10) || 0;
    var items = readCart();
    var next = [];
    items.forEach(function (it) {
      if (it.id === String(id)) {
        if (qty > 0) next.push({ id: it.id, qty: Math.min(20, qty) });
      } else next.push(it);
    });
    writeCart(next);
  }
  function removeFromCart(id) {
    writeCart(readCart().filter(function (it) { return it.id !== String(id); }));
    toast(label("removed", "Removed"), false);
  }

  /* ---------- header ---------- */
  var header = $("[data-header]");
  if (header) {
    var onScroll = function () { header.classList.toggle("is-scrolled", window.scrollY > 10); };
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  /* ---------- mobile menu ---------- */
  var menu = $("#mobileMenu");
  var menuOpenBtn = $("[data-menu-open]");
  function setMenu(open) {
    if (!menu) return;
    menu.classList.toggle("is-open", open);
    menu.setAttribute("aria-hidden", open ? "false" : "true");
    if (menuOpenBtn) menuOpenBtn.setAttribute("aria-expanded", open ? "true" : "false");
    document.body.classList.toggle("no-scroll", open);
    if (open) {
      var first = $("[data-menu-close]", menu);
      if (first) first.focus();
    } else if (menuOpenBtn && document.activeElement && menu.contains(document.activeElement)) {
      menuOpenBtn.focus();
    }
  }
  if (menuOpenBtn) menuOpenBtn.addEventListener("click", function () { setMenu(true); });
  $$("[data-menu-close]").forEach(function (b) { b.addEventListener("click", function () { setMenu(false); }); });
  if (menu) {
    $$(".mobile-menu__nav a", menu).forEach(function (a) { a.addEventListener("click", function () { setMenu(false); }); });
  }

  /* ---------- search modal ---------- */
  var searchModal = $("#searchModal");
  var searchInput = $("#globalSearch");
  var searchResults = $("#searchResults");
  var lastFocus = null;
  function searchOpen() {
    if (!searchModal) return;
    lastFocus = document.activeElement;
    searchModal.classList.add("is-open");
    searchModal.setAttribute("aria-hidden", "false");
    document.body.classList.add("no-scroll");
    setTimeout(function () { if (searchInput) searchInput.focus(); }, 50);
  }
  function searchClose() {
    if (!searchModal) return;
    searchModal.classList.remove("is-open");
    searchModal.setAttribute("aria-hidden", "true");
    if (!menu || !menu.classList.contains("is-open")) document.body.classList.remove("no-scroll");
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }
  function renderSearch(q) {
    if (!searchResults) return;
    var query = norm(q);
    searchResults.innerHTML = "";
    if (!query) {
      var hint = document.createElement("p");
      hint.className = "search-results__hint";
      hint.textContent = label("search_empty", "No results. Try another model.");
      searchResults.appendChild(hint);
      return;
    }
    var matches = PRODUCTS.filter(function (p) { return norm(p.search).indexOf(query) !== -1; }).slice(0, 7);
    if (!matches.length) {
      var empty = document.createElement("p");
      empty.className = "search-results__hint";
      empty.textContent = label("search_empty", "No results. Try another model.");
      searchResults.appendChild(empty);
      return;
    }
    matches.forEach(function (p) {
      var a = document.createElement("a");
      a.className = "search-result";
      a.href = productUrl(p);
      a.innerHTML =
        '<span class="search-result__img"><img src="' + esc(productImage(p)) + '" alt="" width="96" height="96" loading="lazy"></span>' +
        '<span class="search-result__body"><span class="search-result__name">' + esc(p.name) + '</span>' +
        '<span class="search-result__meta">' + esc(CFG.lang === "ar" ? p.catAr : p.catEn) + '</span></span>' +
        '<span class="search-result__price">' + money(p.price) + ' <small>' + esc(CFG.currency) + '</small></span>';
      searchResults.appendChild(a);
    });
  }
  $$("[data-search-open]").forEach(function (b) {
    b.addEventListener("click", function () {
      setMenu(false);
      searchOpen();
    });
  });
  $$("[data-search-close]").forEach(function (b) { b.addEventListener("click", searchClose); });
  if (searchInput) {
    searchInput.addEventListener("input", function () { renderSearch(searchInput.value); });
    searchInput.addEventListener("keydown", function (e) {
      if (e.key === "Enter") {
        e.preventDefault();
        var q = searchInput.value.trim();
        window.location.href = CFG.shopUrl + (q ? "?q=" + encodeURIComponent(q) : "");
      }
    });
  }
  var allSearchLink = $(".search-modal__all");
  if (allSearchLink && searchInput) {
    allSearchLink.addEventListener("click", function () {
      var q = searchInput.value.trim();
      if (q) allSearchLink.href = CFG.shopUrl + "?q=" + encodeURIComponent(q);
    });
  }
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") {
      if (searchModal && searchModal.classList.contains("is-open")) searchClose();
      if (menu && menu.classList.contains("is-open")) setMenu(false);
    }
  });

  /* ---------- add-to-cart delegation ---------- */
  document.addEventListener("click", function (e) {
    var add = e.target.closest("[data-add-to-cart]");
    if (add) {
      e.preventDefault();
      addToCart(add.getAttribute("data-add-to-cart"), 1);
      add.classList.add("is-added");
      setTimeout(function () { add.classList.remove("is-added"); }, 900);
      return;
    }
    var inc = e.target.closest("[data-cart-inc]");
    if (inc) {
      var id = inc.getAttribute("data-cart-inc");
      var cur = readCart().filter(function (i) { return i.id === id; })[0];
      setQty(id, (cur ? cur.qty : 0) + 1);
      renderCartPage();
      renderCheckout();
      return;
    }
    var dec = e.target.closest("[data-cart-dec]");
    if (dec) {
      var did = dec.getAttribute("data-cart-dec");
      var dcur = readCart().filter(function (i) { return i.id === did; })[0];
      if (dcur) setQty(did, dcur.qty - 1);
      renderCartPage();
      renderCheckout();
      return;
    }
    var rm = e.target.closest("[data-cart-remove]");
    if (rm) {
      removeFromCart(rm.getAttribute("data-cart-remove"));
      renderCartPage();
      renderCheckout();
    }
  });

  /* ---------- product page ---------- */
  var qtyBox = $("[data-qty]");
  if (qtyBox) {
    var qtyInput = $("[data-qty-input]", qtyBox);
    var clampInput = function () {
      var v = parseInt(qtyInput.value, 10) || 1;
      qtyInput.value = Math.max(1, Math.min(20, v));
    };
    var minus = $("[data-qty-minus]", qtyBox);
    var plus = $("[data-qty-plus]", qtyBox);
    if (minus) minus.addEventListener("click", function () { qtyInput.value = Math.max(1, (parseInt(qtyInput.value, 10) || 1) - 1); });
    if (plus) plus.addEventListener("click", function () { qtyInput.value = Math.min(20, (parseInt(qtyInput.value, 10) || 1) + 1); });
    qtyInput.addEventListener("change", clampInput);
    $$("[data-product-add]").forEach(function (btn) {
      btn.addEventListener("click", function (e) {
        e.preventDefault();
        addToCart(btn.getAttribute("data-product-add"), parseInt(qtyInput.value, 10) || 1);
      });
    });
  } else {
    $$("[data-product-add]").forEach(function (btn) {
      btn.addEventListener("click", function (e) {
        e.preventDefault();
        addToCart(btn.getAttribute("data-product-add"), 1);
      });
    });
  }
  var mobileBuy = $("[data-mobile-buy]");
  if (mobileBuy && "IntersectionObserver" in window) {
    var productBuy = $(".product-buy");
    if (productBuy) {
      var buyObserver = new IntersectionObserver(function (entries) {
        mobileBuy.classList.toggle("is-visible", !entries[0].isIntersecting);
      }, { threshold: 0 });
      buyObserver.observe(productBuy);
    }
  }

  /* ---------- finder ---------- */
  var finder = $("[data-finder]");
  if (finder) {
    var tabs = $$("[data-finder-tab]", finder);
    var panels = $$("[data-finder-panel]", finder);
    var priceEl = $("[data-finder-price]", finder);
    var linkEl = $("[data-finder-link]", finder);
    var activeCat = tabs.length ? tabs[0].getAttribute("data-finder-tab") : "iphone";

    function setPrice(p) {
      if (!p) return;
      if (priceEl) {
        priceEl.innerHTML = money(p.price) + "<small>" + esc(CFG.currency) + "</small>";
      }
      if (linkEl) linkEl.href = productUrl(p);
      finder.setAttribute("data-selected", p.id);
    }
    function currentProduct() {
      var sel = $('[data-finder-select="' + activeCat + '"]', finder);
      return sel ? byId[sel.value] : null;
    }
    function syncPrice() { setPrice(currentProduct()); }
    tabs.forEach(function (tab) {
      tab.addEventListener("click", function () {
        activeCat = tab.getAttribute("data-finder-tab");
        tabs.forEach(function (t) {
          t.classList.toggle("is-active", t === tab);
          t.setAttribute("aria-selected", t === tab ? "true" : "false");
        });
        panels.forEach(function (p) {
          p.hidden = p.getAttribute("data-finder-panel") !== activeCat;
        });
        syncPrice();
      });
    });
    panels.forEach(function (panel) {
      var sel = $("select", panel);
      if (sel) sel.addEventListener("change", syncPrice);
    });
    var finderAdd = $("[data-finder-add]", finder);
    if (finderAdd) {
      finderAdd.addEventListener("click", function () {
        var p = currentProduct();
        if (p) addToCart(p.id, 1);
      });
    }
    syncPrice();
  }

  /* ---------- shop page ---------- */
  var shopGrid = $("[data-shop-grid]");
  if (shopGrid) {
    var cards = $$("[data-product-card]", shopGrid);
    var searchInp = $("[data-shop-search]");
    var sortSel = $("[data-shop-sort]");
    var chips = $$("[data-shop-filter]");
    var countEl = $("[data-shop-count]");
    var emptyEl = $("[data-shop-empty]");
    var clearBtn = $("[data-shop-clear]");
    var metaClear = $("[data-shop-clear]");
    var searchWrap = searchInp ? searchInp.closest(".shop-toolbar__search") : null;
    var searchClear = $("[data-shop-search-clear]");
    var params = new URLSearchParams(window.location.search);
    var activeCat = params.get("cat") || "all";
    var query = params.get("q") || "";
    var sort = "name";

    if (searchInp && query) searchInp.value = query;
    if (searchInp) searchInp.addEventListener("input", function () {
      query = searchInp.value;
      if (searchWrap) searchWrap.classList.toggle("has-value", !!query);
      apply();
    });
    if (searchClear) searchClear.addEventListener("click", function () {
      query = "";
      if (searchInp) { searchInp.value = ""; searchInp.focus(); }
      if (searchWrap) searchWrap.classList.remove("has-value");
      apply();
    });
    chips.forEach(function (chip) {
      chip.addEventListener("click", function () {
        activeCat = chip.getAttribute("data-shop-filter");
        chips.forEach(function (c) {
          c.classList.toggle("is-active", c === chip);
          c.setAttribute("aria-pressed", c === chip ? "true" : "false");
        });
        apply();
      });
    });
    if (sortSel) sortSel.addEventListener("change", function () { sort = sortSel.value; apply(); });
    var setChips = function () {
      chips.forEach(function (c) {
        c.classList.toggle("is-active", c.getAttribute("data-shop-filter") === activeCat);
      });
    };
    var clearAll = function () {
      activeCat = "all";
      query = "";
      if (searchInp) searchInp.value = "";
      if (searchWrap) searchWrap.classList.remove("has-value");
      if (sortSel) { sortSel.value = "name"; sort = "name"; }
      setChips();
      apply();
    };
    if (clearBtn) clearBtn.addEventListener("click", clearAll);
    if (metaClear) metaClear.addEventListener("click", clearAll);
    if (searchWrap) searchWrap.classList.toggle("has-value", !!query);
    setChips();

    function sortCards() {
      cards.sort(function (a, b) {
        if (sort === "price-asc") return Number(a.dataset.price) - Number(b.dataset.price);
        if (sort === "price-desc") return Number(b.dataset.price) - Number(a.dataset.price);
        if (sort === "name") return (Number(a.dataset.order) || 0) - (Number(b.dataset.order) || 0);
        return (Number(a.dataset.rank) || 50) - (Number(b.dataset.rank) || 50) || Number(a.dataset.price) - Number(b.dataset.price);
      });
      cards.forEach(function (card) { shopGrid.appendChild(card); });
    }
    function apply() {
      var q = norm(query);
      var visible = 0;
      cards.forEach(function (card) {
        var okCat = activeCat === "all" || card.dataset.category === activeCat;
        var okSearch = !q || norm(card.dataset.search).indexOf(q) !== -1;
        var show = okCat && okSearch;
        card.hidden = !show;
        if (show) visible++;
      });
      sortCards();
      if (countEl) countEl.textContent = label("showing", "{n} services").replace("{n}", visible);
      if (emptyEl) emptyEl.hidden = visible !== 0;
      shopGrid.hidden = visible === 0;
      var filtered = activeCat !== "all" || !!q;
      if (metaClear) metaClear.hidden = !filtered;
      var url = new URL(window.location.href);
      if (activeCat === "all") url.searchParams.delete("cat"); else url.searchParams.set("cat", activeCat);
      if (q) url.searchParams.set("q", query.trim()); else url.searchParams.delete("q");
      try { history.replaceState(null, "", url.pathname + (url.search ? url.search : "") + url.hash); } catch (e) {}
    }
    apply();
  }

  /* ---------- cart page ---------- */
  function cartItemHTML(d) {
    var p = d.product;
    return '<div class="cart-item" data-cart-row="' + esc(p.id) + '">' +
      '<a class="cart-item__media" href="' + esc(productUrl(p)) + '"><img src="' + esc(productImage(p)) + '" alt="' + esc(p.name) + '" width="200" height="200" loading="lazy"></a>' +
      '<div class="cart-item__main">' +
        '<span class="cart-item__cat">' + esc(CFG.lang === "ar" ? p.catAr : p.catEn) + '</span>' +
        '<h3 class="cart-item__title"><a href="' + esc(productUrl(p)) + '">' + esc(p.name) + '</a></h3>' +
        '<span class="cart-item__price">' + money(p.price) + " " + esc(CFG.currency) + '</span>' +
      '</div>' +
      '<div class="cart-item__controls">' +
        '<div class="cart-item__qty">' +
          '<button type="button" data-cart-dec="' + esc(p.id) + '" aria-label="' + esc(label("remove", "Decrease")) + '"><svg class="icon" aria-hidden="true"><use href="#i-minus"></use></svg></button>' +
          '<span>' + d.qty + '</span>' +
          '<button type="button" data-cart-inc="' + esc(p.id) + '" aria-label="' + esc(label("qty", "Increase")) + '"><svg class="icon" aria-hidden="true"><use href="#i-plus"></use></svg></button>' +
        '</div>' +
        '<span class="cart-item__total">' + money(d.line) + "<small>" + esc(CFG.currency) + '</small></span>' +
        '<button class="cart-item__remove" type="button" data-cart-remove="' + esc(p.id) + '"><svg class="icon" aria-hidden="true"><use href="#i-trash"></use></svg><span>' + esc(label("remove", "Remove")) + '</span></button>' +
      '</div>' +
    '</div>';
  }
  function renderCartPage() {
    var page = $("[data-cart-page]");
    if (!page) return;
    var details = cartDetails();
    var itemsEl = $("[data-cart-items]", page);
    var emptyEl = $("[data-cart-empty]", page);
    var summary = $("[data-cart-summary]", page);
    var countEl = $("[data-cart-items-count]", page);
    if (itemsEl) itemsEl.innerHTML = details.map(cartItemHTML).join("");
    if (emptyEl) emptyEl.hidden = details.length !== 0;
    if (summary) summary.hidden = details.length === 0;
    if (countEl) countEl.textContent = label("cart_count", "{n} services").replace("{n}", cartCount());
    var sub = cartSubtotal();
    $$("[data-cart-subtotal]", page).forEach(function (el) { el.textContent = withCurrency(sub); });
    $$("[data-cart-total]", page).forEach(function (el) { el.textContent = withCurrency(sub); });
    $$("[data-cart-checkout]", page).forEach(function (a) {
      if (details.length === 0) a.setAttribute("aria-disabled", "true"); else a.removeAttribute("aria-disabled");
    });
  }
  renderCartPage();

  /* ---------- checkout ---------- */
  function paymentLabel(value) {
    var map = {
      instapay: label("payment_instapay", "InstaPay"),
      vodafone: label("payment_vodafone", "Vodafone Cash"),
      bank: label("payment_bank", "Bank transfer")
    };
    return map[value] || value;
  }
  function checkoutItemHTML(d) {
    var p = d.product;
    return '<div class="checkout-item">' +
      '<span class="checkout-item__img"><img src="' + esc(productImage(p)) + '" alt="" width="92" height="92" loading="lazy"></span>' +
      '<span class="checkout-item__body"><span class="checkout-item__name">' + esc(p.name) + ' × ' + d.qty + '</span>' +
      '<span class="checkout-item__meta">' + money(p.price) + " " + esc(CFG.currency) + '</span></span>' +
      '<span class="checkout-item__price">' + money(d.line) + " " + esc(CFG.currency) + '</span>' +
    '</div>';
  }
  function renderCheckout() {
    var page = $("[data-checkout-page]");
    if (!page) return;
    var layout = $(".checkout-layout", page);
    var empty = $("[data-checkout-empty]", page);
    var details = cartDetails();
    if (layout) layout.hidden = details.length === 0;
    if (empty) empty.hidden = details.length !== 0;
    var itemsEl = $("[data-checkout-items]", page);
    if (itemsEl) itemsEl.innerHTML = details.map(checkoutItemHTML).join("");
    var sub = cartSubtotal();
    $$("[data-checkout-subtotal]", page).forEach(function (el) { el.textContent = withCurrency(sub); });
    $$("[data-checkout-total]", page).forEach(function (el) { el.textContent = withCurrency(sub); });
  }
  renderCheckout();

  // Checkout payment details toggle
  (function(){
    var payDetails = $("[data-pay-details]");
    if (!payDetails) return;
    var payBlocks = $$("[data-pay-for]", payDetails);
    $$('input[name="payment"]').forEach(function(r){
      r.addEventListener('change', function(){
        if (!r.checked) return;
        payDetails.hidden = false;
        payBlocks.forEach(function(b){ b.hidden = b.getAttribute('data-pay-for') !== r.value; });
      });
    });
    $$('[data-copy-text]').forEach(function(btn){
      btn.addEventListener('click', async function(){
        var txt = btn.getAttribute('data-copy-text') || '';
        try{
          if (navigator.clipboard && navigator.clipboard.writeText) {
            await navigator.clipboard.writeText(txt);
          } else {
            var ta = document.createElement('textarea'); ta.value = txt; document.body.appendChild(ta); ta.select(); document.execCommand('copy'); document.body.removeChild(ta);
          }
          toast(CFG.lang === 'ar' ? 'تم النسخ' : 'Copied', false);
        } catch(e){
          toast(CFG.lang === 'ar' ? 'تعذر النسخ' : 'Copy failed', false);
        }
      });
    });
  })();

  function setFieldError(form, name, msg) {
    var err = $('[data-error-for="' + name + '"]', form);
    if (err) err.textContent = msg || "";
    var field = $('[name="' + name + '"]', form);
    if (field && field.closest(".field")) field.closest(".field").classList.toggle("has-error", !!msg);
    if (field && field.type === "checkbox") {
      var wrap = field.closest(".check-field");
      if (wrap) wrap.style.color = msg ? "#b8452f" : "";
    }
  }
  function validPhone(value) {
    var v = String(value || "").replace(/[\s\-().]/g, "");
    if (v.indexOf("00") === 0) v = v.slice(2);
    if (v.indexOf("+") === 0) v = v.slice(1);
    if (v.indexOf("20") === 0) v = "0" + v.slice(2);
    return /^01[0125]\d{8}$/.test(v);
  }
  function validEmail(value) {
    return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(String(value || "").trim());
  }
  function makeOrderId() {
    var d = new Date();
    var y = String(d.getFullYear()).slice(2);
    var m = String(d.getMonth() + 1).padStart(2, "0");
    var day = String(d.getDate()).padStart(2, "0");
    var chars = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789";
    var tail = "";
    for (var i = 0; i < 4; i++) tail += chars.charAt(Math.floor(Math.random() * chars.length));
    return "AMR-" + y + m + day + "-" + tail;
  }
  var checkoutForm = $("[data-checkout-form]");
  if (checkoutForm) {
    checkoutForm.addEventListener("submit", function (e) {
      e.preventDefault();
      var form = checkoutForm;
      var name = $('[name="name"]', form).value.trim();
      var phone = $('[name="phone"]', form).value.trim();
      var email = $('[name="email"]', form).value.trim();
      var device = $('[name="device"]', form).value.trim();
      var paymentEl = $('input[name="payment"]:checked', form);
      var ownership = $('[name="ownership"]', form).checked;
      var terms = $('[name="terms"]', form).checked;
      var bad = [];

      setFieldError(form, "name", name.length >= 2 ? "" : label("err_name", "Enter your full name."));
      if (name.length < 2) bad.push("name");
      setFieldError(form, "phone", validPhone(phone) ? "" : label("err_phone", "Enter a valid WhatsApp number."));
      if (!validPhone(phone)) bad.push("phone");
      setFieldError(form, "email", (!email || validEmail(email)) ? "" : label("err_email", "Enter a valid email."));
      if (email && !validEmail(email)) bad.push("email");
      setFieldError(form, "device", device.length >= 6 ? "" : label("err_device", "Enter your device details."));
      if (device.length < 6) bad.push("device");
      setFieldError(form, "payment", paymentEl ? "" : label("err_payment", "Choose a payment method."));
      if (!paymentEl) bad.push("payment");
      setFieldError(form, "ownership", ownership ? "" : label("err_ownership", "Confirm device ownership."));
      if (!ownership) bad.push("ownership");
      setFieldError(form, "terms", terms ? "" : label("err_terms", "Please accept the terms."));
      if (!terms) bad.push("terms");

      var errBox = $("[data-checkout-error]", form);
      if (errBox) {
        errBox.hidden = bad.length === 0;
        var txt = $("span", errBox);
        if (txt) txt.textContent = bad.length ? label("err_generic", "Review the required fields and try again.") : "";
      }
      if (bad.length) {
        var first = $('[name="' + bad[0] + '"]', form);
        if (first) {
          if (first.type === "radio") {
            var checked = $('input[name="' + bad[0] + '"]', form);
            if (checked) checked.focus();
          } else {
            first.focus();
            if (first.scrollIntoView) first.scrollIntoView({ behavior: "smooth", block: "center" });
          }
        }
        return;
      }

      var details = cartDetails();
      if (!details.length) return;
      var sub = cartSubtotal();
      var order = {
        id: makeOrderId(),
        date: new Date().toISOString(),
        lang: CFG.lang,
        status: "new",
        payment: paymentEl.value,
        paymentLabel: paymentLabel(paymentEl.value),
        customer: { name: name, phone: phone, email: email },
        device: device,
        items: details.map(function (d) {
          return { id: d.product.id, name: d.product.name, price: d.product.price, qty: d.qty, line: d.line };
        }),
        subtotal: sub,
        total: sub,
        currency: CFG.currency
      };
      var orders = readJSON(ORDERS_KEY, []);
      if (!Array.isArray(orders)) orders = [];
      orders.unshift(order);
      writeJSON(ORDERS_KEY, orders.slice(0, 30));
      writeJSON(ORDER_KEY, order);
      writeCart([]);
      var btn = $(".checkout-submit", form);
      if (btn) {
        btn.disabled = true;
        btn.innerHTML = esc(label("success_redirect", "Order received. Preparing..."));
      }
      window.location.href = CFG.successUrl + "?order=" + encodeURIComponent(order.id);
    });
  }

  /* ---------- success ---------- */
  var successPage = $("[data-success-page]");
  if (successPage) {
    var qs = new URLSearchParams(window.location.search);
    var wanted = qs.get("order");
    var lastOrder = readJSON(ORDER_KEY, null);
    var order = null;
    if (lastOrder && (!wanted || lastOrder.id === wanted)) order = lastOrder;
    if (!order && wanted) {
      var all = readJSON(ORDERS_KEY, []);
      if (Array.isArray(all)) {
        for (var oi = 0; oi < all.length; oi++) {
          if (all[oi].id === wanted) { order = all[oi]; break; }
        }
      }
    }
    var card = $("[data-success-card]", successPage);
    var missing = $("[data-success-missing]", successPage);
    if (!order) {
      if (card) card.hidden = true;
      if (missing) missing.hidden = false;
    } else {
      if (card) card.hidden = false;
      if (missing) missing.hidden = true;
      var dateStr = order.date || "";
      try {
        dateStr = new Intl.DateTimeFormat(CFG.lang === "ar" ? "ar-EG" : "en-GB", {
          day: "numeric", month: "long", year: "numeric", hour: "2-digit", minute: "2-digit"
        }).format(new Date(order.date));
      } catch (e) {}
      var set = function (sel, val) { var el = $(sel, successPage); if (el) el.textContent = val; };
      set("[data-success-order]", order.id);
      set("[data-success-date]", dateStr);
      set("[data-success-payment]", order.paymentLabel || paymentLabel(order.payment));
      set("[data-success-total]", money(order.total) + " " + (order.currency || CFG.currency));
      var itemsEl = $("[data-success-items]", successPage);
      if (itemsEl) {
        itemsEl.innerHTML = (order.items || []).map(function (it) {
          var p = byId[String(it.id)] || { image: "", name: it.name, price: it.price, catAr: "", catEn: "" };
          return '<div class="checkout-item">' +
            '<span class="checkout-item__img">' + (p.image ? '<img src="' + esc((CFG.assetBase || "") + p.image) + '" alt="" width="92" height="92" loading="lazy">' : "") + '</span>' +
            '<span class="checkout-item__body"><span class="checkout-item__name">' + esc(it.name) + ' × ' + it.qty + '</span>' +
            '<span class="checkout-item__meta">' + money(it.price) + " " + esc(order.currency || CFG.currency) + '</span></span>' +
            '<span class="checkout-item__price">' + money(it.line || it.price * it.qty) + " " + esc(order.currency || CFG.currency) + '</span>' +
          '</div>';
        }).join("");
      }
      var waBtn = $("[data-success-wa]", successPage);
      if (waBtn) {
        var lines = [];
        if (CFG.lang === "ar") {
          lines.push("مرحبًا AMRIEKY،");
          lines.push("تم الدفع ✅ (أرفق صورة إيصال التحويل مع هذه الرسالة).");
          lines.push("رقم الطلب: " + order.id);
          lines.push("الاسم: " + (order.customer && order.customer.name || ""));
          lines.push("الخدمات:");
        } else {
          lines.push("Hi AMRIEKY,");
          lines.push("I've paid ✅ (please attach the transfer receipt screenshot to this message).");
          lines.push("Order number: " + order.id);
          lines.push("Name: " + (order.customer && order.customer.name || ""));
          lines.push("Services:");
        }
        (order.items || []).forEach(function (it) {
          lines.push("- " + it.name + " × " + it.qty + " — " + money(it.line || it.price * it.qty) + " " + (order.currency || CFG.currency));
        });
        lines.push((CFG.lang === "ar" ? "الإجمالي: " : "Total: ") + money(order.total) + " " + (order.currency || CFG.currency));
        lines.push((CFG.lang === "ar" ? "طريقة الدفع: " : "Payment method: ") + (order.paymentLabel || paymentLabel(order.payment)));
        lines.push((CFG.lang === "ar" ? "بيانات الجهاز: " : "Device details: ") + order.device);
        if (order.customer && order.customer.phone) lines.push((CFG.lang === "ar" ? "واتساب: " : "WhatsApp: ") + order.customer.phone);
        waBtn.href = "https://wa.me/" + CFG.whatsapp + "?text=" + encodeURIComponent(lines.join("\n"));
      }
    }
  }

  /* ---------- contact form ---------- */
  var contactForm = $("[data-contact-form]");
  if (contactForm) {
    contactForm.addEventListener("submit", function (e) {
      e.preventDefault();
      var name = $('[name="name"]', contactForm).value.trim();
      var phone = $('[name="phone"]', contactForm).value.trim();
      var subject = $('[name="subject"]', contactForm).value.trim();
      var message = $('[name="message"]', contactForm).value.trim();
      var errBox = $("[data-contact-error]", contactForm);
      var errName = $('[data-error-for="name"]', contactForm);
      var errMsg = $('[data-error-for="message"]', contactForm);
      if (errName) errName.textContent = name.length >= 2 ? "" : label("contact_required", "Please add your name and message first.");
      if (errMsg) errMsg.textContent = message.length >= 2 ? "" : label("contact_required", "Please add your name and message first.");
      if (name.length < 2 || message.length < 2) {
        if (errBox) {
          errBox.hidden = false;
          var txt = $("span", errBox);
          if (txt) txt.textContent = label("contact_required", "Please add your name and message first.");
        }
        return;
      }
      if (errBox) errBox.hidden = true;
      var lines = [];
      lines.push(CFG.lang === "ar" ? "مرحبًا AMRIEKY،" : "Hi AMRIEKY,");
      if (subject) lines.push((CFG.lang === "ar" ? "الموضوع: " : "Subject: ") + subject);
      if (name) lines.push((CFG.lang === "ar" ? "الاسم: " : "Name: ") + name);
      if (phone) lines.push((CFG.lang === "ar" ? "واتساب: " : "WhatsApp: ") + phone);
      lines.push("");
      lines.push(message);
      window.open("https://wa.me/" + CFG.whatsapp + "?text=" + encodeURIComponent(lines.join("\n")), "_blank", "noopener");
    });
  }

  /* ---------- FAQ accordion (close siblings) ---------- */
  $$(".faq-list, [data-faq-list]").forEach(function (list) {
    var items = $$(".faq-item", list);
    items.forEach(function (item) {
      item.addEventListener("toggle", function () {
        if (!item.open) return;
        items.forEach(function (other) { if (other !== item) other.open = false; });
      });
    });
  });

  /* ---------- reveal on scroll ---------- */
  if ("IntersectionObserver" in window && !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    var revealSelectors = ".section-head, .p-card, .cat-card, .bento-card, .guide-card, .post-card, .post-lead, .step, .timeline__item, .value-card, .price-group, .info-card, .faq-page__card, .cta-panel, .help-banner, .success-card";
    var revealEls = $$(revealSelectors);
    revealEls.forEach(function (el) { el.classList.add("reveal"); });
    var io = new IntersectionObserver(function (entries, obs) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        var el = entry.target;
        var siblings = el.parentElement ? Array.prototype.slice.call(el.parentElement.children).filter(function (c) { return c.classList && c.classList.contains("reveal"); }) : [];
        var idx = siblings.indexOf(el);
        el.style.transitionDelay = (idx > 0 ? Math.min(idx, 4) * 55 : 0) + "ms";
        el.classList.add("is-visible");
        obs.unobserve(el);
      });
    }, { threshold: 0.06, rootMargin: "0px 0px -30px 0px" });
    revealEls.forEach(function (el) { io.observe(el); });
  }

  /* ---------- init ---------- */
  updateBadge();
  document.addEventListener("amrikey:cart", function () {
    renderCartPage();
    renderCheckout();
  });
  window.addEventListener("storage", function (e) {
    if (e.key === CART_KEY) {
      updateBadge();
      renderCartPage();
      renderCheckout();
    }
  });
})();
