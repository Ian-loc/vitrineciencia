# Reconciliação do catálogo — investigação orbital de Lavras

**Data:** 3 de dezembro de 2026  
**Estado:** concluído — DR0010 corrigido e Landsat/USGS integrado ao catálogo em mudança coordenada.  
**Base canônica consultada:** `main` após PR #294 e integração da reconciliação de catálogo.  
**Auditoria de origem:** [ORBITAL_DATA_PRODUCT_AUDIT_LAVRAS_2026-12-03.md](ORBITAL_DATA_PRODUCT_AUDIT_LAVRAS_2026-12-03.md).

## 1. Escopo e regra de decisão

Esta reconciliação relaciona somente produtos que a auditoria da execução V3 identifica como efetivamente utilizados e as fontes que os produzem ou distribuem. A presença de uma plataforma no script ou no inventário não prova processamento. Candidatos e produtos não verificados não são promovidos.

O catálogo distingue:
- **fonte/produtor:** organização responsável pelo produto;
- **produto:** conjunto de dados científico com identidade, variável, cobertura e versão;
- **distribuição/serviço:** rota concreta para obter, consultar ou processar o produto.

Uma plataforma de processamento ou catálogo agregador não substitui o produtor original.

## 2. Matriz de reconciliação

| Família/produto da execução V3 | Situação no catálogo | Evidência e problema | Tratamento |
|---|---|---|---|
| MapBiomas Cobertura e Uso da Terra, Coleção 11, 30 m, 1985–2025 | DR0010, DP000862, DD000895 e DD000896 existentes | DP000862 já descreve a Coleção 11 e o período 1985–2025. DD000895 representa assets no Earth Engine e DD000896 o mapa interativo. DR0010 ainda declarava resolução e período da Coleção 10.1 (30 m; 1985–2024). | **Corrigido:** DR0010 não contradiz mais DP000862; DP/DD e IDs existentes foram mantidos. |
| Landsat 8/9 Collection 2 Level-2 Surface Temperature (ST) | Incluídos DR0143, DP000868 e DD000906–DD000908 | USGS é o produtor do produto Landsat. DR0019 descreve o Google Earth Engine como catálogo/plataforma; DP000008 é catálogo agregador e DP000010 é serviço de processamento/exportação. Nenhum deles deve ser apresentado como produtor do Landsat ST. | **Incluído:** DR0143 identifica USGS EROS como produtor; DP000868 identifica Landsat 8/9 Collection 2 Level-2 ST; DD000906–DD000908 documentam EarthExplorer e as coleções Earth Engine. |
| Landsat ST_QA | Banda incluída no produto Landsat L2 ST | O catálogo Earth Engine descreve ST_QA como incerteza da banda Surface Temperature, em K, com escala 0,01. Não é produto independente. | Descrever como banda de qualidade/incerteza do produto Landsat; não criar DP separado. |
| Landsat NOBS | Camada auxiliar presente na execução V3 | O inventário de execução a descreve como número de observações válidas. Não é identificada como banda nativa do produto USGS Landsat L2. | Tratar como camada derivada/indicador de suporte do processamento da Vitrine; manter a proveniência do script que a gerou antes de publicá-la. |
| ECOSTRESS L2T LSTE, L3T JET e L2T STARS V003 | Sem DP/DD específico; não constam como processados na execução V3 auditada | AppEEARS (DR0020) é serviço de extração; ORNL DAAC (DR0050) é um arquivo amplo. Nenhum deles prova uso ou substitui a identificação do produtor/arquivo específico (LP DAAC). | Manter como **candidate**. Não criar registros de produto nem apresentar como usado na investigação V3. |

## 3. Correção de MapBiomas

A página oficial da Coleção 11 confirma mapas anuais de cobertura e uso da terra a 30 m, com série 1985–2025. O DP000862 já estava alinhado a essa informação; a divergência estava no resumo de fonte DR0010, que ainda mencionava a Coleção 10.1 e 1985–2024.

A correção mantém DR0010 como registro da organização/família MapBiomas, evitando transformar a versão de um único produto em atributo universal da fonte. Os detalhes específicos da Coleção 11 permanecem em DP000862.

