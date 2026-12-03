# Auditoria do catálogo científico e da apresentação pública

**Data de referência:** 3 de dezembro de 2026  
**Repositório:** `Ian-loc/vitrineciencia`  
**Branch de trabalho:** `docs/catalog-public-standardization-2026-12-03`  
**Baseline consultada:** `main`, commit `6e1bd586087f60fa91246033abd6c972fbd846f8`  
**Escopo:** Fase 1 — Padronização do Catálogo Científico  
**Estado deste documento:** auditoria factual; recomendações de apresentação ainda propostas, não aprovadas.

## 1. Síntese executiva

A auditoria confirma que a estrutura relacional do catálogo está íntegra. Os problemas prioritários estão na semântica de alguns metadados, na classificação pública e na correspondência entre o modelo de dados e o que os cards e fichas efetivamente apresentam.

**Não há justificativa, neste momento, para reconstruir o modelo relacional, introduzir backend/API ou reescrever os dados canônicos.** A primeira correção deve ocorrer no contrato de apresentação e nos classificadores públicos, preservando os valores de origem e a rastreabilidade.

O catálogo vivo contém:

| Entidade | Quantidade | Autoridade |
|---|---:|---|
| Registros DR | 59 | `data/data_resources.csv` |
| Produtos DP | 18 | `data/data_products.csv` |
| Distribuições DD | 33 | `data/product_distributions.csv` |
| Rotas no nível dos recursos | 143 | `data/access_routes.json` |
| Rotas no nível das offerings (DD) | 33 | `data/access_routes.json` |
| Rotas de acesso no grafo | 176 | `data/access_routes.json` |

Os 18 produtos detalhados são um subconjunto dos 59 registros, não uma representação integral de todos os conteúdos disponíveis nas fontes. As 33 DD são formas de distribuição/acesso vinculadas aos produtos, não 33 produtos adicionais.

## 2. Método e fontes de evidência

A auditoria comparou:

1. Os três CSVs canônicos do catálogo.
2. `data/access_routes.json`, `data/offering_versions.json` e `data/provenance_statements.json`.
3. `data/product_distribution_roles.json`.
4. Os contratos `schema/product-catalog-v0.1.json`, `schema/access-routes-v1.json` e `schema/public-record-v2.json`.
5. Os construtores `scripts/build_public_records_v2.py`, `scripts/build_record_pages_v2.py` e `scripts/build_public_discovery.py`.
6. Os componentes `assets/app.js`, `assets/source-discovery-v2.js` e `assets/products.js`.
7. As páginas `sources.html` e `products.html`, além dos validadores consultados.

As matrizes anexas registram os 110 objetos catalogados e as 176 rotas individualmente:

- `CATALOG_ENTITY_AUDIT_2026-12-03.csv`
- `CATALOG_ACCESS_ROUTE_AUDIT_2026-12-03.csv`

As datas de verificação foram comparadas com 03/12/2026. A faixa de 90 dias é apenas um marcador de priorização desta auditoria; não constitui uma política de validade nem prova de indisponibilidade.

## 3. Integridade estrutural

| Teste | Resultado |
|---|---:|
| IDs DR duplicados | 0 |
| IDs DP duplicados | 0 |
| IDs DD duplicados | 0 |
| Produtos com DR inexistente | 0 |
| Distribuições com DP inexistente | 0 |
| Rotas de recurso com DR inexistente | 0 |
| Rotas DD sem distribuição correspondente | 0 |
| Rotas DD com produto-alvo divergente | 0 |
| Produtos sem distribuição | 0 |
| Registros com exatamente uma rota principal | 59/59 |

A distribuição das classes da rota principal dos recursos é A=2, B=40, C=0, D=14 e E=3. A rota sem URL de DR0039 está registrada explicitamente como não aplicável e classe E; não deve ser tratada como link quebrado.

Todas as 59 fontes possuem uma rota com papel `official_site`. Há rota específica de documentação de acesso para 41 fontes; 18 não possuem uma rota desse tipo. A ausência de documentação dedicada não equivale à ausência de site oficial.

### 3.1. Versões e proveniência

