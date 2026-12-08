# Estado do workflow — Vitrine Ciência

**Atualização:** 4 de dezembro de 2026 (`America/Sao_Paulo`)

## Programa contínuo de reconstrução — quatro entregas sequenciais

**Autoridade de produção no início do ciclo:** `main` em `109ead157544d613ec55b01eda8196d2c80fe586`.  
**Branch única de integração:** `reconcile/catalog-discovery-editorial-2026-12-04`.

1. **Entrega 1 — dados e contratos:** em execução. Reconciliar 64 DR / 25 DP / 43 DD, 199 rotas, matrizes, proveniência, versões, classificação DD e validadores. Não avançar até todos os gates passarem.
2. **Entrega 2 — interface funcional:** não iniciada. Fontes e produtos permanecem páginas distintas e complementares; navegação agrupada, vínculos bidirecionais, vocabulário único, filtros e comparação.
3. **Entrega 3 — conteúdo científico/editorial:** não iniciada. Aplicar o padrão editorial, preservar limites científicos e explicar fenômenos por evidências, não por scripts.
4. **Entrega 4 — QA e publicação:** não iniciada. Build, validadores, QA visual, acessibilidade, smoke, integração e verificação pós-deploy.

A automação horária Vitrine Site Delivery foi atualizada para continuar este mesmo fluxo, sempre na branch indicada e sem abrir branches concorrentes. Se uma entrega não fechar, a próxima execução retoma o mesmo gate. Não alterar `main` diretamente.

### Retomada de 08/12/2026 — Entrega 1

Produção observada: `d26a481fca05174a5976c1561b128523eaa56a98` (build, QA e smoke aprovados nos runs 47985932915, 47985932896 e 47985991232). PR #307 observado em `eb9abe53a3ab2484c068da5a5fb236c08b43502e`, com conflito de integração, build aprovado e QA cancelado (47398298760 e 47398298682). As validações de 04/12 são históricas, não comprovam o novo gate.

Unidade: corrigir independência entre prioridade P0 e cobertura territorial, sem alterar CSVs ou quarentena. Critério: domínio de cobertura válido em P0, restrições P1–P3 preservadas, regressões explícitas no validador e política/schema/contrato coerentes. Próximo passo: confirmar CI do novo SHA e reconciliar seletivamente a divergência com main, preservando as decisões editoriais posteriores. Entrega 1 permanece aberta; não iniciar Entrega 2.

### Estado material da Entrega 1

**Estado físico da branch candidata (não publicado):** 64 fontes, 25 produtos, 43 distribuições; 199 rotas (156 de recurso e 43 DD), 8 versões promovidas e 64 declarações de proveniência. Validadores de dados e proveniência aprovados no run 47348611151; gate integral ainda pendente. As contagens de 59/18/33 abaixo descrevem a produção anterior à integração, não a branch candidata.


- PR #306 já está integrado na `main`; seus documentos 110 entidades/176 rotas são o snapshot de 03/12.
- PR #305 permanece como doador seletivo de semântica e padrão editorial; não será integrado integralmente.
- A branch source-product é doadora dos registros promovidos; não será integrada integralmente.
- A branch de reconciliação já contém a baseline candidata 64/25/43, 199 rotas, mapa de papéis por DD ID, matrizes 132/199, schema auxiliar, vocabulário de áreas científicas harmonizado e correções dos validadores.
- A validação completa do workflow ainda está pendente. A Entrega 1 não está concluída; a Entrega 2 não começou.
- A produção `main` permanece em 59/18/33 até a aprovação e integração do PR da reconciliação.

Detalhes e evidências: `docs/audits/CATALOG_RECONCILIATION_AUDIT_2026-12-04.md`.


## Retomada de 04/12/2026 — integração da padronização do catálogo

