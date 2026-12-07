const $ = selector => document.querySelector(selector);
const split = value => String(value || "").split("|").map(item => item.trim()).filter(Boolean);
const esc = value => String(value ?? "").replace(/[&<>"']/g, char => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#039;"}[char]));
const countValues = values => values.filter(value => value !== null && value !== undefined && value !== "").reduce((counts, value) => {
  counts[value] = (counts[value] || 0) + 1;
  return counts;
}, {});
const sorted = counts => Object.entries(counts).sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0], "pt-BR"));
const pt = window.VitrinePTBR || {};
const identity = value => value;
const labelArea = pt.labelArea || identity;
const labelStatus = pt.labelStatus || identity;
const labelTerm = pt.labelTerm || identity;
const localKindLabels = {
  dataset:"Conjunto de dados", dataset_series:"Série de conjuntos de dados",
  data_service:"Serviço de dados", catalog:"Catálogo", federated_catalog:"Catálogo federado",
  indicator_family:"Família de indicadores", map_layer_collection:"Coleção de camadas cartográficas",
  software_output:"Saída de software"
};
const labelKind = value => localKindLabels[value] || (pt.labelKind ? pt.labelKind(value) : value);
const sourceCharts = ["#chart-areas", "#chart-programmatic", "#chart-brazil", "#chart-evidence", "#chart-formats", "#chart-visualizations"];
const productCharts = ["#product-chart-areas", "#product-chart-kinds", "#product-chart-brazil", "#product-chart-temporal", "#product-chart-support", "#product-chart-formats", "#product-chart-access"];

function bars(target, entries, labeler, noun) {
  const element = $(target);
  if (!element) return;
  const max = Math.max(1, ...entries.map(([, count]) => count));
  element.innerHTML = "<div class='bars' role='list'>" + entries.map(([rawLabel, count]) => {
    const label = labeler(rawLabel);
    return "<div class='bar-row' role='listitem'><div class='bar-label'><span>" + esc(label) + "</span><strong>" + count + "</strong></div><div class='bar-track' role='img' aria-label='" + esc(label) + ": " + count + " " + esc(noun) + "'><span aria-hidden='true' style='width:" + ((count / max) * 100) + "%'></span></div></div>";
  }).join("") + "</div>";
  element.setAttribute("aria-busy", "false");
}

function summary(target, items) {
  const element = $(target);
  if (!element) return;
  element.innerHTML = items.map(([label, value]) => "<div><strong>" + value + "</strong><span>" + esc(label) + "</span></div>").join("");
  element.setAttribute("aria-busy", "false");
}

function showError(section, summaryTarget, chartTargets, title) {
  const target = $(summaryTarget);
  if (target) target.setAttribute("aria-busy", "false");
  chartTargets.forEach(selector => { const element = $(selector); if (element) element.setAttribute("aria-busy", "false"); });
  const container = $(section);
  if (container) container.insertAdjacentHTML("afterbegin", "<div class='empty' role='alert'><h3>" + esc(title) + "</h3><p>Atualize a página para tentar novamente.</p></div>");
}

