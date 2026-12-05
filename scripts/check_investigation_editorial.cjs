// Run against a built investigation with Playwright installed.
const { chromium } = require('playwright');
const assert = require('node:assert/strict');

const chapters = [
  ['.', {cena:50, observar:55, territorio:45, alcance:35}],
  ['fenomeno/', {processo:65, mecanismo:145, variacao:100, previsao:55}],
  ['impactos/', {exposicao:80, grupos:145, medidas:65, evidencia:85, decisao:60}],
  ['caso-lavras/', {pergunta:50, ler:60, padrao:80, interpretar:175, decidir:65}],
  ['dados-orbitais/', {orientacao:45, fonte:85, qualidade:90, contexto:65}]
];

async function check() {
  const base = process.argv[2] || 'http://127.0.0.1:8000/investigacoes/ilhas-de-calor/';
  const browser = await chromium.launch();
  try {
    for (const width of [390, 1440]) {
      const page = await browser.newPage({viewport:{width, height:920}});
      for (const [route, limits] of chapters) {
        await page.goto(new URL(route, base).href);
        const blocks = await page.locator('[data-editorial-box]').evaluateAll(nodes =>
          nodes.map(node => {
            const prose = Array.from(node.querySelectorAll('p, li, dd'))
              .filter(el => !el.closest('.eyebrow, .story-card-kicker, .story-data-facts, figcaption, nav'));
            const words = prose.reduce((sum, el) => sum + (el.textContent.trim().match(/\S+/gu) || []).length, 0);
            return [node.dataset.editorialBox, words];
          }));
        const roles = blocks.map(([name]) => name);
        if (route === 'dados-orbitais/') {
          assert(roles.includes('fonte'), 'Falta o produto utilizado');
          const expected = ['orientacao', ...roles.filter(name => name === 'fonte'), 'qualidade'];
          if (roles.includes('contexto')) expected.push('contexto');
          assert.deepEqual(roles, expected);
        } else assert.deepEqual(roles, Object.keys(limits));
        for (const [name, words] of blocks) assert(words > 0 && words <= limits[name], route + name + ': ' + words);
        assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1), route + ' excede a largura');
        console.log(width, route, blocks.map(([name, count]) => name + '=' + count).join(' '));
      }
      await page.close();
    }
  } finally { await browser.close(); }
}
check().catch(error => { console.error(error); process.exitCode = 1; });