Baseline verificado: `1d110fabd315e2e23a38baa24f8c9361b8bd3c9e`. Build/deploy [47184704008](https://github.com/Ian-loc/vitrineciencia/actions/runs/47184704008), QA visual [47184704083](https://github.com/Ian-loc/vitrineciencia/actions/runs/47184704083) e smoke [47184813416](https://github.com/Ian-loc/vitrineciencia/actions/runs/47184813416) concluídos com sucesso.

- PR #306: pacote exclusivamente documental, 110 entidades e 176 rotas, sem alteração das autoridades canônicas. Contratos e vocabulário são propostas de apresentação, não certificação externa nem implementação.
- PR #305: implementação parcial de apresentação do catálogo, com conflitos em relação ao modelo editorial de quatro etapas já integrado. Reconciliar depois da revisão documental, preservar o runtime atual e submeter novamente a build e QA.
- Manter os dois mapas municipais publicados, a sequência Na vida real → Como funciona → O que os dados mostram → De onde vêm os dados e o acesso direto aos capítulos. Não publicar figuras radiais sem validação de fonte, suporte e interpretação.
- Integration Registry, conectores, harvesting e API continuam fora do caminho crítico. Nenhum dado canônico foi alterado neste pacote.

## Atualização de 03/12/2026 — entrega do novo site

**Estado canônico:** `main` após integração dos PRs #291–#299; consultar o HEAD diretamente no GitHub.

**Concluído nesta sequência:**
1. Reorganização física do repositório — PR #291 integrado; estrutura documental, arquivo de protótipos e separação de materiais fora do runtime.
2. Arquitetura técnica e informacional — PR #292 integrado; HTML/CSS/JavaScript, build Python, Playwright, GitHub Actions e GitHub Pages; mapa de páginas, navegação, modelo de conteúdo e contrato de busca/filtros.
3. Auditoria dos produtos orbitais de Lavras — PR #293 integrado; inventário de produtos efetivamente processados, candidatos, suporte espacial e lacunas de catálogo.

**Etapa concluída:** reconciliação de MapBiomas e Landsat/USGS. DR0010 foi corrigido para a Coleção 11; DR0143, DP000868 e DD000906–DD000908 identificam o produtor USGS, o produto Landsat ST e suas rotas EarthExplorer/Earth Engine. ECOSTRESS continua candidato, não produto comprovadamente usado na execução V3.

**Fundação de interface concluída:** PR #296 integrado em `7abcc5a582118bc31f55952f2718b6570008bd61`. Navegação global, índice `/investigacoes/`, hub `/investigacoes/ilhas-de-calor/`, camada CSS editorial, allowlist, sitemap, validação, Playwright visual QA e smoke foram adicionados. O QA do PR passou em desktop, tablet e mobile; revisão de código não encontrou achados.

**Conteúdo científico:** o PR #299 integrou os capítulos do fenômeno, dos dados orbitais e do caso de Lavras. O mapa térmico municipal foi reexportado a partir do GeoTIFF da execução V3, com escala gráfica, CRS, legenda NoData e conferência de cobertura.

**Estado de publicação:** o catálogo (59 DR, 18 DP, 33 DD) e 59 fichas individuais permanecem publicados. O índice, o hub e os três capítulos de investigações estão publicados. PR #289 foi encerrado sem merge e sua branch permanece apenas como referência para reaproveitamento seletivo.

**Auditoria dos ativos visuais:** `docs/audits/INVESTIGATION_VISUAL_ASSET_AUDIT_LAVRAS_2026-12-03.md`. O mapa municipal de cobertura e uso da terra foi reexportado com a legenda nominal da Coleção 11. A revisão dos gráficos e mapas radiais segue a auditoria. O checklist registra ausência de rasters de drone, suporte insuficiente por parcela, 10 zonas radiais térmicas com baixo suporte e 6 pares de faixas sobrepostas. Os gráficos originais de composição exibem códigos sem nomes de classes. Os gráficos térmicos por parcela não podem ser usados como médias representativas de 1 ha.

**Sitemap:** o smoke pós-deploy de PR #296 detectou que o gerador v2 sobrescrevia o sitemap sem as novas rotas. PR #298 corrigiu o último escritor (`build_record_pages_v2.py`) e foi integrado em `91188da0fff5caafbdc83cfeb6e0339b3ff88d7c`; o smoke pós-deploy passou, confirmando as rotas no sitemap publicado.

**Sequência obrigatória da entrega:**
1. Repositório — **concluído** (PR #291).
2. Arquitetura técnica e da informação — **concluída** (PR #292).
3. Auditoria dos produtos orbitais — **concluída** (PR #293).
4. Reconciliação com o catálogo e fontes oficiais — **concluída** (MapBiomas C11 e Landsat/USGS).
5. Estrutura visual, componentes e templates — **concluída** (PR #296).
6. Índice e hub de investigação — **concluídos** (PR #296).
7. Conteúdo científico: fenômeno, dados orbitais e estudo de caso — **capítulos publicados** (PR #299); revisão e publicação das figuras em andamento.
8. Interações, navegação contextual, acessibilidade e refinamentos.
9. QA funcional, científico, responsivo e de acessibilidade; publicação e smoke pós-deploy.

**Automação:** tarefa horária ativa até a verificação do site completo em produção. Cada execução deve implementar uma unidade verificável, sem criar branches concorrentes ou repetir etapas concluídas; desativar a própria tarefa apenas após os critérios de aceite estarem comprovados na `main` e no site publicado.

## Autoridade operacional

`main` no GitHub é a autoridade canônica do estado público.

Runtime corrente: `HEAD` validado de `main`. O checkpoint público 58 anterior ao v2 está preservado em `docs/milestones/checkpoints/CHECKPOINT_PUBLIC_58_2026-10-09.md`.

## Estado publicado

- 59 registros `DR`;
- 18 produtos detalhados `DP`;
- 33 distribuições `DD`;
- na terminologia física dos validadores: **59 fontes, 18 produtos e 33 distribuições**;
- 59 páginas individuais;
- índice e hub de investigações em `/investigacoes/`;
- read model público agregado e JSON individual por registro;
- descoberta temática/facetada;
- expansão histórica 135/843/876 preservada em quarentena.

O marco histórico `VITRINE_STATIC_51_STABLE` continua válido como checkpoint do núcleo 51, mas **não é mais a descrição suficiente do runtime público atual**. O estado público vigente é o catálogo 59 com páginas individuais.

A fase ativa é a **entrega do novo site**, atualmente na produção e validação do conteúdo científico, após a conclusão do repositório, arquitetura, auditoria orbital, reconciliação do catálogo e fundação de interface. QA/QC e manutenção do catálogo publicado permanecem requisitos contínuos. A expansão automática/em lote permanece **pausada**; inclusões pontuais exigem instrução humana explícita e gate curatorial.

## Estado das frentes

### A. WEB estática — OPERACIONAL

Objetivo: manter um catálogo público estável, compreensível e independente da disponibilidade de APIs externas.

Concluído:

- descoberta tema-first;
- filtros controlados;
- distinção de papéis de acesso;
- 59 páginas de registro;
- JSONs públicos;
- canonical/sitemap;
- QA estrutural e visual;
- smoke do deploy.

Concluído no ciclo WEB v2:

- cards de `sources.html` simplificados na origem;
- redundância entre card e página individual reduzida;
- página do registro organizada em cinco blocos;
- informação científica do recurso separada visualmente da curadoria;
- renderer migrado para o modelo público v2 sem alterar URLs;
- fichas individuais compactadas em acesso, proveniência e curadoria;
- cards detalhados simplificados para triagem;
- comparador convertido em matriz de diferenças;
- impressão/PDF normalizada por stylesheet dedicado.

Rotas de acesso canônicas: **concluídas** em `data/access_routes.json`.

Versões/coleções e proveniência estruturada: **baseline canônico implementado** em `data/offering_versions.json` e `data/provenance_statements.json`. Próxima frente: curadoria seletiva dos papéis e identidades que hoje permanecem agrupados.

### B. Modelo público v2 — BASELINE CONCLUÍDO

Status: **read model v2 e renderer HTML v2 implementados; v1 preservado como compatibilidade temporária**.

Concluído nesta primeira etapa:

- `schema/public-record-v2.json`;
- transformação determinística v1→v2;
- `record` e `resource` separados;
- 18 produtos migrados para `offerings`;
- 33 distribuições preservadas como `access_routes`;
- seis versões promovidas (incluindo Dynamic World V1 e Landsat Collection 2 Level-2) e doze resumos preservados sem promoção automática;
- 59 declarações de responsabilidade preservadas; agentes ainda não individualizados;
- validador de compatibilidade v1/v2;
- publicação paralela dos JSONs v2;
- renderer HTML baseado no v2;
- cinco blocos públicos nas 59 páginas;
- tipo público atribuído explicitamente ao recurso, não ao DR.

Contrato alvo:

```
CatalogRecord
  └── resource
        ├── offerings
        ├── versions
        ├── access_routes
        ├── agents/provenance
        └── references
```

A página `/registros/dr####/` permanece persistente.

Critérios de aceite:

- registro e recurso separados semanticamente;
- tipo público atribuído ao recurso;
- rotas de acesso explicitamente tipadas;
- versões distinguíveis quando materialmente relevantes;
- proveniência com papéis;
- nenhuma regressão nas 59 URLs;
- geração HTML/JSON do mesmo objeto.

### B2. Rotas de acesso canônicas — CONCLUÍDO

Autoridade: `data/access_routes.json`.

Contrato: `schema/access-routes-v1.json`.

Estado material:

- 59 recursos com exatamente uma rota principal;
- A=2/B=40/C=0/D=14/E=3;
- 143 rotas no nível dos recursos;
- 33 distribuições identificadas como DD;
- referências/evidências separadas de access routes;
- read model v2 consome a autoridade sem inferência no renderer.

### B3. Versões e proveniência — BASELINE CONCLUÍDO

- resumos legados de versão não geram automaticamente entidades Version;
- versões promovidas possuem autoridade em `data/offering_versions.json`;
- proveniência textual possui autoridade em `data/provenance_statements.json`;
- cadeias institucionais não são convertidas automaticamente em Agents;
- `agents[]` fica reservado à resolução curatorial de identidade e papel.

### C. Integration Registry — FUTURO CONTROLADO (fora do caminho crítico do novo site)

Status: planejado; não iniciado em `main`.

Deverá registrar por integração:

- provedor/recurso;
- tecnologia;
- endpoint;
- autenticação;
- licença e restrições;
- forma de paginação;
- identificadores externos;
- frequência/TTL;
- estado operacional;
- prioridade de automação.

Casos piloto prioritários já estudados incluem Carbon Mapper REST/STAC, RESOLVE/Earth Engine, GSN e produtos com acesso contratado.

### D. Conectores e harvesting — FUTURO CONTROLADO

Status: não implementado.

Ordem recomendada de conectores:

1. STAC/STAC API;
2. CKAN;
3. OGC API e serviços OGC relevantes;
4. ArcGIS REST;
5. REST/GraphQL específicos;
6. fluxos manuais quando não houver API adequada.

Todo pipeline deverá seguir:

`fetch → raw/staging → normalize → deduplicate → classify → validate → diff → curation gate → publish`

Nenhum item descoberto por API entra automaticamente no catálogo público.

### E. API Vitrine — FUTURO

Status: contrato conceitual apenas.

Primeiro endpoint de leitura proposto:

`GET /api/v1/records/{resource_id}`

A API deve servir o mesmo modelo que alimenta o HTML/JSON estático.

Atualização sob demanda deverá ser assíncrona e limitada por freshness/TTL, cooldown e rate limits. Abrir uma página não deve equivaler a uma chamada obrigatória ao provedor.

## Ordem de execução recomendada — via API/federação

Esta ordem descreve exclusivamente a evolução futura da via API/federação; não substitui a sequência de entrega do novo site registrada no início deste documento.

1. documentação e estado canônico — **concluído**;
2. read model `public-record-v2` paralelo — **concluído**;
3. renderer v2 e estrutura de cinco blocos — **concluído**;
4. simplificar cards e eliminar redundância/guardrails desnecessários — **concluído**;
5. rotas de acesso canônicas — **concluído**;
6. versões e proveniência estruturadas — **concluído no nível conservador de baseline**;
7. Integration Registry — **próximo marco da trilha futura, após a prioridade corrente**;
8. pilotos de conectores;
9. pipeline de harvesting;
10. API de leitura;
11. revalidação assíncrona e observabilidade.

## Regras que não mudam

- dados científicos permanecem, em regra, no provedor;
- a Vitrine não cria página por arquivo/asset;
- API, viewer e documentação não são automaticamente produtos científicos;
- HTTP 200 não comprova acesso a dados;
- ausência de evidência não vira “não”;
- release histórica não é reescrita;
- harvesting não publica automaticamente;
- falha externa não derruba a superfície pública.

## Documentos operacionais

- estado: `docs/project/PROJECT_STATE.md`;
- arquitetura WEB/API: `docs/architecture/web/WEB_API_EVOLUTION_PLAN.md`;
- páginas v1: `docs/architecture/contracts/PUBLIC_RECORD_PAGES_V1.md`;
- direção científica: `docs/project/PROJECT_SCIENTIFIC_DIRECTION.md`;
- seleção: `docs/policies/SELECTION_AND_COVERAGE_POLICY.md`;
- checkpoint atual: `docs/milestones/checkpoints/CHECKPOINT_PUBLIC_58_2026-10-09.md`.


### Fase 2 — modelo editorial e experiência narrativa (03/12/2026)

**Entregue nesta unidade:**
1. Padrão editorial v1.1 com quatro etapas narrativas e camada transversal de aprofundamento.
2. Limites de extensão e profundidade por etapa.
3. Regras para fotografias, diagramas, gráficos, mapas e legendas.
4. Regras de interatividade permitida, acessibilidade e rastreabilidade das fontes/produtos.
5. Template editorial reutilizável.
6. Protótipo funcional de navegação com quatro etapas aplicado às páginas publicadas da investigação de Lavras.

**Sequência pública do piloto:** Na vida real → Como funciona → O que os dados mostram → De onde vêm os dados. A navegação global e as URLs existentes foram preservadas; a ordem interna foi corrigida para que a demonstração venha antes da rastreabilidade.

**Pendente para a etapa seguinte:** aplicar os limites de extensão ao texto integral dos capítulos, revisar cada figura/legenda contra o padrão e realizar teste de compreensão com usuários que não participaram da produção. Esta entrega não declara a revisão integral do conteúdo científico concluída.
