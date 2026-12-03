# Estado canônico — Vitrine Ciência

**Data de referência:** 3 de dezembro de 2026

**Fuso:** `America/Sao_Paulo`

## Atualização de 03/12/2026 — entrega do novo site

- **PR #291 — reorganização física:** integrado à `main` no commit `e79f107ddf7e1818b02337b8ddc720bbd64ee164`. Documentação classificada, protótipos e materiais fora do runtime arquivados, dados canônicos preservados.
- **PR #292 — arquitetura técnica e informacional:** integrado à `main` no commit `d5c78142e1435ff0961775a659f6a5ee6814e535`. Stack, páginas, navegação, modelo de conteúdo e comportamento de busca/filtros definidos.
- **PR #293 — auditoria orbital de Lavras:** integrado à `main` no commit `07d101b8eee19ee126991814381d5ca54738214b`. Produtos usados, candidatos, limitações espaciais e lacunas de catálogo documentados.
- O PR #294 foi integrado em `f56edb5eeab3d95bff997d40049d8fedbd7c19ef`; build/deploy e verificação pós-deploy passaram. O `HEAD` corrente deve ser consultado diretamente em `main`.
- O catálogo público foi atualizado para 59 registros, 18 produtos e 33 distribuições no PR #295.
- Os PRs #296, #298 e #299 publicaram as rotas e o percurso científico de Lavras. Os PRs #300 e #301 incorporaram os mapas municipais de temperatura da superfície e de cobertura e uso da terra.
- PR #289 foi encerrado sem merge; sua branch foi preservada temporariamente apenas como material para reaproveitamento seletivo. PR #290 foi encerrado e substituído pela arquitetura integrada no PR #292.
- **Estado da entrega inicial:** base do site, catálogo e percurso de Lavras publicados; QA dos ativos radiais permanece como pendência de manutenção, enquanto a próxima frente de implementação segue a Fase 1 do plano de padronização.
- A tarefa recorrente horária permanece ativa até que o novo site completo, funcional e validado esteja publicado; deve ser desativada somente após comprovação de todos os critérios de aceite.

## Prioridade corrente registrada em 03/12/2026

O plano ativo de evolução da experiência pública está em `docs/roadmap/CATALOG_STANDARDIZATION_AND_SCIENTIFIC_EXPERIENCE_PLAN_2026-12-03.md`. A fase corrente é **Fase 1 — Padronização do Catálogo Científico**. A auditoria inicial e o contrato de apresentação estão em `docs/audits/CATALOG_STANDARDIZATION_AUDIT_2026-12-03.md` e `docs/architecture/contracts/PUBLIC_CATALOG_PRESENTATION_CONTRACT_V1.md`.

A relação entre fenômenos e pessoas deve aparecer na abertura de cada investigação, com afirmações proporcionais às evidências. A sequência editorial de quatro etapas está registrada em `docs/governance/INVESTIGATION_EDITORIAL_STANDARD.md`.

Este plano não altera o modelo físico, o read model v2, as URLs públicas nem a decisão de manter a arquitetura estática. A auditoria inicial é estrutural; revisão factual externa e revisão manual dos 110 objetos continuam pendentes.

## 1. Autoridade e estado material

O repositório `Ian-loc/vitrineciencia` é a autoridade canônica. A branch `main` representa o estado público corrente. Drive, planilhas, worktrees, handoffs e conversas são auxiliares ou espelhos e não substituem o que está materializado e validado no GitHub.

O runtime público corrente é sempre o `HEAD` validado da branch `main`. O checkpoint factual anterior ao modelo v2 permanece registrado em `docs/milestones/checkpoints/CHECKPOINT_PUBLIC_58_2026-10-09.md`; SHAs de checkpoints não devem ser confundidos com o head móvel do projeto.

Toda mudança de interface precisa passar por build/validação, QA visual quando aplicável e smoke pós-deploy.

Não há uma migração de backend em andamento no estado público. O site continua sendo um artefato estático publicado por GitHub Pages.