async function initSources() {
  try {
    const response = await fetch("data/data_resources.json");
    if (!response.ok) throw new Error("Falha ao carregar as fontes.");
    const all = await response.json();
    const peerReviewed = all.filter(resource => resource.academic_evidence_type === "artigo revisado por pares").length;
    const denominator = $("#source-denominator");
    if (denominator) denominator.textContent = "Base: " + all.length + " registros de fonte (DR).";
    summary("#summary", [
      ["Fontes catalogadas", all.length],
      ["Áreas de pesquisa", new Set(all.flatMap(resource => split(resource.research_areas))).size],
      ["Com API ou acesso automatizado", all.filter(resource => resource.programmatic_access === "sim").length],
      ["Com dados para o Brasil", all.filter(resource => ["sim", "parcial"].includes(resource.covers_brazil)).length],
      ["Com artigo revisado por pares", peerReviewed]
    ]);
    bars("#chart-areas", sorted(countValues(all.flatMap(resource => split(resource.research_areas)))), labelArea, "associações fonte–área");
    bars("#chart-programmatic", sorted(countValues(all.map(resource => resource.programmatic_access))), labelStatus, "fontes");
    bars("#chart-brazil", sorted(countValues(all.map(resource => resource.covers_brazil))), labelStatus, "fontes");
    bars("#chart-evidence", sorted(countValues(all.map(resource => resource.academic_evidence_type))), identity, "fontes");
    const ignored = new Set(["formatos variados", "varia", "visualização web"]);
    const formats = all.flatMap(resource => split(resource.data_formats).map(value => value.split(";")[0].trim())).filter(value => value && !ignored.has(value.toLowerCase()));
    bars("#chart-formats", sorted(countValues(formats)).slice(0, 14), identity, "ocorrências em fontes");
    bars("#chart-visualizations", sorted(countValues(all.flatMap(resource => split(resource.visualization_types)))), labelTerm, "ocorrências em fontes");
  } catch (error) {
    showError("#fontes", "#summary", sourceCharts, "Falha ao carregar a visão de fontes");
  }
}

function distributions(product) {
  return Array.isArray(product.distributions) ? product.distributions : [];
}

async function initProducts() {
  try {
    const response = await fetch("data/data_products.json");
    if (!response.ok) throw new Error("Falha ao carregar os produtos.");
    const all = await response.json();
    const sources = new Set(all.map(product => product.resource_id).filter(Boolean));
    const areas = new Set(all.flatMap(product => split(product.research_areas)));
    const distributionCount = all.reduce((sum, product) => sum + distributions(product).length, 0);
    const formats = all.flatMap(product => distributions(product).flatMap(item => split(item.format)));
    const access = all.flatMap(product => distributions(product).map(item => item.access_protocol || item.access_tool).filter(Boolean));
    const withTemporal = all.filter(product => String(product.temporal_coverage || "").trim()).length;
    const withSpatial = all.filter(product => String(product.spatial_resolution || "").trim()).length;
    const denominator = $("#product-denominator");
    if (denominator) denominator.textContent = "Base: " + all.length + " produtos (DP) e " + distributionCount + " distribuições (DD).";
    summary("#product-summary", [
      ["Produtos catalogados", all.length],
      ["Fontes representadas", sources.size],
      ["Distribuições documentadas", distributionCount],
      ["Áreas de pesquisa", areas.size],
      ["Com dados para o Brasil", all.filter(product => ["sim", "parcial"].includes(product.covers_brazil)).length],
      ["Informação temporal registrada", withTemporal],
      ["Informação de resolução espacial registrada", withSpatial]
    ]);
    bars("#product-chart-areas", sorted(countValues(all.flatMap(product => split(product.research_areas)))).slice(0, 18), labelArea, "associações produto–área");
    bars("#product-chart-kinds", sorted(countValues(all.map(product => product.product_kind))), labelKind, "produtos");
    bars("#product-chart-brazil", sorted(countValues(all.map(product => product.covers_brazil))), labelStatus, "produtos");
    bars("#product-chart-temporal", sorted(countValues(all.map(product => product.temporal_resolution))).slice(0, 12), identity, "produtos");
    bars("#product-chart-support", sorted(countValues(all.map(product => product.spatial_support))).slice(0, 12), identity, "produtos");
    bars("#product-chart-formats", sorted(countValues(formats)).slice(0, 14), identity, "ocorrências em distribuições");
    bars("#product-chart-access", sorted(countValues(access)).slice(0, 14), identity, "rotas de distribuição");
  } catch (error) {
    showError("#produtos", "#product-summary", productCharts, "Falha ao carregar a visão de produtos");
  }
}

Promise.all([initSources(), initProducts()]);