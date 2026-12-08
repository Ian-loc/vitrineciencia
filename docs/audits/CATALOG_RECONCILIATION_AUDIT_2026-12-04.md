# Auditoria de reconciliação do Catálogo Científico — 04/12/2026

**Status:** Entrega 1 em implementação na branch de reconciliação; ainda não integrada à `main` nem publicada.  
**Branch:** `reconcile/catalog-discovery-editorial-2026-12-04`  
**HEAD de produção no início da reconciliação:** `109ead157544d613ec55b01eda8196d2c80fe586`  
**Autoridade:** repositório `Ian-loc/vitrineciencia`.

## 1. Objetivo e precedência

Esta auditoria reconcilia as contribuições do PR #305, do PR #306 e da branch `feat/source-product-discovery-restructure-2026-12-03`, sem fazer merge integral de qualquer doador.

A decisão funcional mais recente é promover os sete exemplos que estavam na página de fontes a produtos catalográficos, mantendo separadas as páginas de fontes e produtos. A relação DR → DP → DD permanece válida no modelo interno; ela não deve ser confundida com a hierarquia pública de descoberta.

O PR #306 foi integrado à `main` antes desta reconciliação e fornece o snapshot documental anterior (110 entidades e 176 rotas). O PR #305 permanece como doador seletivo de semântica, apresentação e padrão editorial. A branch source-product fornece a promoção dirigida dos sete produtos e os novos registros de proveniência e acesso.

## 2. Baseline candidata reconciliada

| Entidade | Baseline anterior | Baseline candidata | Variação |
|---|---:|---:|---:|
| DR — fontes/recursos | 59 | **64** | +5 |
| DP — produtos | 18 | **25** | +7 |
| DD — distribuições | 33 | **43** | +10 |
| Entidades catalográficas | 110 | **132** | +22 |
| Rotas de acesso | 176 | **199** | +23 |

As 199 rotas compreendem 156 rotas no nível do recurso e 43 rotas de distribuição. Os novos 10 DD são vinculados aos produtos DP correspondentes e ao respectivo DR de origem.

A baseline 64/25/43 é candidata até a aprovação dos validadores e da integração. Enquanto esta branch não for integrada, a produção `main` permanece em 59/18/33.

## 3. Integridade e preservação

- O núcleo histórico `DR0001–DR0051` permanece preservado.
- As 13 entradas pós-core são cobertas por `data/post_core_access_audit.json`.
- A expansão histórica 135/843/876 permanece inalterada em `data/quarantine/v1.0.0-expanded/`.
- Os identificadores históricos não são reciclados.
- Os relacionamentos fonte–produto–distribuição foram confrontados por ID: 25 DP apontam para DR existentes; 43 DD apontam para DP existentes; todas as 43 DD possuem rota e classificação funcional.
- O grafo `access_routes.json` declara 64 recursos, 25 produtos, 43 distribuições, 156 rotas de recurso e 199 rotas totais.

### 3.1. Correção de integridade referencial nas novas rotas

A inspeção encontrou um defeito nos dez novos registros DD000909–DD000918: o campo `record_id` havia recebido o identificador DP, embora o contrato de `access_routes.json` exija o DR proprietário; o DP já é representado em `target_id`.

As dez rotas foram corrigidas para usar o `resource_id` do produto associado. O validador `scripts/validate_access_routes.py` continua exigindo que `record_id` seja um DR existente e que `target_id` seja o DP associado.

## 3.2. Vocabulário de áreas científicas

As 64 fontes e 25 produtos usam o mesmo vocabulário controlado de nove áreas científicas definido no schema do catálogo. A camada pública mapeia essas áreas para seis rótulos amplos. A classificação de fenômenos/processos continua sendo uma dimensão distinta e não deve ser confundida com área científica, tipo de informação ou tecnologia.

## 4. Contrato de classificação das distribuições

O arquivo `data/product_distribution_roles.json` foi migrado para `product-distribution-roles-v2`:

- as 43 chaves são IDs DD estáveis;
- cada entrada registra DD, DP, nome de exibição, papel, classe A–E, ação pública, data de verificação, referência de evidência e estado da rota;
- nomes de distribuição não são mais chaves;
- a cobertura do mapa deve corresponder exatamente às 43 DD canônicas;
- runtime e build consultam a classificação por `distribution_id`.

Distribuição das classes funcionais DD: A=9, B=10, C=12, D=11, E=1.

A classe D abrange visualização e documentação; não equivale a download de dados. O DD000916, dicionário do Painel da Regularização Ambiental Rural, foi corrigido de A para D e identificado como documentação, não como distribuição de microdados. A classe E permanece para acesso não confirmado, incluindo a rota corrente da base IEDE-MG.

## 5. Política territorial e prioridade Brasil

O campo `covers_brazil` significa que existe cobertura espacial em território brasileiro; não significa cobertura nacional integral. A extensão efetiva permanece descrita em `geographic_coverage`.

DR0144 (IEDE-MG) e DR0145 (BDMG) possuem abrangência em Minas Gerais e, portanto, recebem `covers_brazil=sim`. Essa interpretação é consistente com fontes estaduais P0 já existentes no núcleo. O validador continua exigindo cobertura no Brasil para P0/P1, sem confundir cobertura regional com nacional.