A entrega da nova estrutura do site, do catálogo e do percurso científico de Lavras já possui baseline publicado. A fase ativa de QA/QC e manutenção permanece como requisito operacional transversal para o runtime e o catálogo publicados; a prioridade corrente de implementação é a Fase 1 — Padronização do Catálogo Científico. **A prioridade corrente de implementação é a Fase 1 — Padronização do Catálogo Científico**, registrada acima e no roadmap. A revisão dos ativos radiais segue a auditoria visual. A expansão automática ou em lote permanece **pausada**; novas entradas só podem ser incorporadas por decisão curatorial e instrução humana explícita.

## 2. Catálogo vivo

O estado vivo contém:

- **59 registros `DR####`**;
- **18 produtos detalhados `DP######`**;
- **33 distribuições `DD######`**;

Na terminologia física usada pelos validadores, o catálogo corrente corresponde a **59 fontes, 18 produtos e 33 distribuições**; “fonte” é um rótulo legado do schema físico.
- 59 páginas individuais em `/registros/dr####/`;
- `data/public_records.json`;
- 59 JSONs individuais em `data/registros/dr####.json`.

O núcleo histórico `DR0001–DR0051` permanece preservado. As oito entradas pós-core são:

- `DR0136` — REDEMET;
- `DR0137` — RESOLVE Ecoregions 2017;
- `DR0138` — Global Safety Net GSN3.1;
- `DR0139` — Carbon Mapper;
- `DR0140` — Global Human Modification v3;
- `DR0141` — Planet Forest Carbon;
- `DR0142` — Climate Finance Tracker, mantido como referência comparativa sem cobertura brasileira.
- `DR0143` — USGS Landsat Collection 2, produtor dos produtos Landsat Level-2.

Os IDs `DR0052–DR0135` permanecem associados ao snapshot histórico v1.0.0 em quarentena e não devem ser reciclados.

A expansão histórica **135/843/876** está em `data/quarantine/v1.0.0-expanded/` e não faz parte do catálogo vivo.

### Rodada de 16 de novembro de 2026

Após a instrução para expandir Dados detalhados, foram descritos seis produtos de cinco fontes que já integravam o catálogo. A seleção ampliou a cobertura temática com metadados verificáveis nos provedores oficiais. Os novos identificadores de produto e distribuição ficam além das faixas usadas na publicação histórica.

