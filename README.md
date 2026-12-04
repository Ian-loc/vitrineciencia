# Vitrine Ciência

**Catálogo científico curado para descobrir, compreender e acessar dados relevantes aos socioecossistemas brasileiros.**

Site público: https://ian-loc.github.io/vitrineciencia/  
Repositório canônico: https://github.com/Ian-loc/vitrineciencia

## Instituições vinculadas ao projeto

<p><img src="assets/institutions/ufla.png" alt="Universidade Federal de Lavras" height="80"> &nbsp; <img src="assets/institutions/ppg-ecologia-aplicada-ufla.png" alt="Programa de Pós-Graduação em Ecologia Aplicada da UFLA" height="80"> &nbsp; <img src="assets/institutions/fapemig.png" alt="FAPEMIG" height="80"></p>

- **UFLA:** instituição-sede.
- **Programa de Pós-Graduação em Ecologia Aplicada da UFLA:** programa acadêmico associado.
- **LEMAG — Laboratório de Ecologia de Ecossistemas e Mudanças Ambientais Globais:** unidade de pesquisa da UFLA, listada pelo [Departamento de Ecologia e Conservação](https://dec.ufla.br/setores-funcionais/65-setores).
- **FAPEMIG:** agência de fomento.

O LEMAG é identificado textualmente nas páginas públicas. O repositório não contém um arquivo isolado de seu logotipo oficial; não foi criado nem adaptado um símbolo. Os três logotipos disponíveis são aplicados conforme a [identidade institucional](docs/governance/INSTITUTIONAL_IDENTITY.md).

Aplicação dos logos: [identidade institucional](docs/governance/INSTITUTIONAL_IDENTITY.md).  

## Estado público e reconciliação — 4 de dezembro de 2026

A autoridade canônica é o repositório `Ian-loc/vitrineciencia`; a branch `main` representa o estado público corrente. Planilhas, Drive, worktrees, documentos externos e conversas são auxiliares ou espelhos e não substituem o estado materializado no GitHub.

O estado publicado em `main` permanece em 59 DR, 18 DP e 33 DD até a integração desta reconciliação. A branch `reconcile/catalog-contracts-2026-12-04` contém a baseline candidata de 64 DR, 25 DP e 43 DD; ela ainda não foi publicada. Checkpoints históricos preservam SHAs específicos; o README não fixa o head móvel do projeto.

A baseline candidata contém:

- **64 registros públicos `DR####`**;
- **25 produtos detalhados `DP######`**;
- **43 distribuições `DD######`**;
- **64 páginas individuais** em `/registros/dr####/`;
- read model v2 em `/data/v2/public_records.json` e JSON individual por registro;
- read model v1 mantido temporariamente em `/data/public_records.json` para compatibilidade;
- descoberta pública por fenômeno/processo, território, tipo de informação e forma de acesso;
- build estático, QA visual e smoke pós-deploy automatizados.

Mudanças públicas são aceitas somente após build/validação, QA visual quando aplicável e smoke pós-deploy. O checkpoint anterior ao modelo v2 está em `docs/milestones/checkpoints/CHECKPOINT_PUBLIC_58_2026-10-09.md`.

O núcleo histórico `DR0001–DR0051` permanece preservado e semanticamente auditado. A baseline candidata contém 13 entradas pós-core, `DR0136–DR0148`; até a integração, `main` continua publicando as oito entradas `DR0136–DR0143`. A expansão histórica **135/843/876** continua preservada em `data/quarantine/v1.0.0-expanded/` e não retorna automaticamente à superfície pública.

## O que a Vitrine é hoje

A Vitrine é uma **camada de descoberta, curadoria e encaminhamento**. Ela não pretende copiar integralmente os catálogos externos nem hospedar todos os arquivos científicos.

A experiência pública segue, em termos funcionais:

**pergunta científica → fenômeno/processo/território/tipo de informação → registro da Vitrine → dados/produtos descritos quando existentes → forma de acesso → provedor/proveniência → documentação**

A unidade pública persistente é o **Registro da Vitrine** (`DR####`). Cada registro agrega as informações que a Vitrine conhece sobre um recurso externo, seus produtos, coleções, versões, distribuições, serviços, visualizadores e documentos, sem criar automaticamente uma nova página para cada item técnico.

O contrato público corrente é `schema/public-record-v2.json`. Ele separa explicitamente o **Registro da Vitrine** do **Recurso catalogado** descrito por esse registro. O v1 permanece temporariamente publicado como camada de compatibilidade e regressão.

A experiência pública combina duas rotas: **descobrir dados** no catálogo e **compreender investigações** que relacionam perguntas, fenômenos, evidências e limitações. O índice de investigações (`/investigacoes/`) e o primeiro hub científico (`/investigacoes/ilhas-de-calor/`) já estão publicados. A investigação de Lavras reúne capítulos sobre o fenômeno, os dados orbitais e o estudo de caso. O [capítulo Caso Lavras](https://ian-loc.github.io/vitrineciencia/investigacoes/ilhas-de-calor/caso-lavras/) inclui os mapas municipais Landsat e MapBiomas, com fontes e limites de interpretação.

## Dados e autoridades materiais

O schema físico legado permanece:

```
DR####  →  DP######  →  DD######
registro    produto      distribuição
```

Esse arranjo existe para compatibilidade, rastreabilidade e reprodução; não é a ontologia final do projeto.

As principais autoridades materiais são:

- `data/data_resources.csv`;
- `data/data_products.csv`;
- `data/product_distributions.csv`;
- `data/static_core_51_progress.json` — tipagem semântica do núcleo 51;
- `data/static_core_51_access_audit.json` — acesso A–E do núcleo;
- `data/post_core_access_audit.json` — acesso A–E das oito entradas pós-core;
- `data/brazil_scope_priorities.json` — papel territorial;
- `data/applied_priority_gate.json` — casos aplicados P1–P6;
- `data/access_routes.json` — autoridade canônica de rotas estruturais de acesso;
- `data/product_distribution_roles.json` — classificação funcional de cada DD, indexada por `distribution_id`;
- `data/offering_versions.json` — versões/coleções explicitamente promovidas;
- `data/provenance_statements.json` — declarações de responsabilidade preservadas sem parsing automático;
- scripts de build e validação.

Na baseline candidata de 64 registros, a classificação das rotas principais de recurso é **A=2, B=43, C=0, D=15, E=4**. Isso não mede qualidade científica; descreve o tipo de acesso principal verificado. Serviços programáticos secundários podem existir mesmo quando a rota principal é B ou D. Em Explorar dados, cada fonte é encontrada por todas as formas de acesso documentadas em suas rotas de recurso ativas. A contagem da página inicial considera fontes únicas com arquivos ou página de dados.

A prioridade territorial da baseline candidata é **P0=23, P1=25, P2=14, P3=2**.

## Cliente web atual

O cliente público é deliberadamente simples:

- HTML, CSS e JavaScript estáticos;
- geração e validação em Python;
- publicação por GitHub Pages;
- GitHub Actions para build, QA visual e smoke;
- sem framework frontend obrigatório;
- sem backend necessário para leitura;
- conteúdo essencial das páginas de registro disponível sem depender de APIs externas.

As superfícies principais são:

- `index.html` — entrada e orientação temática;
- `investigacoes/` — índice de investigações e hub científico de Lavras;
- `sources.html` — descoberta dos 64 registros da baseline candidata;
- `products.html` — subconjunto de 25 itens detalhados e 43 distribuições;
- `/registros/dr####/` — página persistente de cada registro;
- `analytics.html` e páginas auxiliares — composição e método do acervo.

A impressão das fichas preserva destinos de acesso, documentação e referências com suas URLs. As explicações de proveniência e curadoria também permanecem disponíveis no PDF.

Os cards de resultados funcionam como instrumentos de descoberta e triagem. A ficha técnica foi removida deles; a página individual concentra interpretação, produtos, limitações e acesso.

## Evolução planejada: modelo público v2 e API

O modelo público v2 e o renderer das páginas individuais já estão implementados. A estrutura lógica corrente é:

**Registro da Vitrine → Recurso catalogado → oferta científica → versão/coleção → forma de acesso**

com proveniência, evidência e curadoria como dimensões transversais.

As rotas de acesso possuem autoridade em `data/access_routes.json`. Versões promovidas e declarações de proveniência também foram separadas em autoridades próprias, sem transformar automaticamente resumos ou cadeias institucionais em entidades. Na via futura de API/federação, o próximo milestone planejado é o Integration Registry; essa frente não bloqueia a entrega do site. A federação seguirá o princípio:

**federado na origem; indexado localmente na descoberta; descentralizado no acesso aos dados**.

O comportamento planejado é **static-first / stale-while-revalidate**:

1. HTML e JSON estáticos respondem imediatamente;
2. uma camada futura avalia a atualidade do registro;
3. se necessário, agenda atualização assíncrona no provedor;
4. respostas externas entram em staging e normalização;
5. validação, comparação e curadoria antecedem qualquer promoção;
6. falha externa nunca impede a leitura do snapshot público.

Um endpoint futuro conceitual é `GET /api/v1/records/{resource_id}`. Ele **não está implementado em produção**.

Também não estão implementados em `main`: Integration Registry executável, harvesting automático, conectores STAC/CKAN/OGC/REST/GraphQL, fila de refresh, `HarvestRun`, `AccessCheck`, `CurationDecision`, backend serverless ou PostgreSQL.

O planejamento corrente está consolidado em `docs/architecture/web/WEB_API_EVOLUTION_PLAN.md`.

## Release científica v1.0.0

A release histórica permanece imutável e reproduzível:

- GitHub Release: https://github.com/Ian-loc/vitrineciencia/releases/tag/v1.0.0
- Zenodo: https://zenodo.org/records/22130831
- DOI: https://doi.org/10.5281/zenodo.22130831
- commit congelado: `27c545554f406b940662777e3f053e939ef3588c`

A release histórica não representa automaticamente o catálogo vivo atual.

## Documentação e organização do repositório

- [Índice da documentação](docs/README.md);
- [Arquitetura do repositório](docs/architecture/REPOSITORY_STRUCTURE_2026-12-03.md);

## Documentação canônica

- estado material: `docs/project/PROJECT_STATE.md`;
- execução e próximos gates: `docs/project/WORKFLOW_STATUS.md`;
- modelo operacional: `docs/governance/VITRINE_OPERATING_MODEL.md`;
- direção científica: `docs/project/PROJECT_SCIENTIFIC_DIRECTION.md`;
- política de seleção: `docs/policies/SELECTION_AND_COVERAGE_POLICY.md`;
- páginas públicas v1: `docs/architecture/contracts/PUBLIC_RECORD_PAGES_V1.md`;
- evolução WEB/API: `docs/architecture/web/WEB_API_EVOLUTION_PLAN.md`;
- checkpoint público atual: `docs/milestones/checkpoints/CHECKPOINT_PUBLIC_58_2026-10-09.md`;
- dicionário de dados legado: `docs/legacy/CODEBOOK.md`.
- espelho documental no Drive: `docs/operations/DRIVE_MIRROR_CONTRACT.md`;
- última comparação integral do Drive: `docs/audits/DRIVE_SYNC_2026-10-12.md`.

Contrato de papéis DD: `docs/architecture/contracts/PRODUCT_DISTRIBUTION_ROLE_CONTRACT_V2.md`. Plano e decisões da reconciliação: `docs/project/RECONCILIATION_DECISIONS_2026-12-04.md`.

Código: MIT. Metadados e curadoria original: CC BY 4.0.

> CLEMENTE, Ian. *Vitrine Ciência: catálogo de fontes de dados científicos sobre o Brasil para pesquisa, ensino e extensão*. Version 1.0.0. Zenodo, 2026. https://doi.org/10.5281/zenodo.22130831


### Navegação direta e identidade editorial (03/12/2026)
A inicial e o índice de investigações passam a oferecer acesso direto aos três capítulos; o hub permanece acessível, mas não é uma etapa obrigatória. O percurso contextual fica antes da introdução e cada capítulo oferece atalhos por âncora. No caso de Lavras, os mapas precedem a ficha detalhada da execução, sem retirar metadados ou alterar URLs. O tema editorial existente (azul-petróleo, terracota, fundos claros) é consolidado nos componentes; as legendas científicas permanecem intactas. O QA verifica atalhos, destinos internos e regressão das páginas.