Prioridades candidatas: P0=23, P1=25, P2=14, P3=2.

## 6. Auditoria A–E das fontes

A classificação das rotas principais das 64 fontes é A=2, B=43, C=0, D=15, E=4.

- Núcleo 51: A=1, B=38, C=0, D=10, E=2.
- Pós-core 13: A=1, B=5, C=0, D=5, E=2.

A classificação é de acesso, não de qualidade científica. A existência de uma página ou visualizador não deve ser descrita como download de dados.

## 7. Proveniência e versões

- 64 declarações de proveniência cobrem os 64 DR.
- As cinco novas declarações DR0144–DR0148 preservam referências institucionais e datas de verificação.
- Oito versões/coleções estão explicitamente promovidas.
- A validação de proveniência aceita o estado `verified_from_official_source` sem reclassificar declarações legadas não resolvidas.
- Valores ausentes continuam ausentes; a promoção dos sete produtos não autoriza inferir metadados que não constam das fontes.

## 8. Artefatos versionados desta baseline

- `data/data_resources.csv`
- `data/data_products.csv`
- `data/product_distributions.csv`
- `data/access_routes.json`
- `data/product_distribution_roles.json`
- `data/brazil_scope_priorities.json`
- `data/post_core_access_audit.json`
- `data/applied_priority_gate.json`
- `data/provenance_statements.json`
- `data/offering_versions.json`
- `docs/audits/CATALOG_ENTITY_AUDIT_2026-12-04.csv` — 132 entidades
- `docs/audits/CATALOG_ACCESS_ROUTE_AUDIT_2026-12-04.csv` — 199 rotas
- `schema/product-distribution-roles-v2.json`
- `docs/architecture/contracts/PUBLIC_CATALOG_PRESENTATION_CONTRACT_V1.1.md`

Os snapshots de auditoria de 03/12 permanecem preservados como evidência histórica, não como baseline atual da branch de reconciliação.

## 9. Validação e pendências

O build da candidata gerou 64 fichas públicas e 64 registros em cada modelo de leitura (v1 e v2). Os validadores confirmaram as relações entre fontes, produtos e distribuições, os 43 papéis por ID DD, as 8 versões explícitas, as 64 declarações de proveniência, a prioridade territorial e o snapshot congelado da quarentena.

A conferência das matrizes cruzou os IDs das 132 entidades e 199 rotas com os vínculos, versões, papéis, destinos e condições de acesso das respectivas autoridades. Os resumos de versão de DD000910, DD000915 e DD000916 foram alinhados aos produtos correspondentes. A nova conferência teve zero divergências nos campos comparados.

O teste de navegador passou a verificar as contagens da candidata, a paginação dos produtos, a persistência dos filtros territoriais e as ações curadas da lista de produtos. Nos cards, o rótulo “Acessar dados” fica reservado a arquivos e páginas de dados (A/B). O controle de comparação fica disponível mesmo quando o card não oferece link externo.

O smoke foi executado contra o artefato estático da candidata e confirmou os modelos de leitura e as páginas públicas. A execução em produção pertence à Entrega 4. A conclusão da Entrega 1 depende da verificação do commit no PR e do resultado dos workflows do GitHub.

A rota IEDE-MG permanece explicitamente em classe E; a edição e a rota atual de download precisam de recertificação. Nenhum endereço incerto deve ser promovido a download confirmado.


## 10. Revalidação de 08/12/2026 — independência entre origem e cobertura

A seção 5 registra a interpretação histórica adotada em 04/12. A exigência P0/P1 ali descrita foi corrigida: P0 depende da origem brasileira curada e admite qualquer valor válido de `covers_brazil`, inclusive `não`; P1, P2 e P3 mantêm os controles anteriores. A distinção entre presença no território e extensão nacional permanece; nenhuma informação de cobertura dos registros foi modificada. O schema, o registro de prioridade, a política e o contrato de apresentação foram alinhados; o validador contém casos determinísticos de regressão. A validação no novo SHA e a reconciliação com a main permanecem necessárias antes do fechamento do gate.


## 11. Reconciliação incremental com produção — 08/12/2026

Origem: `main` em `d26a481fca05174a5976c1561b128523eaa56a98`. Incorporadas seletivamente três correções posteriores à base comum: (1) a rota principal explicitamente não aplicável não deve aparecer como classe E; (2) a interface deve rotular proveniência institucional não resolvida como vínculo institucional informado, não responsabilidade verificada; (3) a nota documental de acesso MapBiomas `DR0010-ACCESS-DOC` de 07/12/2026, sem inferir download executado. O mapa de papéis DD por ID e as 199 rotas permanecem preservados. A matriz de rotas foi reconciliada com essa evidência e suas idades de verificação recalculadas com data de corte 08/12/2026; a matriz de entidades continua como snapshot de 04/12/2026. As demais alterações concorrentes e a CI integral ainda precisam de reconciliação; este commit não fecha a Entrega 1.
