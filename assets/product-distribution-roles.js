(() => {
  "use strict";
  let roles = null;

  function apply() {
    if (!roles) return;
    document.querySelectorAll("[data-distribution-id]").forEach(card => {
      const distributionId = card.dataset.distributionId;
      const meta = roles.routes?.[distributionId];
      if (!meta) return;
      card.dataset.routeRole = meta.role;
      card.dataset.accessClass = meta.access_class;
    });
  }

  fetch("data/product_distribution_roles.json", {cache: "no-store"})
    .then(response => {
      if (!response.ok) throw new Error("route roles unavailable");
      return response.json();
    })
    .then(data => {
      roles = data;
      apply();
      if (document.body) new MutationObserver(apply).observe(document.body, {childList:true, subtree:true});
    })
    .catch(() => {});
})();
