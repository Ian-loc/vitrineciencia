// Regressões de descoberta: contagens, links de acesso e filtros compatíveis.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const root = path.resolve(__dirname, '..');
const read = name => fs.readFileSync(path.join(root, name), 'utf8');
const json = name => JSON.parse(read(name));
const context = vm.createContext({window:{}});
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
assert.deepEqual(modes('DR0010'), ['B','C','D']);
assert.deepEqual(modes('DR0139'), ['C','D']);
assert.deepEqual(modes('DR0011'), ['B','C']);
assert.deepEqual(modes('DR0136'), ['E']);
assert.deepEqual(modes('ausente'), []);
assert.equal(sourceAccess.destination(routesBySource.get('DR0011'), 'B').url, 'https://terrabrasilis.dpi.inpe.br/downloads/');
assert.equal(resources.filter(resource => modes(resource.resource_id).includes('C')).length, 6);
counts['home-access'] = resources.filter(resource => modes(resource.resource_id).some(mode => ['A','B'].includes(mode))).length;
for (const [id,value] of Object.entries(counts)) assert(home.includes(`id="${id}">${value}<`), `Contador ${id}`);
assert.equal(counts['home-access'], 46);
const products = json('data/data_products.json');
const distributionRoles = json('data/product_distribution_roles.json').routes;
const productLink = context.window.VitrineProductDataLink;
assert.equal(productLink(products.find(p => p.product_id === 'DP000864'), distributionRoles).access_url, 'https://portal.inmet.gov.br/dadoshistoricos');
assert.equal(productLink(products.find(p => p.product_id === 'DP000867'), distributionRoles).access_url, 'https://data.carbonmapper.org/');
assert.equal(productLink(products.find(p => p.product_id === 'DP000868'), distributionRoles).access_url, 'https://earthexplorer.usgs.gov/');
assert.equal(productLink(products.find(p => p.product_id === 'DP000862'), distributionRoles).distribution_id, 'DD000895');
assert.equal(productLink(products.find(p => p.product_id === 'DP000869'), distributionRoles).distribution_id, 'DD000909');
assert.equal(productLink(products.find(p => p.product_id === 'DP000870'), distributionRoles).distribution_id, 'DD000910');
assert.equal(productLink(products.find(p => p.product_id === 'DP000871'), distributionRoles).distribution_id, 'DD000911');
assert.equal(productLink(products.find(p => p.product_id === 'DP000872'), distributionRoles).distribution_id, 'DD000912');
assert.equal(productLink(products.find(p => p.product_id === 'DP000873'), distributionRoles).distribution_id, 'DD000915');
assert.equal(distributionRoles.DD000910.access_class, 'D');
assert.equal(distributionRoles.DD000916.access_class, 'D');
assert.equal(distributionRoles.DD000012.access_class, 'D');
assert.equal(distributionRoles.DD000013.access_class, 'D');
assert.equal(context.window.VitrineIsDataDownload(products.find(p => p.product_id === 'DP000873').distributions.find(d => d.distribution_id === 'DD000916'), distributionRoles), false);
for (const product of products) {
  const [path, anchor] = context.window.VitrineProductRecordLink(product).split('#');
  assert(read(`_site/${path}index.html`).includes(`id="${anchor}"`));
  for (const distribution of product.distributions) assert(distributionRoles[distribution.distribution_id]);
const distributionIds = products.flatMap(product => product.distributions.map(distribution => distribution.distribution_id)).sort();
assert.equal(distributionIds.length, 43);
assert.equal(new Set(distributionIds).size, 43);
assert.deepEqual(Object.keys(distributionRoles).sort(), distributionIds);
}

const labels = {'sources.html':'Explorar dados','products.html':'Dados detalhados','about.html':'Sobre a Vitrine','analytics.html':'Sobre o acervo'};
for (const filename of ['index.html','sources.html','products.html','products-list.html','analytics.html','analytics-products.html','about.html']) {
  const nav = read(filename).match(/id="site-nav-links">([\s\S]*?)<\/nav>/)[1];
  for (const [href,label] of Object.entries(labels)) assert(new RegExp(`href="${href}"[^>]*>${label}</a>`).test(nav), `${filename}: ${label}`);
}
console.log(`OK: contagens ${resources.length}/${products.length}/${counts['home-access']}, destinos de acesso, vocabulário agrupado e navegação consistentes`);
