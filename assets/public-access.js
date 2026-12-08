(() => {
  "use strict";
  const https = value => /^https:\/\//i.test(String(value || ""));
  window.VitrinePublicAccess = item => {
    const url = https(item.access_url) ? item.access_url : (https(item.documentation_url) ? item.documentation_url : "");
    if (!url) return null;
    const primary = ["A", "B"].includes(item.access_role) && url === item.access_url;
    return {url, primary, label: primary ? "Acessar dados" : "Acessar site"};
  };
  window.VitrineDistributionRole = (distribution, roles) =>
    distribution?.distribution_id ? (roles?.[distribution.distribution_id] || null) : null;

  window.VitrineIsDataDownload = (distribution, roles) => {
    const role = window.VitrineDistributionRole(distribution, roles);
    return https(distribution?.access_url) && role?.access_class === "A" && role?.role === "DISTRIBUTION";
  };

  window.VitrineProductRecordLink = product => product.resource_id && product.product_id
    ? `registros/${encodeURIComponent(product.resource_id.toLowerCase())}/#${encodeURIComponent(product.product_id.toLowerCase())}`
    : "";

  window.VitrineProductDataLink = (product, roles) => {
    const priority = {A: 0, B: 1, C: 2, D: 3, E: 4};
    const viewerPriority = {
      VIEWER_PORTAL: 0,
      VIEWER_SERVICE: 1,
      METADATA_SERVICE: 2,
      DOCUMENTATION_METADATA: 3,
      SOFTWARE_DOCUMENTATION: 4
    };
    const candidates = (product.distributions || [])
      .filter(distribution => https(distribution.access_url))
      .map(distribution => {
        const role = window.VitrineDistributionRole(distribution, roles);
        return role ? {...distribution, role: role.role, access_class: role.access_class, action: role.action} : null;
      })
      .filter(Boolean);
    candidates.sort((a, b) => {
      const byClass = priority[a.access_class] - priority[b.access_class];
      if (byClass) return byClass;
      if (a.access_class === "D") return (viewerPriority[a.role] ?? 9) - (viewerPriority[b.role] ?? 9);
      return 0;
    });
    return candidates[0];
  };

  const sourceRoles = {A: "direct_data", B: "data_page", C: "data_service", D: "viewer"};
  const supports = (route, mode) =>
    route.status === "active" && https(route.url) && route.roles.includes(sourceRoles[mode]);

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
    const primary = routes.find(route => route.primary);
    if (primary?.status === "not_applicable") return available;
    return available.length || primary?.access_assessment !== "E" ? available : ["E"];
  }

  function destination(routes, mode) {
    const matches = routes.filter(route => supports(route, mode));
    // A dedicated data page is more useful than a general portal.
    if (mode === "B") return matches.find(route => !route.roles.includes("official_site")) || matches[0];
    return matches.find(route => route.primary) || matches[0];
  }

  window.VitrineSourceAccess = {index, modes, destination};
})();