- Seis versões/coleções foram promovidas explicitamente em `data/offering_versions.json`.
- Doze resumos legados permanecem sem promoção automática.
- As 59 declarações de proveniência permanecem preservadas.
- Os agentes e seus papéis continuam não resolvidos na camada de proveniência.

Essas decisões são conservadoras e devem ser mantidas. Uma cadeia institucional não comprova, por si só, quem produziu, manteve, distribuiu ou publicou determinado conjunto de dados.

### 3.2. Completude formal dos CSVs

- `data_resources.csv`: 34 colunas; 18 linhas sem `access_documentation_url`; os demais campos estão preenchidos.
- `data_products.csv`: 24 colunas; nenhum campo vazio nas 18 linhas.
- `product_distributions.csv`: 15 colunas; nenhum campo vazio nas 33 linhas.

Preenchimento formal não equivale a confirmação factual. Valores como “varia conforme o produto”, “não localizado” e “consultar documentação” continuam exigindo interpretação adequada na interface.

## 4. Achados prioritários

### F01 — Resolução espacial e temporal misturadas no card de produto

**Evidência:** `assets/products.js`, função `productCard`, apresenta `displayScale(product)` sob o rótulo “Escala?”. A função combina `spatial_resolution` e `temporal_resolution`.

**Impacto:** duas dimensões científicas diferentes são apresentadas como uma única característica.

**Recomendação:** separar suporte espacial, resolução espacial, cobertura temporal e resolução temporal. A frequência de atualização deve continuar sendo uma quinta dimensão distinta, quando pertinente.

### F02 — Status e escopo de enumeração não aparecem na apresentação pública

**Evidência:** os 18 produtos possuem `product_status` e `enumeration_scope`; o read model v2 os preserva, mas o card e o renderizador de offering não os apresentam.

**Distribuição atual:** 17 produtos ativos e 1 experimental; escopos: 7 `family_level`, 7 `complete`, 3 `external_index` e 1 `representative_sample`.

**Impacto:** o visitante pode interpretar uma família de produtos, um índice externo ou uma amostra como se fossem um produto completo e equivalente a um dataset individual. O estado experimental também fica invisível.

**Recomendação:** tornar status e escopo visíveis no detalhe do produto; usar sinalização compacta no card quando a condição alterar a interpretação. A definição pública de cada escopo precisa ser validada antes de ser congelada.

### F03 — CTA do card não seleciona a distribuição concreta

**Evidência:** `assets/products.js`, função `productCard`, usa `product_page_url` como destino do botão “Abrir”. O produto também contém distribuições DD próprias.

**Impacto:** a ação não prioriza necessariamente a rota concreta de obtenção ou consulta já catalogada; uma página genérica pode competir com download, serviço ou visualizador específico.

**Recomendação:** selecionar a ação principal a partir das DD e de seus papéis explicitamente curados. Se não houver rota confirmada de dados, usar rótulo compatível com a ação real — por exemplo, “Ver catálogo”, “Abrir visualizador” ou “Consultar página do produto” — sem prometer download.

### F04 — Versão explícita e resumo legado duplicados

**Evidência:** `scripts/build_record_pages_v2.py`, função `offering_html`, apresenta a versão promovida e também `version_or_collection_summary`.

**Resultado:** cinco dos seis produtos com versão promovida repetem exatamente o rótulo; o sexto, Dynamic World V1, apresenta sobreposição entre “V1” e o resumo que contém V1 e o identificador do asset.

**Recomendação:** quando houver entidade Version promovida, exibir uma única identificação pública da versão. Preservar o resumo original no detalhe de proveniência/curadoria; usá-lo como apresentação principal apenas quando não existir versão promovida.

### F05 — “Responsável” excede o que a proveniência comprova

**Evidência:** `assets/source-discovery-v2.js` acrescenta aos cards uma linha “Responsável” derivada de `owner_or_manager`. A camada canônica de proveniência registra as 59 declarações como não resolvidas quanto ao agente e/ou papel.

**Impacto:** a interface pode sugerir autoria, produção ou manutenção institucional que não foi individualizada.

**Recomendação:** retirar o rótulo genérico “Responsável” dos cards. Quando a informação for útil, usar “Vínculo institucional informado” e explicar que o papel específico ainda não foi individualizado. Não converter automaticamente a declaração em Agent.

