(() => {
  "use strict";
  const https = value => /^https:\/\//i.test(String(value || ""));
  window.VitrinePublicAccess = item => {
    const url = https(item.access_url) ? item.access_url : (https(item.documentation_url) ? item.documentation_url : "");
    if (!url) return null;
    const primary = ["A", "B"].includes(item.access_role) && url === item.access_url;
    return {url, primary, label: primary ? "Acessar dados" : "Acessar site"};
  };
  window.VitrineDistributionRole = (distribution, roles) => {
    const id = String(distribution?.distribution_id || "").trim();
    return id ? (roles?.[id] || null) : null;
  };
  window.VitrineIsDataDownload = (distribution, roles) => {
    const metadata = window.VitrineDistributionRole(distribution, roles);
    return https(distribution?.access_url) && metadata?.role === "DISTRIBUTION" && metadata.access_class === "A";
  };
  window.VitrineProductRecordLink = product => product.resource_id && product.product_id
    ? "registros/" + encodeURIComponent(product.resource_id.toLowerCase()) + "/#" + encodeURIComponent(product.product_id.toLowerCase())
    : "";
  window.VitrineProductDataLink = (product, roles) => {
    const rank = {A: 0, B: 1, C: 2, D: 3, E: 4};
    const candidates = (product.distributions || []).map(distribution => {
      const metadata = window.VitrineDistributionRole(distribution, roles);
      return metadata ? {...distribution, ...metadata} : null;
    }).filter(distribution => distribution && https(distribution.access_url));
    candidates.sort((a, b) => (rank[a.access_class] ?? 99) - (rank[b.access_class] ?? 99) || String(a.distribution_id).localeCompare(String(b.distribution_id)));
    return candidates[0] || null;
  };
  const sourceRoles = {A: "direct_data", B: "data_page", C: "data_service", D: "viewer"};
  const supports = (route, mode) => route.status === "active" && https(route.url) && route.roles.includes(sourceRoles[mode]);
  function index(routes) {
    const sources = new Map();
    for (const route of routes) {
      if (route.target_type !== "resource") continue;
      if (!sources.has(route.record_id)) sources.set(route.record_id, []);
      sources.get(route.record_id).push(route);
    }
    return sources;
  }
  function modes(routes) {
    const available = Object.keys(sourceRoles).filter(mode => routes.some(route => supports(route, mode)));
    return available.length || !routes.some(route => route.primary && route.access_assessment === "E") ? available : ["E"];
  }
  function destination(routes, mode) {
    const matches = routes.filter(route => supports(route, mode));
    if (mode === "B") return matches.find(route => !route.roles.includes("official_site")) || matches[0];
    return matches.find(route => route.primary) || matches[0];
  }
  window.VitrineSourceAccess = {index, modes, destination};
})();
