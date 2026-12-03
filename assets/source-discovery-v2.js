(() => {
  "use strict";

  const ACCESS_ORDER = ["A", "B", "C", "D", "E"];
  const ACCESS_LABELS = {
    A: "Arquivos para baixar",
    B: "Página de dados",
    C: "API ou serviço de dados",
    D: "Visualização ou consulta",
    E: "Acesso a confirmar"
  };

  const THEMES = window.VitrineDiscoveryVocabulary?.phenomena || [];
  const TECHNOLOGIES = window.VitrineDiscoveryVocabulary?.technologies || [];

  const splitValues = value => String(value || "").split("|").map(item => item.trim()).filter(Boolean);
  const flexNorm = value => String(value || "")
    .normalize("NFD").replace(/[\u0300-\u036f]/g, "")
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, " ")
    .trim()
    .replace(/\s+/g, " ");
  const THEME_BY_KEY = new Map(THEMES.map(theme => [theme.key, theme]));
  const THEME_BY_NORM = new Map(THEMES.flatMap(theme => [[flexNorm(theme.key), theme], [flexNorm(theme.label), theme]]));
  const themeForQuery = value => THEME_BY_KEY.get(String(value || "")) || THEME_BY_NORM.get(flexNorm(value)) || null;
  const flexibleContains = (haystack, needle) => {
    const words = new Set(flexNorm(haystack).split(" ").filter(Boolean));
    const tokens = flexNorm(needle).split(" ").filter(Boolean);
    return !tokens.length || tokens.every(token => words.has(token));
  };
  const scientificText = resource => [
    resource.resource_name, resource.acronym, resource.official_identity, resource.description,
    resource.research_areas, resource.keywords, resource.data_product_types,
    resource.academic_uses, resource.geographic_coverage, resource.data_sources
  ].join(" ");
  const termMatches = (text, term) => {
    const haystack = ` ${flexNorm(text)} `;
    const needle = ` ${flexNorm(term)} `;
    return needle.length > 2 && haystack.includes(needle);
  };
  const themeMatches = (resource, key) => {
    const theme = themeForQuery(key);
    if (!theme) return flexibleContains(searchText(resource), key);
    const text = scientificText(resource);
    return theme.terms.some(term => termMatches(text, term));
  };
  const technologyText = resource => [resource.resource_name,resource.acronym,resource.keywords,resource.data_sources,resource.data_formats,resource.data_product_types,resource.visualization_types,resource.access_protocols,resource.access_conditions,resource.programmatic_access].join(" ");
  const technologyMatches = (resource, key) => {
    if (!key) return true;
    const technology = TECHNOLOGIES.find(item => item.key === key);
    return technology ? technology.terms.some(term => termMatches(technologyText(resource),term)) : false;
  };
  const queryMatches = (resource, value) => {
    const raw = String(value || "").trim();
    const theme = themeForQuery(raw);
    return !raw || (theme ? themeMatches(resource,theme.key) : flexibleContains(searchText(resource),raw));
  };

  // Agrupamentos de descoberta; descrições e ressalvas originais ficam nos cards.
  const COVERAGE_LABELS = {
    global: "Global", brasil: "Brasil — nacional", mg: "Minas Gerais", amazonia: "Amazônia",
    americas: "Américas / América do Sul", eua: "Estados Unidos", outro: "Outros territórios"
  };
  const INFORMATION_GROUPS = [
    ["mapas", "Mapas e camadas geoespaciais", /mapa|camada|raster|vetoria|poligono|mosaico|geometr/],
    ["imagens", "Imagens e produtos de sensoriamento", /imagem|imagens|dossel|missoes/],
    ["series", "Séries e medições", /serie|medic|observa|fluxo|telemetria|meteorolog|climatolog/],
    ["indicadores", "Indicadores e estatísticas", /indicador|estatistic|ranking|tendencia|visualizacao interativa de financiamento/],
    ["inventarios", "Inventários, cadastros e registros", /inventario|cadastro|registro|ocorrencia|checklist|lista|especie|taxonomia|amostra|parcela|horizonte|perfil|traits|abundancia/],
    ["alertas", "Alertas e detecções", /alerta|detecc|foco|risco de fogo/],
    ["modelos", "Modelos, projeções e simulações", /modelo|projec|simulac|reanalise|trajetoria|variaveis bioclimaticas/],
    ["catalogos", "Catálogos, metadados e arquivos", /metadado|dataset|arquivo|pacote|repositorio|link|software/],
    ["relatorios", "Relatórios e documentação", /relatorio|estudo|bibliograf|citac|metodolog|descric/],
    ["paineis", "Painéis e consultas", /painel|grafico|visualiza|consulta/]
  ];
  const INFORMATION_LABELS = Object.fromEntries(INFORMATION_GROUPS.map(([key, label]) => [key, label]));
  INFORMATION_LABELS.outros = "Outras informações";
  const coverageCategory = resource => {
    const text = flexNorm(resource.geographic_coverage);
    if (text.includes("global")) return "global";
    if (text.includes("minas gerais")) return "mg";
    if (text.includes("estados unidos")) return "eua";
    if (text.includes("america")) return "americas";
    if (text.startsWith("regional") && text.includes("amazonia")) return "amazonia";
    if (text.includes("brasil") || text.includes("brazil")) return "brasil";
    return "outro";
  };
  const informationCategories = resource => [...new Set(splitValues(resource.data_product_types).map(value => {
    const text = flexNorm(value);
    return INFORMATION_GROUPS.find(([, , pattern]) => pattern.test(text))?.[0] || "outros";
  }))];
  const coverageMatches = (resource, value) => !value || (COVERAGE_LABELS[value]
    ? coverageCategory(resource) === value : resource.geographic_coverage === value);
  const informationMatches = (resource, value) => !value || (INFORMATION_LABELS[value]
    ? informationCategories(resource).includes(value) : splitValues(resource.data_product_types).includes(value));
  window.VitrineSourceFacets = {coverageCategory, informationCategories, coverageMatches, informationMatches, themeMatches, technologyMatches, queryMatches};

  const sourceAccess = window.VitrineSourceAccess;
  let verifiedRoutes = null;
  let informationSelect = null;
  let accessSelect = null;
  let themeSelect = null;
  let technologySelect = null;
  let productCounts = new Map();

  const routesFor = resource => verifiedRoutes?.get(resource.resource_id) || [];
  const accessModes = resource => sourceAccess.modes(routesFor(resource));
  const accessMatches = (resource, value = accessSelect?.value || "") => !value || accessModes(resource).includes(value);
  window.VitrineSourceFacets.accessMatches = accessMatches;

  function addAccessLink(container, label, url, external = true) {
    const link = document.createElement("a");
    link.className = "action-secondary";
    link.href = url;
    link.textContent = label;
    if (external) {
      link.target = "_blank";
      link.rel = "noopener noreferrer";
    }
    container.appendChild(link);
  }

  function decorateAccess(card, resource) {
    const routes = routesFor(resource);
    const modes = accessModes(resource);
    const actions = card.querySelector(".card-actions");
    const labels = {
      A: "Arquivos para baixar",
      B: "Abrir página de dados",
      C: "Ver API ou serviço",
      D: "Abrir visualização ou consulta",
      E: "Consultar situação do acesso"
    };
    const urls = new Set();
    for (const mode of modes) {
      const route = sourceAccess.destination(routes, mode);
      if (!route?.url) continue;
      const url = mode === "C" ? `${recordUrl(resource)}#acesso-tecnico` : route.url;
      if (urls.has(url)) continue;
      const customLabel = ["A", "D", "E"].includes(mode) &&
        !["Acessar dados", "Abrir visualizador ou página de consulta"].includes(route.label) ? route.label : null;
      addAccessLink(actions, customLabel || labels[mode], url, mode !== "C");
      urls.add(url);
    }

    if (!actions.children.length) {
      const site = routes.find(route => route.status === "active" && route.roles.includes("official_site") && /^https:\/\//i.test(route.url || ""));
      if (site) addAccessLink(actions, "Abrir site oficial", site.url);
    }
    actions.hidden = !actions.children.length;

    if (modes.length) return modes.map(mode => ACCESS_LABELS[mode]).join(" · ");
    return verifiedRoutes ? "Acesso ainda não descrito" : "Informação de acesso indisponível";
  }

  function populateDerivedSelect(select, entries, emptyLabel, labels = {}) {
    const current = select.value;
    select.innerHTML = `<option value="">${emptyLabel}</option>`;
    entries
      .filter(([, count]) => count > 0)
      .sort((a, b) => {
        const ai = ACCESS_ORDER.indexOf(a[0]);
        const bi = ACCESS_ORDER.indexOf(b[0]);
        if (ai !== -1 || bi !== -1) return (ai === -1 ? 999 : ai) - (bi === -1 ? 999 : bi);
        return String(labels[a[0]] || a[0]).localeCompare(String(labels[b[0]] || b[0]), "pt-BR");
      })
      .forEach(([value, count]) => {
        const option = new Option(`${labels[value] || value} (${count})`, value);
        option.dataset.label = labels[value] || value;
        select.add(option);
      });
    if (current && ![...select.options].some(option => option.value === current)) {
      const option = new Option(`${labels[current] || current} (0)`, current);
      option.dataset.label = labels[current] || current;
      select.add(option);
    }
    select.value = current;
  }

  function restoreAccessFilter(value) {
    if (!verifiedRoutes || !Object.hasOwn(ACCESS_LABELS, value)) {
      accessSelect.value = "";
      return;
    }
    if (![...accessSelect.options].some(option => option.value === value)) {
      const label = ACCESS_LABELS[value];
      const option = new Option(`${label} (0)`, value);
      option.dataset.label = label;
      accessSelect.add(option);
    }
    accessSelect.value = value;
  }

  function addDerivedActiveFilters(information, access) {
    if (!els.activeFilters) return;
    els.activeFilters.querySelectorAll("[data-derived-filter]").forEach(node => node.remove());
    const items = [];
    if (information.value) items.push(["information", `Informação: ${information.selectedOptions[0]?.dataset.label || information.value}`, information]);
    if (access.value) items.push(["access", `Acesso: ${access.selectedOptions[0]?.dataset.label || ACCESS_LABELS[access.value] || access.value}`, access]);
    items.forEach(([key, label, select]) => {
      const button = document.createElement("button");
      button.type = "button";
      button.dataset.derivedFilter = key;
      button.setAttribute("aria-label", `Remover ${label}`);
      button.innerHTML = `${label.replace(/[&<>"']/g, char => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#039;"}[char]))} <b aria-hidden="true">×</b>`;
      button.addEventListener("click", () => {
        select.value = "";
        apply();
        select.focus();
      });
      els.activeFilters.appendChild(button);
    });
    if (items.length) els.activeFilters.hidden = false;
  }

  async function loadProductCounts() {
    try {
      const response = await fetch("data/data_products.json");
      if (!response.ok) throw new Error("Catálogo de produtos indisponível");
      const products = await response.json();
      productCounts = new Map();
      products.forEach(product => productCounts.set(product.resource_id,(productCounts.get(product.resource_id)||0)+1));
    } catch (error) {
      productCounts = new Map();
      console.error("Falha ao carregar a associação entre fontes e produtos",error);
    }
  }

  function decorateCards() {
    const byId = new Map(all.map(resource => [resource.resource_id, resource]));
    document.querySelectorAll("#list .card[data-resource-id]").forEach(card => {
      if (card.querySelector(".discovery-facts")) return;
      const resource = byId.get(card.dataset.resourceId);
      if (!resource) return;
      const description = card.querySelector(".description");
      const actions = card.querySelector(".card-actions");
      const recordAction = card.querySelector(".record-detail-actions");
      const chips = card.querySelector(".chips");
      const provenance = resource.owner_or_manager || resource.official_identity || "Não informada";
      if (!card.querySelector(".provenance-line") && description) {
        const line = document.createElement("p");
        line.className = "provenance-line";
        const strong = document.createElement("strong");
        strong.textContent = "Responsável: ";
        line.append(strong, document.createTextNode(provenance));
        description.insertAdjacentElement("afterend", line);
      }
      if (chips) chips.classList.add("source-topic-chips");
      const facts = document.createElement("dl");
      facts.className = "discovery-facts";
      [
        ["O que oferece", resource.data_product_types || "Não informado"],
        ["Território", resource.geographic_coverage || "Não informado"],
        ["Como acessar", decorateAccess(card, resource)]
      ].forEach(([label, value]) => {
        const item = document.createElement("div");
        const dt = document.createElement("dt");
        const dd = document.createElement("dd");
        dt.textContent = label;
        dd.textContent = value;
        item.append(dt, dd);
        facts.appendChild(item);
      });
      if (recordAction) recordAction.insertAdjacentElement("beforebegin", facts);
      else if (actions) actions.insertAdjacentElement("beforebegin", facts);
      if (!card.querySelector(".source-products-summary")) {
        const count = productCounts.get(resource.resource_id) || 0;
        const summary = document.createElement("div");
        summary.className = "source-products-summary";
        const text = document.createElement("span");
        text.textContent = count ? `${count} ${count === 1 ? "produto com ficha individual" : "produtos com ficha individual"} na Vitrine` : "Nenhum produto com ficha individual cadastrado na Vitrine";
        summary.appendChild(text);
        if (count) {
          const link = document.createElement("a");
          link.href = `products.html?source=${encodeURIComponent(resource.resource_id)}`;
          link.textContent = "Ver produtos desta fonte";
          summary.appendChild(link);
        }
        if (facts.parentNode) facts.insertAdjacentElement("afterend",summary);
      }
    });
  }

  function syncDerivedUrl() {
    const params = new URLSearchParams(location.search);
    informationSelect.value ? params.set("information", informationSelect.value) : params.delete("information");
    accessSelect.value ? params.set("access", accessSelect.value) : params.delete("access");
    const query = params.toString();
    history.replaceState(null, "", `${location.pathname}${query ? `?${query}` : ""}${location.hash}`);
  }

  function baseMatches(resource, exclude = "") {
    const rawQuery = els.q.value.trim();
    const queryTheme = themeForQuery(rawQuery);
    const queryMatch = !rawQuery || (queryTheme ? (exclude === "theme" || themeMatches(resource,queryTheme.key)) : flexibleContains(searchText(resource),rawQuery));
    return queryMatch &&
      (!els.scope.value || resource._scope?.brazil_scope_class === els.scope.value) &&
      (!els.area.value || splitValues(resource.research_areas).includes(els.area.value)) &&
      (!els.brazil.value || resource.covers_brazil === els.brazil.value) &&
      (!els.download.value || resource.free_download === els.download.value) &&
      (!els.programmatic.value || resource.programmatic_access === els.programmatic.value) &&
      (exclude === "coverage" || coverageMatches(resource,els.coverage.value)) &&
      (exclude === "information" || informationMatches(resource,informationSelect.value)) &&
      (exclude === "access" || accessMatches(resource,accessSelect.value)) &&
      (exclude === "technology" || technologyMatches(resource,technologySelect.value)) &&
      (!els.format.value || splitValues(resource.data_formats).includes(els.format.value)) &&
      (!els.evidence.value || resource.academic_evidence_type === els.evidence.value);
  }

  function refreshPrimaryFacets() {
    const coverageCounts = new Map();
    all.filter(resource => baseMatches(resource, "coverage")).forEach(resource => {
      const value = coverageCategory(resource);
      if (value) coverageCounts.set(value, (coverageCounts.get(value) || 0) + 1);
    });
    populateDerivedSelect(els.coverage, [...coverageCounts.entries()], "Todos os territórios", COVERAGE_LABELS);

    const informationCounts = new Map();
    all.filter(resource => baseMatches(resource, "information")).flatMap(resource => informationCategories(resource)).forEach(value => {
      informationCounts.set(value, (informationCounts.get(value) || 0) + 1);
    });
    populateDerivedSelect(informationSelect, [...informationCounts.entries()], "Todos os tipos de informação", INFORMATION_LABELS);

    const accessCounts = new Map();
    all.filter(resource => baseMatches(resource, "access")).forEach(resource => {
      for (const mode of accessModes(resource)) {
        accessCounts.set(mode, (accessCounts.get(mode) || 0) + 1);
      }
    });
    populateDerivedSelect(accessSelect, [...accessCounts.entries()], "Todas as formas de acesso", ACCESS_LABELS);

    if (themeSelect) {
      const current = themeSelect.value;
      const themeCounts = THEMES.map(theme => [theme, all.filter(resource => baseMatches(resource,"theme") && themeMatches(resource,theme.key)).length]);
      themeSelect.innerHTML = '<option value="">Todos os fenômenos e processos</option>';
      themeCounts.filter(([, count]) => count > 0).forEach(([theme, count]) => themeSelect.add(new Option(`${theme.label} (${count})`, theme.key)));
      if (current && ![...themeSelect.options].some(option => option.value === current)) {
        const theme = themeForQuery(current);
        themeSelect.add(new Option(`${theme?.label || current} (0)`, theme?.key || current));
      }
      themeSelect.value = themeForQuery(current)?.key || current;
    }
    if (technologySelect) {
      const current = technologySelect.value;
      const technologyCounts = TECHNOLOGIES.map(technology => [technology,all.filter(resource => baseMatches(resource,"technology") && technologyMatches(resource,technology.key)).length]);
      technologySelect.innerHTML = '<option value="">Qualquer tecnologia ou infraestrutura</option>';
      technologyCounts.filter(([,count])=>count>0).forEach(([technology,count])=>technologySelect.add(new Option(`${technology.label} (${count})`,technology.key)));
      if(current && ![...technologySelect.options].some(option=>option.value===current)) technologySelect.add(new Option(`${TECHNOLOGIES.find(x=>x.key===current)?.label||current} (0)`,current));
      technologySelect.value=current;
    }
  }

  function apply(syncUrl = true) {
    if (!informationSelect || !accessSelect || !all.length) return;
    filter(syncUrl);
    decorateCards();
    refreshPrimaryFacets();
  }

  async function loadVerifiedAccess() {
    try {
      const response = await fetch("data/access_routes.json");
      if (!response.ok) throw new Error("Rotas de acesso indisponíveis");
      verifiedRoutes = sourceAccess.index((await response.json()).routes);
    } catch (error) {
      accessSelect.disabled = true;
      console.error("Falha ao carregar as rotas de acesso", error);
    }
  }

  async function initialize() {
    informationSelect = document.querySelector("#information");
    accessSelect = document.querySelector("#access-role");
    themeSelect = document.querySelector("#source-theme-shortcut");
    technologySelect = els.technology;
    if (!informationSelect || !accessSelect || !technologySelect || !all.length) {
      window.setTimeout(initialize, 60);
      return;
    }

    await Promise.all([loadVerifiedAccess(),loadProductCounts()]);

    refreshPrimaryFacets();
    const params = new URLSearchParams(location.search);
    const legacyInformation = params.get("information");
    if (legacyInformation && !INFORMATION_LABELS[legacyInformation] && all.some(resource => splitValues(resource.data_product_types).includes(legacyInformation))) {
      informationSelect.add(new Option(legacyInformation, legacyInformation));
    }
    if ([...els.coverage.options].some(option => option.value === params.get("coverage"))) els.coverage.value = params.get("coverage") || "";
    if ([...informationSelect.options].some(option => option.value === params.get("information"))) informationSelect.value = params.get("information") || "";
    restoreAccessFilter(params.get("access"));
    if ([...technologySelect.options].some(option => option.value === params.get("technology"))) technologySelect.value = params.get("technology") || "";

    [informationSelect, accessSelect, technologySelect].forEach(element => element.addEventListener("change", () => window.setTimeout(() => apply(), 0)));
    document.addEventListener("vitrine:sources-filtered", () => { decorateCards(); refreshPrimaryFacets(); });
    window.addEventListener("popstate", () => window.setTimeout(() => {
      const current = new URLSearchParams(location.search);
      informationSelect.value = [...informationSelect.options].some(option => option.value === current.get("information")) ? (current.get("information") || "") : "";
      restoreAccessFilter(current.get("access"));
      technologySelect.value = [...technologySelect.options].some(option => option.value === current.get("technology")) ? (current.get("technology") || "") : "";
      filter(false);
    }, 0));

    filter(false);
    decorateCards();
    new MutationObserver(decorateCards).observe(els.list, {childList:true});
  }

  initialize();
})();