| Produto | Fonte da descrição e do acesso |
|---|---|
| MapBiomas Cobertura 30 m, Coleção 11 | [Página da coleção](https://brasil.mapbiomas.org/iniciativas-e-produtos/cobertura-e-uso-da-terra/cobertura-30m/cobertura/) e [catálogo de assets](https://brasil.mapbiomas.org/downloads/assets-no-google-earth-engine/) |
| MapBiomas Fogo, mapas anuais, Coleção 5.1 | [Documentação, visualizador e acesso via Earth Engine](https://brasil.mapbiomas.org/iniciativas-e-produtos/fogo/mapeamento-anual/anual/) |
| INMET, observações horárias de estações automáticas | [Pacotes anuais](https://portal.inmet.gov.br/dadoshistoricos) e [documentação institucional](https://portal.inmet.gov.br/uploads/notastecnicas/V.5_Planejamento_Estrategico_INMET.pdf) |
| SoilGrids 2.0, teor de carbono orgânico do solo | [Documentação ISRIC](https://docs.isric.org/globaldata/soilgrids/) e [arquivos SOC](https://files.isric.org/soilgrids/latest/data/soc/) |
| RESOLVE, ecorregiões terrestres de 2017 | [Metadados, licença e citação](https://developers.google.com/earth-engine/datasets/catalog/RESOLVE_ECOREGIONS_2017) e [arquivo vetorial](https://storage.googleapis.com/teow2016/Ecoregions2017.zip) |
| Carbon Mapper, taxa de emissão de metano por pluma (L4A) | [Guia do produto](https://carbonmapper.org/articles/product-guide), [portal](https://data.carbonmapper.org/) e [termos](https://carbonmapper.org/terms) |


## 3. Auditorias e cobertura

A tipagem semântica detalhada do núcleo está em `data/static_core_51_progress.json` e cobre 51/51 registros históricos.

A classificação da rota principal do núcleo é:

- A=1;
- B=38;
- C=0;
- D=10;
- E=2.

A auditoria pós-core, em `data/post_core_access_audit.json`, registra:

- A=1;
- B=2;
- C=0;
- D=4;
- E=1.

No catálogo vivo completo de 59 registros, portanto:

**A=2, B=40, C=0, D=14, E=3.**

A classe descreve a rota principal verificada e não exclui serviços técnicos secundários. Carbon Mapper, por exemplo, pode ter visualizador como rota pública principal e REST/STAC como capacidades complementares.

A classificação territorial corrente em `data/brazil_scope_priorities.json` é:

- P0 — fonte brasileira: 18;
- P1 — cobertura sistemática do Brasil: 25;
- P2 — cobertura parcial/indireta: 14;
- P3 — referência comparativa: 2.

## 4. Modelo físico e modelo público

O modelo físico legado permanece:

```
DR#### 1 ─── N DP###### 1 ─── N DD######
```

Ele existe para compatibilidade, IDs e rastreabilidade; não é a ontologia final.

O HTML das páginas individuais é gerado pelo `public-record-v2`, mantendo `DR####` como unidade de navegação persistente.

O v2 é publicado como:

- `/data/v2/public_records.json`;
- `/data/v2/registros/dr####.json`;
- `/registros/dr####/` — representação HTML humana do mesmo modelo.

O v2 separa `record` e `resource`, preserva as URLs, migra os produtos atuais para `offerings` e preserva as distribuições como rotas direcionadas às ofertas. O v1 continua publicado em JSON como camada de compatibilidade e regressão durante a transição.

As rotas de acesso do v2 possuem autoridade canônica própria em `data/access_routes.json`, sob o contrato `schema/access-routes-v1.json`. O catálogo vivo contém 143 rotas no nível dos recursos e 33 distribuições, totalizando 176 objetos. Referências científicas e fontes de verificação permanecem separadas em `references`.

Versões e proveniência também receberam semântica explícita:

- `data/offering_versions.json` contém somente versões promovidas por curadoria; textos legados ambíguos permanecem como resumo da offering;
- `data/provenance_statements.json` preserva as declarações de responsabilidade sem converter cadeias institucionais automaticamente em Agents;
- `agents[]` fica reservado a identidades e papéis efetivamente resolvidos.

A página de um registro agrega, quando disponíveis:

- identidade e descrição;
- temas;
- cobertura;
- condições de acesso;
- rotas;
- produtos;
- distribuições;
- limitações;
- proveniência;
- licença;
- referências;
- dados de curadoria.

A decisão de não criar página para cada arquivo, endpoint, asset ou versão permanece vigente.

## 5. Separação registro–recurso

O v2 materializa:

```
Registro da Vitrine
        │ descreve
        ▼
Recurso catalogado
```

`DR####` identifica o registro mantido pela Vitrine. Tipos como iniciativa, plataforma, catálogo, base ou rede pertencem ao recurso catalogado. As 59 URLs foram preservadas.

## 6. Cliente web

O cliente público corrente usa HTML, CSS e JavaScript estáticos e é montado por scripts Python.

Características atuais:

- GitHub Pages como hosting;
- GitHub Actions para validação e publicação;
- conteúdo essencial das páginas de registro pré-renderizado;
- JavaScript usado para filtros, refinamentos e melhoria progressiva;
- `sources.html` como superfície principal de descoberta;
- `investigacoes/index.html` como índice editorial e `investigacoes/ilhas-de-calor/index.html` como primeiro hub científico;
- navegação global compartilhada entre catálogo, fichas individuais e investigações;
- `assets/investigations.css` como camada editorial complementar, reutilizando os tokens e componentes existentes;
- `products.html` como subconjunto detalhado;
- uma página por registro;
- JSONs públicos derivados do mesmo read model;
- cards de descoberta reduzidos a identidade, descrição, responsável, temas, três fatos comparáveis e CTA para o registro completo;
- ficha técnica removida dos cards de descoberta;
- cards de dados detalhados reduzidos à triagem decisória (nome, descrição, temas, território, período, escala, acesso e alerta crítico);
- comparador de produtos em matriz com destaque apenas para dimensões divergentes;
- páginas de registro com acesso principal compacto, rotas secundárias, proveniência progressiva e curadoria recolhida;
- stylesheet de impressão/PDF remove navegação, filtros, skip links e elementos sticky;
- `public-interface-guardrails.js` permanece como proteção conservadora para evidência de verificação e ações externas seguras.

Dívidas técnicas reconhecidas:

- agentes e papéis institucionais detalhados ainda exigem curadoria caso a caso;
- datas de revisão da Vitrine e atualização informada pelo provedor ainda não estão plenamente separadas.

## 7. Estado da via API/federação

A federação é **planejada, mas não implementada em produção**.

Já está materializado:

- read model JSON por registro;
- contrato de persistência das URLs;
- princípio `static-first / stale-while-revalidate`;
- documentação de pipeline futuro;
- casos de estudo com REST/STAC, acesso contratado, visualizadores e downloads;
- planejamento no Linear, principalmente `MEI-18`.

Ainda não existe em `main`:

- API pública da Vitrine;
- Integration Registry executável;
- conectores ativos;
- harvesting automático;
- refresh acionado por visita;
- fila/worker;
- staging operacional;
- `HarvestRun`, `AccessCheck` ou `CurationDecision` executáveis;
- banco de dados próprio necessário ao runtime.

O endpoint `GET /api/v1/records/{resource_id}` é uma proposta de contrato, não um endpoint disponível.

## 8. Arquitetura alvo

A evolução deverá manter o site estático como superfície resiliente e introduzir automação por etapas:

```
provedores externos
        ↓
Integration Registry
        ↓
conectores / harvesting
        ↓
raw + staging
        ↓
normalização
        ↓
deduplicação + classificação
        ↓
validação / diff / curadoria
        ↓
snapshot público
        ↓
JSON + HTML estático
        ↓
usuário
```

Uma API futura pode servir o mesmo read model e solicitar revalidação assíncrona, mas a leitura pública nunca deve depender de uma chamada em tempo real ao provedor externo.

## 9. Branch experimental antiga

A branch `agent/federated-explorer-mvp` contém um protótipo cartográfico de composição visual WMS/WMTS com MapLibre.

Ela não representa a arquitetura atual:

- divergiu profundamente de `main`;
- usa estrutura e identidade antigas do projeto;
- implementa composição visual, não uma API federada;
- não deve ser incorporada por merge.

Ideias reutilizáveis, como manifesto de proveniência e registro explícito de falhas externas, podem ser reimplementadas futuramente sobre o estado atual.

## 10. Release histórica

A **release científica `v1.0.0` publicada**, sua tag, DOI `10.5281/zenodo.22130831` e snapshot permanecem imutáveis.

## 11. Próximo marco

O baseline **`VITRINE_PUBLIC_MODEL_V2`** está concluído; a curadoria seletiva de versões e papéis continua incremental.

O read model v2, o renderer, os cards resumidos, as rotas canônicas e a separação conservadora entre versões, resumos e declarações de proveniência estão implementados. O próximo passo é criar o Integration Registry para os primeiros provedores integráveis, sem iniciar harvesting automático.

A sequência semântica alvo permanece:

`Registro da Vitrine → Recurso catalogado → oferta científica → versão/coleção → forma de acesso`

com proveniência, evidência e curadoria transversais.

Integration Registry e conectores continuam posteriores à estabilização da interface e das rotas canônicas.

Plano: `docs/architecture/web/WEB_API_EVOLUTION_PLAN.md`.


### Navegação direta e identidade editorial (03/12/2026)
A inicial e o índice de investigações passam a oferecer acesso direto aos três capítulos; o hub permanece acessível, mas não é uma etapa obrigatória. O percurso contextual fica antes da introdução e cada capítulo oferece atalhos por âncora. No caso de Lavras, os mapas precedem a ficha detalhada da execução, sem retirar metadados ou alterar URLs. O tema editorial existente (azul-petróleo, terracota, fundos claros) é consolidado nos componentes; as legendas científicas permanecem intactas. O QA verifica atalhos, destinos internos e regressão das páginas.