### F06 — Classificação funcional das DD em autoridade paralela e frágil

**Evidência:** `data/product_distribution_roles.json` é consultado por `assets/products.js` e por `scripts/build_site_artifact.py`. Suas 33 chaves correspondem atualmente, sem faltas ou excedentes, aos 33 nomes de distribuição. Entretanto, o mapeamento é indexado por `distribution_name`, não por DD estável, e não contém evidência/data de verificação por item. Os validadores `validate_product_catalog.py` e `validate_vitrine.py` consultados não validam essa cobertura.

**Impacto:** uma alteração de nome pode quebrar silenciosamente a classificação usada nos cards e no contador da Home. Parte das categorias de acesso ainda é inferida por expressões regulares sobre protocolo/ferramenta.

**Recomendação:** antes de alterar a interface, estabelecer uma classificação funcional curada por DD, com chave estável, vocabulário explícito, evidência e data de verificação. Decidir se essa classificação passa a integrar o contrato de rotas ou permanece em um contrato auxiliar validado. Não inferir papel científico ou classe de acesso a partir do nome.

### F07 — Categorias de tipo de informação dependem de heurísticas textuais

**Evidência:** `assets/source-discovery-v2.js` classifica `data_product_types` por expressões regulares. Na execução da regra atual, 25 dos 59 recursos recebem ao menos uma categoria residual “Outras informações”; 52 dos 59 recebem mais de uma categoria. `assets/products.js` também deriva categorias de acesso a partir de regex sobre protocolo/ferramenta, classifica formatos e resolução temporal por padrões textuais e agrega licença do produto a partir dos textos das DD.

**Exemplo de ambiguidade:** DP000001 é classificado no filtro como “licença aberta” porque uma DD menciona CC BY-SA 4.0, embora outra DD do mesmo produto esteja descrita apenas como “consultar produto”. A categoria agregada não informa que as condições variam entre distribuições.

**Impacto:** tabelas, atributos, gráficos, observações e metadados podem cair em “Outros”; filtros de acesso/licença podem parecer mais definitivos do que os metadados permitem. A classificação deixa de indicar se descreve o produto inteiro ou ao menos uma de suas rotas.

**Recomendação:** adotar classificações públicas curadas por DR/DP/DD, preservando o texto original. Quando uma categoria for agregada, explicitar a regra (“possui ao menos uma rota com licença aberta”, por exemplo) ou preferir apresentar a condição por DD. A regra heurística pode continuar como sugestão de triagem, mas não deve ser a autoridade final de classificação.

### F08 — Resumos do recurso e atributos do produto precisam de escopo explícito

**Evidência:** o modelo v1/v2 conserva cobertura geográfica, resolução, período e protocolos no nível do recurso e, separadamente, os atributos de cada offering. O contrato de produto já estabelece que fatos do produto prevalecem sobre resumos da fonte. A ficha ainda apresenta os resumos do recurso com rótulos genéricos.

**Impacto:** o visitante pode interpretar um resumo agregado como característica de todos os produtos daquela fonte.

**Recomendação:** rotular esses campos como “Resumo geral da fonte — pode variar entre produtos”. A ficha do DP deve ser a autoridade para resolução, suporte, período, frequência e formatos específicos do produto.

### F09 — Datas de verificação antigas precisam de revisão factual

**Registros com `last_verified` há mais de 90 dias em 03/12/2026:**

| Nível | Quantidade |
|---|---:|
| DR | 50/59 |
| DP | 11/18 |
| DD | 19/33 |
| Rotas | 124/176 |

**Impacto:** a interface não oferece ao usuário uma indicação suficientemente clara de quando a Vitrine conferiu metadados e destinos. As datas antigas não provam falha, mas indicam prioridade de rechecagem.

**Recomendação:** distinguir “Verificado pela Vitrine em” de “Frequência de atualização do provedor”. Não apresentar `last_verified` como data de atualização dos dados. Revalidar primeiro rotas e produtos com maior relevância para o caso piloto e, depois, o restante do catálogo.

### F10 — Resolução, unidades e variáveis não possuem representação suficientemente estruturada

