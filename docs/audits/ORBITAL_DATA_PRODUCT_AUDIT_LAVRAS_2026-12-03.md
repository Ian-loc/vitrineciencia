# Auditoria de produtos orbitais — investigação de ilhas de calor em Lavras

**Data:** 3 de dezembro de 2026  
**Status:** auditoria de evidências concluída para o inventário disponível; reconciliação curatorial pendente  
**Escopo:** dados orbitais e produtos derivados do projeto. Drones e medições de campo não integram esta auditoria nem a primeira trilha educativa.

## 1. Objetivo e decisão

Determinar quais dados orbitais podem sustentar a primeira investigação pública da Vitrine Ciência, distinguir produtos efetivamente processados de candidatos e identificar lacunas no catálogo canônico.

**Decisão editorial:** a primeira versão pode apresentar a investigação como análise exploratória dos padrões de temperatura da superfície e do contexto de cobertura da terra em Lavras. Ainda não há evidência suficiente para publicar uma estimativa validada de intensidade de ilha de calor superficial (SUHII), inferência em escala de parcela ou comparação radiométrica com voos de drone.

A página não deve afirmar que todos os produtos listados no inventário foram processados. O status é definido pelo manifesto de execução e pelos arquivos de saída, não pela presença de um nome em um notebook ou lista de candidatos.

## 2. Evidências consultadas

Materiais do projeto no Google Drive, nas pastas Ilhas de Calor Lavras, Ilhas_de_Calor_Lavras_GEE e Produtos_V3:

- LEIA-ME_Ilhas_de_Calor_v2.md;
- inventario_critico_produtos.csv;
- resolucao_suporte_espacial.csv;
- execução Produtos_V3/runs/20261202T181857Z;
- outputs_manifest.csv;
- analysis_checklist.json;
- satellite_plot_thermal_support_audit.csv;
- radial_thermal_site_level.csv;
- radial_thermal_summary_across_sites.csv;
- mapas PNG e tabelas CSV derivados dessa execução;
- GeoTIFFs de entrada/saída na pasta GEE V3.

Também foram inspecionadas as autoridades do repositório:
- data/data_resources.csv;
- data/data_products.csv;
- data/product_distributions.csv.

Os arquivos de trabalho do Drive não são, por si só, ativos públicos autorizados. Este relatório registra a auditoria; não publica caminhos privados, coordenadas, rasters brutos ou planilhas internas.

## 3. Produtos efetivamente presentes na execução V3

O manifesto da execução 20261202T181857Z lista produtos derivados e arquivos de auditoria. O checklist confirma a presença dos rasters orbitais de Landsat LST, ST_QA, NOBS e MapBiomas. A execução registra uma família de observação satelital e zero linhas de manifesto de drone.

| Produto/família | Evidência de processamento | Papel científico | Status |
|---|---|---|---|
| Landsat 8/9 Collection 2 Level-2 Surface Temperature (ST), mediana sazonal abr–jul/2026 | Raster LST; mapa municipal; tabelas de estatísticas por município, parcela e faixas radiais | Observação térmica orbital para descrever padrões espaciais de temperatura superficial | **used_in_case**, com restrições fortes de suporte e interpretação |
| Landsat ST_QA | Raster QA presente no checklist | Qualidade/incerteza associada ao produto térmico; não é temperatura | **used_in_case** como camada auxiliar; sem publicação de valores até confirmar escala/unidade |
| Landsat NOBS | Raster NOBS presente no checklist | Número de observações válidas; suporte temporal/qualidade | **used_in_case** como camada auxiliar |
| MapBiomas Cobertura e Uso da Terra, Coleção 11, ano 2025, 30 m | Raster temático; mapas e estatísticas de composição da paisagem | Contexto de cobertura/uso e análise de composição/conectividade; não é observação térmica | **used_in_case** |
| Limite municipal e geometrias das 12 áreas de 1 ha | Vetores carregados; 12 áreas dentro do município | Unidade territorial e suporte espacial do desenho analítico | **used_in_case**, mas não são produtos de satélite |
| Faixas radiais de 100 m até 1.000 m | 120 zonas derivadas; 6 pares de sobreposição identificados | Contextualização espacial em torno das áreas | **used_in_case** como suporte derivado; zonas não são réplicas independentes |

### 3.1 Landsat ST — interpretação permitida

