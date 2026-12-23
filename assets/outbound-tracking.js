/* Outbound click tracking (Patrick approved Dec 22, 2026).
   Fires GA4 event "outbound_click" for Book/Website/Directions/Call/referral
   and other external links, tagged with business, category, city, and page.
   Monthly per-business reporting: GA4 > Reports > Engagement > Events >
   outbound_click, broken down by the custom dimensions business_name,
   link_type, business_category, business_city (register those four as
   event-scoped custom dimensions in GA4 Admin > Custom definitions so they
   appear in reports). No counts exist until clicks are collected. */
(function () {
  var DEFAULT_CATEGORY = "";
  var DEFAULT_CITY = "Denver";
  function text(el) { return el ? (el.textContent || "").replace(/\s+/g, " ").trim() : ""; }
  function classify(a, href) {
    var t = text(a).toLowerCase(), h = href.toLowerCase();
    if (h.indexOf("tel:") === 0) return "call";
    if (h.indexOf("mailto:") === 0) return "email";
    if (h.indexOf("google.com/maps") > -1 || h.indexOf("maps.apple.com") > -1 || /\bdirections\b/.test(t)) return "directions";
    if ((a.rel || "").indexOf("sponsored") > -1 || h.indexOf("referpro") > -1 || /referral/.test(t) || /\/r\//.test(h)) return "referral";
    if (/studio site \/ booking|site \/ booking/.test(t)) return "website_booking";
    if (/\b(book|booking|reserve|schedule|appointment)\b/.test(t) || /book-now|booking/.test(h)) return "book";
    if (/\bwebsite\b|visit.*site|see it at/.test(t)) return "website";
    return "outbound";
  }
  document.addEventListener("click", function (e) {
    var a = e.target.closest ? e.target.closest("a[href]") : null;
    if (!a) return;
    var href = a.getAttribute("href") || "";
    var external = /^https?:\/\//i.test(href) && a.hostname && a.hostname !== location.hostname;
    if (!external && !/^(tel:|mailto:)/i.test(href)) return;
    var tagged = a.closest("[data-business-name]");
    var card = a.closest("article, .card, li");
    var heading = card ? card.querySelector("h2, h3, h4") : null;
    var cityEl = card ? card.querySelector(".city") : null;
    var eyebrow = document.querySelector(".eyebrow");
    var business = a.getAttribute("data-business-name") ||
      (tagged && tagged.getAttribute("data-business-name")) ||
      text(heading) ||
      ((document.querySelector("main[data-business-name]") || {}).dataset || {}).businessName ||
      text(document.querySelector("h1")) || a.hostname || "";
    var category = a.getAttribute("data-business-category") ||
      (tagged && tagged.getAttribute("data-business-category")) ||
      text(eyebrow) || DEFAULT_CATEGORY;
    var city = a.getAttribute("data-business-city") ||
      (tagged && tagged.getAttribute("data-business-city")) ||
      (cityEl ? text(cityEl).split("·")[0].trim() : "") || DEFAULT_CITY;
    var params = {
      business_name: business.slice(0, 100),
      link_type: a.getAttribute("data-link-type") || classify(a, href),
      business_category: category.slice(0, 100),
      business_city: city.slice(0, 100),
      page_path: location.pathname,
      link_url: href.slice(0, 500),
      link_text: text(a).slice(0, 100),
      outbound_domain: a.hostname || ""
    };
    if (typeof window.gtag === "function") window.gtag("event", "outbound_click", params);
    else { window.dataLayer = window.dataLayer || []; window.dataLayer.push(Object.assign({event: "outbound_click"}, params)); }
  }, true);
})();
