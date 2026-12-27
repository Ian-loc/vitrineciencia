(() => {
  "use strict";

  const script = document.currentScript;
  const assetBase = new URL(".", script.src);
  const assetUrl = name => new URL(name, assetBase).href;

  if (!document.querySelector('link[href*="ux-v3.css"], link[data-atlas-style-bundle]')) {
    const link = document.createElement("link");
    link.rel = "stylesheet";
    link.href = assetUrl("ux-v3.css?v=20260827-3");
    const ecosystemStyles = [...document.querySelectorAll('link[rel="stylesheet"]')]
      .find(item => String(item.href || "").includes("ecosystem.css"));
    if (ecosystemStyles) ecosystemStyles.before(link);
    else document.head.appendChild(link);
  }

  if (document.querySelector("#product-catalog") && !document.querySelector('script[src*="product-ui-fixes.js"]')) {
    const productFixes = document.createElement("script");
    productFixes.src = assetUrl("product-ui-fixes.js?v=20260827-1");
    productFixes.defer = true;
    document.body.appendChild(productFixes);
  }

  const links = document.querySelector("#site-nav-links");
  const button = document.querySelector(".nav-toggle");
  const path = window.location.pathname.replace(/\/+$/, "/");
  const compact = window.matchMedia("(max-width: 960px)");
  let activeSection = "";
  if (path.includes("/investigacoes/")) activeSection = "investigacoes";
  else if (path.includes("/solucoes/")) activeSection = "solucoes";
  else if (
    path.endsWith("/sources.html") || path.endsWith("/products.html") ||
    path.endsWith("/products-list.html") || path.endsWith("/analytics.html") ||
    path.endsWith("/analytics-products.html") || path.includes("/registros/")
  ) activeSection = "catalogo";
  else if (path.endsWith("/about.html")) activeSection = "sobre";

  if (links) {
    links.querySelectorAll("[data-section]").forEach(anchor => {
      if (anchor.dataset.section !== activeSection) return;
      const normalize = url => url.pathname.replace(/index\.html$/, "");
      const isPage = normalize(new URL(anchor.href)) === normalize(new URL(window.location.href));
      anchor.setAttribute("aria-current", isPage ? "page" : "true");
    });
  }

  if (!button || !links) return;

  const close = () => {
    button.setAttribute("aria-expanded", "false");
    links.classList.remove("is-open");
  };

  button.addEventListener("click", () => {
    const open = button.getAttribute("aria-expanded") === "true";
    button.setAttribute("aria-expanded", String(!open));
    links.classList.toggle("is-open", !open);
  });

  links.addEventListener("click", event => {
    if (event.target.closest("a")) close();
  });

  document.addEventListener("keydown", event => {
    if (event.key !== "Escape" || !links.classList.contains("is-open")) return;
    close();
    if (button.closest(".site-nav").contains(document.activeElement)) button.focus();
  });

  document.addEventListener("click", event => {
    if (compact.matches && links.classList.contains("is-open") && !event.target.closest(".site-nav")) close();
  });

  compact.addEventListener("change", close);
  button.closest(".site-nav").dataset.navReady = "";
})();