Referências oficiais:
- [MapBiomas — Cobertura e Uso da Terra, 30 m](https://brasil.mapbiomas.org/iniciativas-e-produtos/cobertura-e-uso-da-terra/cobertura-30m/cobertura/)
- [MapBiomas — FAQ da rede colaborativa](https://brasil.mapbiomas.org/faq/?tema=rede)
- [Lançamento da Coleção 11, 12/08/2026](https://brasil.mapbiomas.org/mapbiomas-lanca-colecao-11-de-cobertura-e-uso-da-terra/)

## 4. Reconciliação necessária para Landsat/USGS

### 4.1 Identidade e produto

A fonte primária é o **U.S. Geological Survey (USGS), Landsat Missions / EROS Center**. O produto relevante é Landsat 8–9 Operational Land Imager / Thermal Infrared Sensor Level-2, Collection 2, com Surface Temperature e Surface Reflectance.

A citação oficial indicada pelo USGS é:

> Earth Resources Observation and Science (EROS) Center. (2020). Landsat 8-9 Operational Land Imager / Thermal Infrared Sensor Level-2, Collection 2 [dataset]. U.S. Geological Survey. https://doi.org/10.5066/P9OGBGM6

Referências oficiais:
- [USGS — Landsat Collection 2 Surface Temperature](https://www.usgs.gov/landsat-missions/landsat-collection-2-surface-temperature)
- [USGS — Landsat 8–9 Collection 2 Level-2 Science Product Guide](https://www.usgs.gov/media/files/landsat-8-9-collection-2-level-2-science-product-guide)
- [USGS — busca e download de produtos Collection 2](https://www.usgs.gov/faqs/how-do-i-search-and-download-landsat-collection-2-data-products)
- [Earth Engine — Landsat 8 Collection 2 Level-2](https://developers.google.com/earth-engine/datasets/catalog/LANDSAT_LC08_C02_T1_L2)
- [Earth Engine — Landsat 9 Collection 2 Level-2](https://developers.google.com/earth-engine/datasets/catalog/LANDSAT_LC09_C02_T1_L2)

### 4.2 Variável, unidade e suporte espacial

- ST representa **temperatura da superfície**, em Kelvin no produto de origem; não é temperatura do ar.
- O fator de escala da banda ST é `DN × 0.00341802 + 149.0`, para obter Kelvin.
- ST_QA representa incerteza da banda ST; no catálogo Earth Engine, a unidade é K e o fator de escala é 0,01.
- O catálogo Earth Engine apresenta a grade de entrega das bandas L2 em 30 m. Isso não deve ser confundido com o suporte térmico efetivo do sensor TIRS. A auditoria do projeto adota 100 m como suporte térmico efetivo e 100 m como grade de análise deste caso.
- Portanto, o registro do produto deve distinguir **grade/pixel entregue** de **suporte espacial efetivo da observação**. Não declarar que o produto mede temperatura independente a cada 30 m.
- A disponibilidade global de ST começa em abril de 2013 para Landsat 8 e em fevereiro de 2022 para Landsat 9; a janela de uso desta investigação, entretanto, é a mediana sazonal de abril a julho de 2026.

### 4.3 Distribuições e serviços

O USGS identifica EarthExplorer como via oficial de busca e download dos produtos Level-2. O Google Earth Engine também distribui as coleções Landsat 8 e 9 por IDs distintos. Essas são rotas diferentes do mesmo produto/família, não produtores independentes.

- EarthExplorer: https://earthexplorer.usgs.gov/
- Landsat 8 no Earth Engine: `LANDSAT/LC08/C02/T1_L2`
- Landsat 9 no Earth Engine: `LANDSAT/LC09/C02/T1_L2`

As distribuições DD000906–DD000908 estão materializadas: EarthExplorer é a via oficial de download sem custo, com conta EROS exigida; as rotas Earth Engine requerem acesso habilitado e projeto Google Cloud, com exportações sujeitas a quotas e eventuais custos. O catálogo registra essas rotas como opções de acesso, mas não afirma qual delas foi efetivamente usada na execução V3 sem conferir o script de ingestão. A política USGS é de dados abertos sem custo; não foi atribuída licença Creative Commons.

## 5. Estrutura efetivamente integrada ao catálogo

A inclusão foi feita como mudança coordenada, atualizando:

1. `data/data_resources.csv` — DR0143, fonte USGS;
2. `data/data_products.csv` — DP000868, produto Landsat 8/9 C2 L2 ST;
3. `data/product_distributions.csv` — DD000906 EarthExplorer, DD000907 Earth Engine Landsat 8 e DD000908 Earth Engine Landsat 9;
4. `data/access_routes.json` — rotas de recurso e de oferta correspondentes;
5. `data/post_core_access_audit.json` — avaliação A–E do novo DR com justificativa e evidência;
6. validadores atualizados para as contagens 59/18/33, incluindo `scripts/validate_vitrine.py`;
7. read models v1/v2 e páginas individuais, regenerados pelos builders;
8. README, estado do projeto e documentação de contagens;
9. testes de integridade, rotas, renderização e regressão.

Os validadores e read models foram ajustados para 59 DR, 18 DP, 33 DD e 59 páginas; o núcleo histórico de 51 registros e a release v1.0.0 permanecem inalterados.

DR0143 identifica USGS EROS como produtor e não é uma cópia de DR0019 (Google Earth Engine). Earth Engine permanece ambiente de catálogo/processamento e distribuição. ST_QA é banda de incerteza integrante do produto ST e não possui DP separado.

## 6. Limites que permanecem

- ECOSTRESS não foi comprovado como processado na execução V3; permanece candidato.
- NOBS deve ser rastreado ao script que o gerou e descrito como indicador derivado de suporte/observações.
- A cobertura Landsat válida municipal é parcial (~74,2%); NoData deve continuar explícito.
- O máximo de um pixel térmico válido por parcela de 1 ha não sustenta estimativa representativa por hectare.
- Perfis radiais permanecem descritivos até revisão de suporte, sobreposição e dependência espacial.

## 7. Próxima ação

Iniciar a fundação visual do novo site: navegação global e contextual, templates de investigação, componentes de produto/dados, padrões para mapas e gráficos e filtros. A página de Lavras deve apontar para DR0143/DP000868 e manter explícito que a execução V3 usou uma mediana sazonal Landsat, não uma medição instantânea.

Esta reconciliação não promove ECOSTRESS, não inventa IDs, não publica resultados e não altera a release histórica.