**Evidência:** `spatial_resolution`, `temporal_resolution`, `geographic_coverage` e diversos campos descritivos são textos livres. Há 47 valores distintos de resolução espacial no nível dos recursos e 16 no nível dos produtos. O catálogo não possui atualmente entidade/campo geral para variável, unidade, banda, profundidade ou métrica; `product_variables` permanece explicitamente diferido no schema de produtos.

**Exemplo:** DP000868 reúne grade de entrega Landsat de 30 m, suporte térmico efetivo aproximado de 100 m e grade de análise de 100 m no caso Lavras. Essas três grandezas não podem ser reduzidas a uma única “escala”. A resolução temporal por aquisição e a revisita nominal também não são frequência de atualização do produto.

**Recomendação:** definir apresentação e unidades sem reescrever o texto de origem. Quando houver valores simples e comparáveis, apresentar valor e unidade separadamente; quando houver múltiplas resoluções, suportes ou condições, explicitar cada componente. Não inferir unidades, profundidades ou variáveis ausentes. Reavaliar `product_variables` somente após validar quais produtos exigem esse nível de detalhe.

### F11 — Natureza institucional mistura dimensões diferentes

**Evidência:** `institutional_status` possui 17 valores distintos, combinando natureza jurídica, tipo de organização, arranjo de consórcio e descrição de iniciativa.

**Impacto:** não constitui, no estado atual, uma taxonomia institucional homogênea.

**Recomendação:** não usá-lo como filtro controlado nem convertê-lo automaticamente em tipo jurídico. Exibir como declaração textual qualificada até que a curadoria separe natureza institucional, tipo organizacional e papel no recurso.

## 5. Redundâncias que são intencionais e devem ser preservadas por enquanto

Nem toda repetição entre arquivos é erro.

- Campos legados de acesso em `data_resources.csv` são espelhados em `access_routes.json`; o contrato de rotas os trata como compatibilidade até retirada planejada.
- As DD são representadas no CSV de distribuições e no grafo de rotas, com validação de correspondência.
- `owner_or_manager` é preservado na declaração de proveniência, sem parsing automático.
- `version_or_collection` permanece como resumo de origem mesmo quando uma versão foi promovida. O defeito identificado está na duplicação da apresentação, não na preservação do valor original.
- `spatial_support`, `spatial_resolution`, `temporal_resolution` e `update_frequency` são dimensões diferentes; não devem ser colapsadas.

## 6. Direção de padronização recomendada

1. Manter DR como perfil de fonte/recurso e proveniência.
2. Tratar DP como unidade principal de descoberta de informação utilizável, com tipo explícito: dataset, série, serviço, catálogo etc.
3. Tratar DD como forma de acesso vinculada ao DP, nunca como produto científico independente.
4. Priorizar a descoberta por fenômeno/processo, território, tempo e características espaciais; deixar provedor/proveniência como aprofundamento ou filtro secundário.
5. Preservar os campos de origem e adicionar apenas classificações públicas curadas, identificáveis e verificáveis.
6. Não preencher desconhecidos, não transformar ausência em “não” e não inferir licença, disponibilidade, autoria, resolução ou atualização a partir de palavras-chave.
7. Não alterar a arquitetura física nem criar API nesta fase.

## 7. Casos de validação para o contrato

- **Landsat 8/9 ST (DP000868):** múltiplas resoluções espaciais, aquisição/revisita, três DD e separação USGS/Earth Engine.
- **MapBiomas Cobertura (DP000862):** coleção explícita, série anual, raster, serviço Earth Engine e visualizador.
- **DETER (DP000001–DP000004):** série de alertas, família de produtos, periodicidade operacional e distinção entre produto ativo e experimental.

Esses casos testam naturezas, escalas e acessos distintos sem transformar uma única fonte em modelo universal.

## 8. Escopo desta entrega e próximo passo

Esta auditoria e suas matrizes são documentação de trabalho. Nenhum CSV canônico, schema físico, link público, página HTML ou componente de runtime foi alterado nesta etapa.

O próximo passo é revisar e aprovar o contrato de apresentação e o vocabulário controlado. Só então devem ser implementadas as correções dos cards e fichas, seguidas de validação dos três casos acima. As fases narrativas e o piloto de Lavras permanecem posteriores.
