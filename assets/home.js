(() => {
  "use strict";
  const norm = value => String(value || "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().trim();
  const split = value => String(value || "").split("|").map(item => item.trim()).filter(Boolean);
  const set = (id, value) => { const element = document.getElementById(id); if (element) element.textContent = value; };
  const https = value => /^https:\/\//i.test(String(value || ""));

  Promise.all([
    fetch("data/data_products.json").then(response => response.ok ? response.json() : Promise.reject()),
    fetch("data/data_resources.json").then(response => response.ok ? response.json() : Promise.reject()),
    fetch("data/access_routes.json", {cache: "no-store"}).then(response => response.ok ? response.json() : Promise.reject()),
    fetch("data/product_distribution_roles.json").then(response => response.ok ? response.json() : Promise.reject())
  ])
    .then(([products, resources, accessAudit, distributionRoles]) => {
      const sourceAccess = window.VitrineSourceAccess;
      const routesById = sourceAccess.index(accessAudit.routes);
      const confirmedDataAccess = resources.filter(resource =>
        sourceAccess.modes(routesById.get(resource.resource_id) || []).some(mode => mode === "A" || mode === "B")
      ).length;
      const freeCount = products.filter(product => product.distributions?.some(distribution =>
        distribution.free_download === "sim" && window.VitrineIsDataDownload(distribution, distributionRoles.routes)
      )).length;
      set("home-products", products.length);
      set("home-all-products", products.length);
      set("home-sources", resources.length);
      set("home-all-sources", resources.length);
      set("home-access", confirmedDataAccess);
      set("home-free", freeCount);

      document.querySelectorAll("[data-area]").forEach(card => {
        const area = norm(card.dataset.area);
        const count = products.filter(product => split(product.research_areas).some(value => norm(value) === area)).length;
        const target = card.querySelector("[data-area-count]");
        if (target) target.textContent = `${count} ${count === 1 ? "produto" : "produtos"}`;
      });
    })
    .catch(error => console.error("Falha ao inicializar a página inicial", error));
})();
