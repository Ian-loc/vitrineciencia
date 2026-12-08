# Auditoria de qualidade dos ativos visuais — investigação de Lavras

**Data:** 3 de dezembro de 2026  
**Execução examinada:** `Produtos_V3/runs/20261202T181857Z`  
**Fonte de evidência:** arquivos efetivamente presentes no Drive, `manifest.json`, `analysis_checklist.json`, tabelas de suporte e inspeção visual dos PNGs.  
**Estado:** nenhum mapa ou gráfico desta execução está aprovado para publicação no site.

## 1. Síntese da execução

O checklist confirma que a análise orbital municipal está pronta, mas não que todas as dimensões do estudo estejam completas:

| Indicador | Estado verificado |
|---|---:|
| Áreas de estudo | 12 |
| Área de cada parcela | 1 ha |
| Manifesto de dados orbitais | 1 entrada |
| Manifesto de voos/dados de drone | 0 entradas |
| Rasters de drone processados | 0 |
| Raster Landsat LST | Presente |
| Raster QA Landsat | Presente |
| Raster NOBS | Presente |
| Raster MapBiomas C11 2025 | Presente |
| Cobertura municipal Landsat válida | 74,23% |
| Pixels térmicos válidos por parcela | mínimo 0; máximo 1 |
| Zonas radiais | 120 (12 áreas × 10 faixas) |
| Largura das faixas | 100 m |
| Distância radial máxima | 1.000 m |
| Pares de faixas sobrepostas | 6 |
| Zonas radiais térmicas sinalizadas com baixo suporte | 10 |
| Estado geral de dados reais | `partial_inputs_pending` |

O checklist também registra que a parcela 0.2 não possui pixel Landsat térmico válido e que seus primeiros 700 m radiais não têm suporte térmico válido. As parcelas são unidades amostrais; pixels não são réplicas independentes.

