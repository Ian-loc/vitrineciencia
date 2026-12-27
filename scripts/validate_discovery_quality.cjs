// Regressões de descoberta: contagens, links de acesso e filtros compatíveis.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const root = path.resolve(__dirname, '..');
const read = name => fs.readFileSync(path.join(root, name), 'utf8');
const json = name => JSON.parse(read(name));
const requests = new Map();
const context = vm.createContext({window:{}, fetch: async name => {
  requests.set(name, (requests.get(name) || 0) + 1);
  return {ok:true, json:async () => json(name)};
}});
vm.runInContext(read('assets/public-access.js'), context);
const access = context.window.VitrinePublicAccess;
const items = json('data/applied_priority_gate.json').items;
for (const item of items) {
  assert.equal(access(item).url, item.access_url);
  assert.equal(access(item).label, ['A','B'].includes(item.access_role) ? 'Acessar dados' : 'Acessar site');
}
assert.equal(access({access_role:'B',access_url:'javascript:alert(1)'}), null);
assert.equal(access({access_role:'B',documentation_url:'https://example.org/'}).label, 'Acessar site');
vm.runInContext(read('assets/source-discovery-v2.js').replace(/\n  initialize\(\);\n/, '\n'), context);
const sharedFetch = context.window.VitrineFetchJSON;
assert.equal(sharedFetch('data/access_routes.json'), sharedFetch('data/access_routes.json'));
assert.equal(requests.get('data/access_routes.json'), 1, 'A mesma consulta concorrente deve compartilhar a promessa');
const facets = context.window.VitrineSourceFacets;
const resources = json('data/data_resources.json');
const byId = id => resources.find(r => r.resource_id === id);
assert(facets.coverageMatches(byId('DR0002'), 'mg'));
assert(!facets.coverageMatches(byId('DR0002'), 'global'));
assert(facets.coverageMatches(byId('DR0002'), byId('DR0002').geographic_coverage));
assert(facets.informationMatches({data_product_types:'mapas | mapas raster | camadas geoespaciais'}, 'mapas'));
assert.equal(facets.informationCategories({data_product_types:'mapas | mapas raster | camadas geoespaciais'}).length, 1);
assert(facets.informationMatches({data_product_types:'camadas geoespaciais'}, 'camadas geoespaciais'));
for (const resource of resources) {
  assert(facets.coverageCategory(resource));
  assert(facets.informationCategories(resource).length > 0);
}
const home = read('_site/index.html');
const counts = {'home-sources':resources.length,'home-all-sources':resources.length,'home-products':json('data/data_products.json').length};
const sourceAccess = context.window.VitrineSourceAccess;
const routesBySource = sourceAccess.index(json('data/access_routes.json').routes);
const modes = id => Array.from(sourceAccess.modes(routesBySource.get(id) || []));

const sourceProvenance = context.window.VitrineSourceProvenance;
const sourceAccessSummary = context.window.VitrineSourceAccessSummary;
assert.ok(sourceProvenance && sourceAccessSummary, "Source provenance and access presentation helpers must be exposed");
// Copy the VM object into this realm before strict structural comparison.
assert.deepEqual({...sourceProvenance({owner_or_manager:"Rede X",official_identity:"Plataforma Y"})}, {
  label:"Vínculo institucional informado",value:"Rede X"
});
assert.equal(sourceProvenance({official_identity:"Plataforma Y"}), null, "Official identity alone must not be promoted to a responsibility statement");
assert.equal(facets.coverageCategory({geographic_coverage:"Global, including Brazil"}), "global");
assert.equal(facets.coverageCategory({geographic_coverage:"Minas Gerais, Brasil"}), "mg");
assert.ok(facets.informationCategories({data_product_types:"visualização interativa de financiamento"}).includes("indicadores"));
assert.ok(facets.informationCategories({data_product_types:"lista de espécies"}).includes("inventarios"));
assert.ok(facets.informationCategories({data_product_types:"conteúdo narrativo"}).includes("outros"));
const canonicalRoutes = json("data/access_routes.json").routes;
const routesForId = id => canonicalRoutes.filter(route => route.target_type === "resource" && route.record_id === id);
assert.deepEqual(modes("DR0039"), [], "A not-applicable software route must not be classified as E");
assert.ok(sourceAccessSummary({resource_id:"DR0014"}, routesForId("DR0014")).includes("Acesso não confirmado"));
assert.ok(sourceAccessSummary({resource_id:"DR0014"}, routesForId("DR0014")).includes("Rota verificada em 04/09/2026"));
assert.ok(sourceAccessSummary({resource_id:"DR0010"}, routesForId("DR0010")).includes("Rota verificada em 10/08/2026"));
assert.ok(sourceAccessSummary({resource_id:"DR0010"}, routesForId("DR0010")).toLowerCase().includes("atribui"));
assert.ok(sourceAccessSummary({resource_id:"DR0143"}, routesForId("DR0143")).includes("Rota verificada em 03/12/2026"));
assert.ok(sourceAccessSummary({resource_id:"DR0143"}, routesForId("DR0143")).includes("EROS"));
assert.ok(sourceAccessSummary({resource_id:"DR0039"}, routesForId("DR0039")).includes("Não se aplica diretamente a dados"));
assert.deepEqual(modes('DR0010'), ['B','C','D']);
assert.deepEqual(modes('DR0139'), ['C','D']);
assert.deepEqual(modes('DR0011'), ['B','C']);
assert.deepEqual(modes('DR0136'), ['E']);
assert.deepEqual(modes('ausente'), []);
assert.equal(sourceAccess.destination(routesBySource.get('DR0011'), 'B').url, 'https://terrabrasilis.dpi.inpe.br/downloads/');
assert.equal(resources.filter(resource => modes(resource.resource_id).includes('C')).length, 6);
counts['home-access'] = resources.filter(resource => modes(resource.resource_id).some(mode => ['A','B'].includes(mode))).length;
for (const [id,value] of Object.entries(counts)) assert(home.includes(`id="${id}">${value}<`), `Contador ${id}`);
assert.equal(counts['home-access'], 43);
const products = json('data/data_products.json');
const distributionRoles = json('data/product_distribution_roles.json').routes;
const productLink = context.window.VitrineProductDataLink;
assert.equal(productLink(products.find(p => p.product_id === 'DP000864'), distributionRoles).access_url, 'https://portal.inmet.gov.br/dadoshistoricos');
assert.equal(productLink(products.find(p => p.product_id === 'DP000867'), distributionRoles).access_url, 'https://data.carbonmapper.org/');
assert.equal(productLink(products.find(p => p.product_id === 'DP000868'), distributionRoles).access_url, 'https://earthexplorer.usgs.gov/');
assert.equal(productLink(products.find(p => p.product_id === 'DP000862'), distributionRoles), undefined);
for (const product of products) {
  const [path, anchor] = context.window.VitrineProductRecordLink(product).split('#');
  assert(read(`_site/${path}index.html`).includes(`id="${anchor}"`));
  for (const distribution of product.distributions) assert(distributionRoles[distribution.distribution_name]);
}