- O produto utilizado é uma mediana sazonal de abril a julho de 2026, não uma cena instantânea.
- O suporte térmico efetivo informado no projeto é 100 m; a grade de análise/exportação deste caso também é 100 m.
- Não apresentar a resolução térmica como 30 m apenas porque o produto-fonte Landsat Level-2 é distribuído em uma grade de 30 m.
- Não comparar diretamente a mediana sazonal com temperaturas de voos de drone ou com aquisições de horário distinto.
- A radiometria precisa ser confirmada antes de publicar diferenças absolutas em °C como resultados consolidados.
- A máscara NoData deve ser preservada. A cobertura municipal válida indicada pelo checklist é 0,7423 (aproximadamente 74,2%); pixels ausentes não são zero nem devem ser interpolados silenciosamente.

### 3.2 Limitação decisiva na escala das parcelas

O arquivo satellite_plot_thermal_support_audit.csv registra, para as 12 áreas de 1 ha:

- máximo de um pixel térmico válido por parcela;
- mínimo de zero pixels válidos;
- pelo menos uma parcela sem pixel válido no produto sazonal;
- estatísticas por parcela classificadas como single_pixel_context_only ou no_valid_pixel.

O checklist confirma:
- satellite_plot_coverage_complete = false;
- satellite_plot_support_sufficient_3plus_pixels = false;
- satellite_plot_min_valid_pixels = 0;
- satellite_plot_max_valid_pixels = 1.

**Consequência:** valores de Landsat por parcela não são estimativas representativas do hectare e não devem ser apresentados como médias térmicas robustas das parcelas. Podem ser mencionados apenas como contexto de pixel, com a limitação explícita, ou omitidos da visualização principal.

### 3.3 Limitações dos perfis radiais

- Foram geradas 120 faixas (12 áreas × 10 distâncias), com largura de 100 m e alcance até 1.000 m.
- A largura de cada faixa é igual à resolução térmica efetiva de Landsat; portanto, os perfis são descritivos e sensíveis ao suporte espacial.
- O checklist registra 10 zonas térmicas com suporte baixo.
- Há 6 pares de sobreposição entre zonas.
- A tabela agregada apresenta cobertura variável entre 11 e 12 áreas, com apenas 11 áreas classificadas como suporte adequado por faixa.

**Consequência:** não tratar faixas como réplicas independentes nem usar cada faixa como unidade amostral. A unidade amostral independente permanece a área. Para inferência, avaliar agregação em faixas mais largas, critérios explícitos de pixels válidos e dependência espacial. Até essa revisão, publicar perfis somente como descrição exploratória, com n de áreas e cobertura válidos visíveis.

### 3.4 Cobertura municipal e NoData

A cobertura Landsat válida é parcial (~74,2%). O mapa municipal deve:
- preservar NoData como ausência de observação;
- informar a fração válida;
- evitar preenchimento visual que pareça medição;
- mostrar camada de NOBS/qualidade ou uma nota de cobertura;
- não extrapolar padrões térmicos para áreas sem observação válida.

## 4. Produtos candidatos ou ainda não confirmados na execução

O inventario_critico_produtos.csv contém candidatos relevantes, mas o manifesto da execução V3 não comprova que tenham sido processados nessa rodada. Devem aparecer, quando útil, em seção separada de possibilidades futuras, nunca como produtos utilizados.

| Produto | Características registradas no inventário | Status para a investigação |
|---|---|---|
| PlanetScope ARPS-SR 5-band | Grade 3 m; produto comercial; possível uso em NDVI, NDRE e GNDVI | **candidate** — cena e acesso contratual não confirmados |
| CBERS-4A WPM L4-DN | 8 m multiespectral + PAN 2 m; público/INPE BDC | **candidate** — DN requer calibração e correção atmosférica; PAN não é multiespectral |
| Sentinel-2 SR Harmonized | 10 m para bandas visível/NIR selecionadas; 20 m para red-edge/SWIR | **not_verified for V3** — há referências e estatísticas em materiais separados, mas não consta como raster no manifesto da execução V3 |
| MapBiomas 10 m C4 | Produto beta, 2017–2025 | **candidate** — validar classes e status beta; não tratar como verdade de campo |
| EMC-BUILT 2022 | 10 m; fração de superfície construída; referência 2022 | **candidate** — não representa a estrutura construída de 2026 |
| GHSL Built-S/Built-C | 10 m; referência histórica 2018 | **not_verified for V3** — estatísticas aparecem em pasta GEE separada, mas não no manifesto atual |
| Dynamic World V1 | 10 m; probabilidades de classe; derivado de Sentinel-2 | **candidate** — análise de sensibilidade; não é evidência independente de Sentinel-2 |
| SatVu HotSat-2 SBT | Até 3,5 m; MWIR; acesso comercial/científico | **candidate** — aquisição/acesso não confirmados; SBT não equivale automaticamente a LST |
| ECOSTRESS L2T LSTE V003 | ~70 m; LST, emissividade, incerteza e QA | **candidate** — nenhuma saída desta coleção consta no manifesto V3; horários de passagem variáveis |
| ECOSTRESS L3T JET V003 | ~70 m; ET diária em mm/d | **candidate** — estimativa modelada de evapotranspiração, não temperatura superficial instantânea |
| ECOSTRESS L2T STARS V003 | ~70 m; albedo/NDVI e incerteza | **candidate** — produto fusionado; requer QA e não consta na execução |
| GEDI L2A | Footprints ~25 m; amostragem descontínua ao longo de tracks | **candidate** — cobertura espacial descontínua e coleção GEE indicada até 2024 |
| Copernicus DEM GLO-30 | 30 m; elevação e declividade | **candidate** — variável contextual, não observação térmica |

