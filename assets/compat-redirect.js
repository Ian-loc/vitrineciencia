(() => {
  "use strict";
  const body = document.body;
  const targetPath = body?.dataset.redirectTarget || "";
  const allowed = new Set(["products.html", "analytics.html"]);
  if (!allowed.has(targetPath)) return;
  const target = new URL(targetPath, window.location.href);
  const incoming = new URLSearchParams(window.location.search);
  for (const [key, value] of incoming.entries()) {
    if (key !== "view") target.searchParams.set(key, value);
  }
  if (body.dataset.redirectView) target.searchParams.set("view", body.dataset.redirectView);
  target.hash = body.dataset.redirectHash ? body.dataset.redirectHash : window.location.hash;
  window.location.replace(target.href);
})();