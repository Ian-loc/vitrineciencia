(() => {
  "use strict";
  const set = (id, value) => {
    const element = document.getElementById(id);
    if (element) element.textContent = String(value);
  };

  Promise.all([
    fetch("data/data_resources.json").then(response => response.ok ? response.json() : Promise.reject(new Error("Fontes indisponíveis"))),
    fetch("data/data_products.json").then(response => response.ok ? response.json() : Promise.reject(new Error("Produtos indisponíveis"))),
    fetch("data/access_routes.json", {cache: "no-store"}).then(response => response.ok ? response.json() : Promise.reject(new Error("Rotas de acesso indisponíveis")))
  ]).then(([resources, products, access]) => {
    const resourceIds = new Set(resources.map(resource => resource.resource_id));
    const accessibleIds = new Set(
      (access.routes || [])
        .filter(route =>
          route.target_type === "resource" &&
          route.status === "active" &&
          /^https:\/\//i.test(String(route.url || "")) &&
          Array.isArray(route.roles) &&
          route.roles.some(role => role === "direct_data" || role === "data_page") &&
          resourceIds.has(route.record_id)
        )
        .map(route => route.record_id)
    );

    set("home-sources", resources.length);
    set("home-all-sources", resources.length);
    set("home-products", products.length);
    set("home-access", accessibleIds.size);
  }).catch(error => {
    // The static build stamps the last validated counts into the page.
    console.warn("Não foi possível atualizar os números do catálogo; mantendo os valores publicados.", error);
  });
})();