### 4.1 Sentinel-2 e produtos ópticos

Há CSVs de estatísticas NDVI em uma pasta GEE separada, mas eles não constam do outputs_manifest da execução V3 analisada. Antes de publicar:
- identificar a coleção, período, máscara de nuvem e bandas efetivamente usadas;
- localizar o raster ou a saída que gerou as estatísticas;
- confirmar resolução de cada banda e não atribuir 10 m a índices que usem bandas de 20 m;
- distinguir NDVI/reflectância de temperatura;
- evitar tratar Dynamic World como fonte independente de Sentinel-2.

### 4.2 Produtos de superfície construída

GHSL e EMC-BUILT podem contextualizar a estrutura construída, mas suas referências temporais são 2018 e 2022, respectivamente. Não devem ser rotulados como condição urbana de 2026 nem comparados diretamente entre si sem harmonização de definições, variáveis e suporte.

## 5. Reconciliação com o catálogo da Vitrine

### 5.1 Registros existentes que podem ser usados

| ID | Registro | Uso correto na página |
|---|---|---|
| DR0010 | MapBiomas Brasil | Fonte/produtor da família de produtos temáticos |
| DP000862 | MapBiomas Cobertura e Uso da Terra, Coleção 11, 30 m | Produto específico usado no caso |
| DD000895 | MapBiomas C11 — catálogo de assets no Earth Engine | Rota de acesso ao asset |
| DD000896 | MapBiomas C11 — mapa interativo | Rota de visualização |
| DR0019 | Google Earth Engine Data Catalog | Catálogo e ambiente de processamento; não é o produtor original da maioria dos datasets |
| DP000008 / DP000010 | Catálogo público e serviço de processamento Earth Engine | Infraestrutura de descoberta/processamento, não produto Landsat específico |
| DR0020 | AppEEARS | Serviço de extração NASA, não produtor original do ECOSTRESS |
| DR0050 | ORNL DAAC | Arquivo NASA de ecologia terrestre; não assumir que representa automaticamente a coleção ECOSTRESS/LP DAAC |

### 5.2 Lacunas de catalogação

A inspeção das tabelas canônicas não encontrou:
- registro de fonte específico para USGS como produtor do produto Landsat Collection 2 Level-2;
- produto DP específico para Landsat 8/9 Surface Temperature usado no caso;
- rota DD específica para a distribuição/consulta do produto Landsat utilizado;
- registro de produto DP específico para ECOSTRESS L2T LSTE, L3T JET ou STARS V003;
- associação de provedor/arquivo NASA LP DAAC específica para esses produtos ECOSTRESS.

Não criar IDs provisórios. A próxima tarefa curatorial é confirmar documentação oficial, responsável, coleção, licença, citações, formas de acesso e API/distribuição antes de acrescentar registros.

### 5.3 Inconsistência a resolver em MapBiomas

O registro genérico DR0010 ainda descreve a Coleção 10.1 e cobertura até 2024, enquanto DP000862 descreve a Coleção 11, 30 m, até 2025. Para a página de investigação, a ficha DP000862 é a referência específica do produto usado. A descrição geral de DR0010 deve ser revisada para não contradizer o produto corrente, após confirmar a redação institucional atual do MapBiomas.

## 6. Produtos visuais potencialmente aproveitáveis

O manifesto V3 lista figuras e mapas derivados que podem ser avaliados para publicação:

- mapa municipal de LST Landsat, mediana sazonal abr–jul/2026;
- mapa municipal de cobertura da terra e localização das 12 áreas;
- mapa das faixas radiais de 100 m até 1.000 m;
- perfil radial de LST;
- comparação de contexto térmico entre áreas e município;
- comparação de cobertura da terra entre áreas e município;
- composição das principais classes de cobertura nas faixas radiais.