const labels = {'investigacoes/':'Investigações','sources.html':'Dados científicos','solucoes/':'Soluções e adaptação','about.html':'Sobre a Vitrine'};
for (const filename of ['index.html','sources.html','products.html','products-list.html','analytics.html','analytics-products.html','about.html']) {
  const nav = read(filename).match(/id="site-nav-links">([\s\S]*?)<\/nav>/)[1];
  for (const [href,label] of Object.entries(labels)) assert(new RegExp(`href="${href}"[^>]*>${label}</a>`).test(nav), `${filename}: ${label}`);
}

const productContext = vm.createContext({
  window: {
    matchMedia: () => ({matches:false}),
    addEventListener: () => {},
    VitrineProductRecordLink: () => "",
    VitrineIsDataDownload: () => false,
    VitrineProductDistributionRoles: {}
  },
  document: {
    querySelector: () => null,
    querySelectorAll: () => [],
    addEventListener: () => {},
    createElement: () => ({})
  },
  location: {search:"",pathname:"/products.html",hash:""},
  history: {replaceState: () => {}},
  URLSearchParams,
  Set, Map, Date, Math, Intl, console
});
vm.runInNewContext(read("assets/products.js"), productContext);
const productFacets = productContext.window.VitrineProductFacets;
assert.ok(productFacets, "Product facet helpers must be exposed for deterministic validation");
assert.deepEqual(Array.from(productFacets.supportCategories({spatial_support:"célula raster | polígono ou feição"})), ["grade","poligono"]);
assert.deepEqual(Array.from(productFacets.supportCategories({spatial_support:"desconhecido"})), ["desconhecido"]);
assert.deepEqual(Array.from(productFacets.supportCategories({spatial_support:""})), ["desconhecido"]);
assert.equal(productFacets.temporalBucket({temporal_resolution:"não se aplica"}), "nao_aplicavel");
assert.equal(productFacets.temporalBucket({temporal_resolution:"varia por dataset"}), "variavel");
assert.equal(productFacets.temporalBucket({temporal_resolution:""}), "desconhecida");
assert.equal(productFacets.spatialBucket({spatial_resolution:"30 m (grade do produto); suporte efetivo ~100 m; grade de análise 100 m"}), "variavel");
assert.equal(productFacets.spatialBucket({spatial_resolution:"250 m"}), "100m1km");
assert.equal(productFacets.spatialBucket({spatial_resolution:"não se aplica"}), "nao_aplicavel");
assert.equal(productFacets.spatialBucket({spatial_resolution:"consultar metadados do produto"}), "desconhecida");
assert.equal(productFacets.displayMetadata(""), "Não informado");
assert.equal(productFacets.displayMetadata("não se aplica"), "Não se aplica");
const canonicalProducts = JSON.parse(read("data/data_products.json"));
const dp001 = canonicalProducts.find(product => product.product_id === "DP000001");
const dp010 = canonicalProducts.find(product => product.product_id === "DP000010");
const dp868 = canonicalProducts.find(product => product.product_id === "DP000868");
assert.ok(dp001 && dp010 && dp868, "Canonical products used by the facet tests must exist");
assert.deepEqual(Array.from(productFacets.supportCategories(dp001)), ["grade","poligono"]);
assert.equal(productFacets.temporalBucket(dp010), "nao_aplicavel");
assert.equal(productFacets.temporalBucket(dp868), "por_aquisicao");
assert.equal(productFacets.spatialBucket(dp868), "variavel");

console.log(`OK: contagens ${resources.length}/${products.length}/${counts['home-access']}, destinos de acesso, vocabulário agrupado e navegação consistentes`);