Arquivos de controle:
- [Manifesto da execução](https://drive.google.com/file/d/18qxKoSXKT8mYLZOeMWxM4AgrrBYzg5pK/view)
- [Checklist de análise](https://drive.google.com/file/d/11sPC5wrdz3Ip9KdStBeJD6EcU8AAWPUW/view)
- [Estatísticas municipais e por parcela](https://drive.google.com/file/d/1Ug1oqOHW3Eank6lJXDSgFQKNBvDqBqTS/view)
- [Resumo térmico radial por faixa](https://drive.google.com/file/d/1bp1uLD653kKFjBcq2HCsq--0dbsEaxUt/view)
- [Pares de faixas sobrepostas](https://drive.google.com/file/d/1D8RGh-NOePfV0fA1SGwzkI4SPZObXcWv/view)

## 2. Inspeção dos mapas

| Ativo | Evidência observada | Decisão |
|---|---|---|
| [Mapa municipal de Landsat LST](https://drive.google.com/file/d/10EAtyD_7w9jV9bT861YUo-TJKKVTP4la/view) | O título está cortado nas duas extremidades. A máscara NoData aparece como área branca extensa, mas não está suficientemente explicada na composição. Eixos são identificados genericamente como X/Y do raster. | **Não publicar ainda.** Reexportar com título curto, legenda explícita de dado válido/NoData, CRS, escala gráfica, período e cobertura válida. |
| [Mapa municipal MapBiomas C11](https://drive.google.com/file/d/1EOLHILYnwojST4othe0RQh3Kwv1khjNY/view) | A legenda/corbar apresenta códigos numéricos de classe, sem nomes. O mapa não é interpretável sem consultar uma tabela externa. | **Não publicar ainda.** Reexportar como mapa categórico com cores e nomes oficiais das classes; evitar barra contínua para códigos nominais. |
| [Mapa das faixas radiais](https://drive.google.com/file/d/1rBm0Xe5f8G-H1M04Gtffqk1gHtMR-Za2/view) | Mostra as áreas e as distâncias radiais, mas a leitura pública precisa explicar o significado das cores, a largura de 100 m, a distância máxima de 1.000 m e a sobreposição entre faixas. | **Candidato após revisão.** Incluir escala, CRS, legenda autoexplicativa e nota sobre os seis pares sobrepostos; não sugerir independência espacial. |

## 3. Inspeção dos gráficos

| Ativo | Evidência observada | Decisão |
|---|---|---|
| [Perfil radial de Landsat LST](https://drive.google.com/file/d/1hgq-ily4qLyZin_5sPNIjExlECB9LOxE/view) | Título cortado; muitas séries coloridas competem com a média e a dispersão. O suporte varia entre faixas e a figura não deixa suficientemente explícito o número de áreas com dado/ suporte adequado em cada faixa. | **Não publicar ainda.** Reexportar com título curto, amostra válida por faixa, média ± desvio-padrão claramente identificados e nota de caráter descritivo. Manter trajetórias por área apenas se legíveis e justificadas. Não usar testes inferenciais com faixas como réplicas. |
| [Composição radial de cobertura e uso da terra](https://drive.google.com/file/d/1dbIv6BUkUwoWCn0IvX1RxTMqN_MN0lNS/view) | Eixos e séries são identificados por códigos de classe, sem nomes. | **Não publicar ainda.** Substituir códigos por nomes oficiais da Coleção 11, informar denominador/área e manter apenas classes interpretáveis. |
| [Contexto térmico por parcela versus município](https://drive.google.com/file/d/1K9X5BzX_VIZpF_2Q8m-21Vu0FTXGHN9Y/view) | Composição muito comprimida e visualmente pouco legível. Mais importante: o checklist registra no máximo um pixel térmico por parcela e nenhum pixel em pelo menos uma parcela. | **Excluir como comparação de médias térmicas por hectare.** Se necessário, substituir por diagnóstico de suporte/contagem de pixels válidos, sem apresentar o valor do pixel como temperatura representativa da parcela. |
| [Cobertura por parcela versus município](https://drive.google.com/file/d/13qAypmCbT_Prb12TimIYS_VqYwc0JB0M/view) | O gráfico usa códigos de classes sem nomes, com diferenças percentuais pequenas e difícil leitura. | **Não publicar nesta forma.** Reavaliar se a comparação responde à pergunta; se mantida, usar classes nomeadas, unidades/denominadores claros e uma visualização mais legível. |

## 4. Regras para reexportação

Antes de promover qualquer ativo para `assets/` ou para uma página pública, exigir:

1. título curto, completo e sem corte;
2. variável e unidade explícitas;
3. período e composição temporal claramente identificados;
4. resolução da grade separada do suporte espacial efetivo;
5. CRS e escala gráfica apropriados;
6. legenda com nomes das classes, quando categórico;
7. NoData representado e explicado, nunca convertido em zero;
8. cobertura válida e número de observações/suporte informados;
9. fonte, produto, versão e proveniência identificados;
10. nota de limitações coerente com o desenho amostral e a dependência espacial;
11. versão de exportação rastreável ao script e aos dados que a produziram.

## 5. Limites científicos que devem permanecer no site

- Landsat LST é temperatura radiométrica da superfície, não temperatura do ar.
- A mediana sazonal abril–julho de 2026 não representa uma cena instantânea e não é pareável diretamente com voos de drone realizados em horários/condições distintos.
- A grade nativa de entrega Level-2 é 30 m; o suporte térmico efetivo e a grade de análise deste caso são 100 m.
- A cobertura municipal válida é parcial (74,23%); NoData deve permanecer explícito.
- Uma parcela de 1 ha recebe no máximo um pixel térmico válido, e a parcela 0.2 não recebe nenhum. Não há base para médias térmicas representativas por hectare.
- Faixas radiais têm largura de 100 m, podem se sobrepor e não são réplicas independentes. O checklist registra seis pares sobrepostos e dez zonas térmicas com baixo suporte.
- A execução não processou rasters de drone: manifesto de drone com zero linhas e zero rasters processados. Não apresentar fusão orbital–drone como resultado realizado.
- Não declarar SUHII validada, efeito causal da vegetação ou estimativa térmica por parcela sem um desenho adicional e evidência adequada.

## 6. Próxima tarefa técnica

Localizar o notebook/script que gerou os PNGs, corrigir a função de exportação e reexportar primeiro os três mapas municipais/radiais e os dois gráficos radiais. Excluir a comparação térmica por parcela como resultado; caso seja útil, substituí-la por um diagnóstico de suporte válido. Só depois de revisão visual e científica os arquivos devem ser incorporados ao site.

Esta auditoria é uma triagem de publicação, não uma validação radiométrica completa dos rasters nem uma reanálise estatística dos dados.

## 7. Reexportação do mapa térmico municipal

A versão para a Vitrine substitui o PNG inspecionado na seção 2. O mapa
usa o [GeoTIFF térmico](https://drive.google.com/file/d/1SrkL_KlcZKQtx1s0U636NmG69zwKsvBB/view)
indicado no [manifesto orbital](https://drive.google.com/file/d/1rgDfNyg8H9g0-7m2BkfzvQot88_MmER-/view)
e o [limite municipal da execução](https://drive.google.com/file/d/1qZkO2f56J7YMfFjxruNP472FVvZhNadf/view).
O notebook de origem contém o identificador da execução `20261202T181857Z`
e as rotinas que geraram os mapas auditados.
[Notebook de origem](https://drive.google.com/file/d/1MOhw-duoc7RvCYDa1PBd4gl5KTL_eUEJ/view)

O mapa preserva a grade de 100 m e usa NoData explícito. O script confere
41.872 pixels válidos entre 56.405 pixels municipais, bem como os valores
mínimo, mediano e máximo em °C, contra a
[auditoria do recorte](https://drive.google.com/file/d/1mN1dFeeDCe5ASkTxNC9xIvvFc3InBSx6/view).
O manifesto informa escala 1 e deslocamento 0 para o GeoTIFF já em °C.
O mapa apresenta o padrão municipal e omite a posição das parcelas de 1 ha.

Para reproduzir com GDAL (bindings Python), NumPy e Matplotlib,
use os três arquivos de entrada acima com seus nomes originais:

```sh
python3 scripts/render_lavras_lst_map.py \
  landsat89_lst_median_2026_apr_jul_lavras_100m.tif \
  limite_municipal_lavras.gpkg \
  municipal_raster_mask_audit.csv \
  assets/investigacoes/lavras-landsat-lst.webp
```

## 8. Reexportação do mapa municipal de cobertura e uso da terra

O mapa usa o [GeoTIFF MapBiomas C11 2025](https://drive.google.com/file/d/1FJ1mt_ltBtgU6VNnQdwHj-F4mlK1mUSg/view)
indicado na auditoria de entradas. O recorte reproduziu os 626.979
pixels municipais válidos da [auditoria do recorte](https://drive.google.com/file/d/1mN1dFeeDCe5ASkTxNC9xIvvFc3InBSx6/view).
As 14 classes presentes foram conferidas contra o
[CSV de cores e códigos publicado pelo MapBiomas](https://github.com/mapbiomas/user-toolkit/blob/master/legend-colors/coverage/brazil-collection-11.0.csv).
A legenda é categórica e usa os nomes em português. A extensão fora do
município permanece em branco.

```sh
python3 scripts/render_lavras_landcover_map.py \
  mapbiomas_c11_2025_lavras_30m.tif \
  limite_municipal_lavras.gpkg \
  municipal_raster_mask_audit.csv \
  assets/investigacoes/lavras-mapbiomas-c11.webp
```


## 9. Pranchas de comparação espacial (Atlas)

Foram recuperados os mesmos GeoTIFFs, o limite municipal e a auditoria citados nas seções 7 e 8. A execução de `scripts/render_lavras_comparison.py` conferiu CRS EPSG:31983, orientação, resolução, máscara municipal e estatísticas originais. Reproduziu 41.872/56.405 células térmicas válidas e 626.979/626.979 células MapBiomas. Extensão comum E 480000–515000 m, N 7630000–7665000 m; quadrícula A1–G7 de 5 km; mesma área gráfica. Sem reamostragem analítica. Paleta inferno 18–44 °C, cinza NoData, classes e cores MapBiomas C11 preservadas. Relatório de hashes, transformações e contagens: [lavras_comparison_audit.json](lavras_comparison_audit.json). As pranchas originais permanecem disponíveis. A quadrícula orienta localização aproximada, não define réplicas nem permite extrair valores precisos das cores.

Reprodução (rasterio, fiona, numpy, matplotlib): `python scripts/render_lavras_comparison.py landsat89_lst_median_2026_apr_jul_lavras_100m.tif mapbiomas_c11_2025_lavras_30m.tif limite_municipal_lavras.gpkg municipal_raster_mask_audit.csv assets/investigacoes`.