**Status:** candidatos a ativos visuais, não automaticamente aprovados. Antes de copiar para assets/ e publicar, verificar legenda, escala, unidade, máscara NoData, suporte, texto alternativo, fonte, licença/atribuição e se a interpretação não excede a resolução efetiva.

O manifesto também contém arquivos com tamanho de 1 byte para análises de drone/pareamento; eles são placeholders vazios e não devem ser apresentados como resultados.

## 7. O que a primeira publicação pode afirmar

Pode afirmar, com as ressalvas:
- existe uma análise orbital municipal de temperatura da superfície baseada em Landsat 8/9 ST;
- a janela é uma mediana sazonal de abril a julho de 2026;
- o produto térmico tem suporte efetivo de 100 m e cobertura válida parcial;
- MapBiomas C11 2025 fornece contexto temático de cobertura/uso da terra;
- camadas QA e NOBS ajudam a descrever qualidade e suporte de observação;
- a análise radial é exploratória/descritiva e tem limitações de suporte e sobreposição.

Não pode afirmar ainda:
- temperatura do ar ou conforto térmico humano a partir de LST;
- SUHII validada sem referência não urbana explícita e comparável na mesma aquisição;
- estimativas térmicas representativas de cada parcela de 1 ha;
- diferenças absolutas em °C como efeito causal da vegetação/urbanização sem validação radiométrica e desenho adequado;
- que Sentinel-2, ECOSTRESS, PlanetScope, CBERS, SatVu, GEDI, GHSL ou EMC-BUILT foram utilizados na execução V3;
- comparação direta com voos de drone.

## 8. Recomendações para o site

1. A página Dados de satélite deve começar com dois produtos efetivamente usados: Landsat ST e MapBiomas C11.
2. ST_QA e NOBS entram como camadas de qualidade/suporte, não como produtos térmicos independentes.
3. Produtos candidatos ficam em uma seção secundária claramente rotulada, ou são omitidos da primeira versão se não ajudarem a pergunta educativa.
4. O estudo de caso prioriza o mapa municipal de LST e o contexto de cobertura da terra.
5. Perfis radiais só entram como exploração descritiva, com suporte, cobertura e número de áreas válidas visíveis.
6. Resultados por parcela de 1 ha não devem ser destacados como estimativas representativas.
7. Não publicar uma métrica SUHII até definir referência não urbana, mesma janela de aquisição, critérios de qualidade e protocolo de comparação.
8. Não publicar ativos derivados sem conferir licença/atribuição e metadados.
9. Criar/atualizar registros de catálogo apenas depois da reconciliação com documentação oficial dos provedores.
10. Manter drones e dados de campo fora desta primeira investigação orbital.

## 9. Próximas ações curatorias

| Prioridade | Ação | Resultado esperado |
|---|---|---|
| P0 | Confirmar documentação oficial Landsat Collection 2 Level-2 ST e provedor USGS | Base para DR/DP/DD específicos |
| P0 | Corrigir a divergência de versão no registro DR0010 MapBiomas | DR e DP consistentes |
| P0 | Confirmar escala/unidade de ST_QA e interpretação de NOBS | Legendas e camadas de qualidade corretas |
| P1 | Confirmar a origem/coleção/QA dos CSVs NDVI e GHSL separados | Decidir se entram como usados ou não verificados |
| P1 | Verificar acesso, coleção, licença e citação ECOSTRESS V003 | Decidir se é candidato a próxima versão |
| P1 | Rever largura das faixas radiais e suporte antes de qualquer inferência | Evitar pseudorreplicação e falsa resolução |
| P2 | Avaliar PlanetScope, CBERS e SatVu conforme acesso real | Backlog de fontes candidatas |
| P2 | Avaliar DEM e GEDI como contexto estrutural | Backlog de variáveis complementares |

## 10. Conclusão

O núcleo científico publicável da primeira investigação é menor e mais robusto do que o inventário completo de possibilidades: **Landsat 8/9 ST sazonal + MapBiomas C11 2025 + camadas Landsat de qualidade/suporte**, com análise em escala municipal e limitações explícitas.

A execução V3 confirma processamento orbital e produtos derivados, mas também mostra que a resolução térmica não sustenta inferência por parcela de 1 ha e que os perfis radiais ainda são descritivos. O site deve ensinar essas limitações como parte da investigação, não escondê-las.

Esta auditoria não altera os CSVs canônicos, não cria IDs, não publica rasters e não promove produtos candidatos. A próxima etapa é reconciliar os registros existentes e a lacuna Landsat/USGS, antes de construir o manifesto público da investigação.
