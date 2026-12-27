# Lavras — reproduzir as evidências da Vitrine Ciência

A investigação pública explica a termorregulação na paisagem. Este complemento técnico permite reproduzir produtos específicos sem interromper a narrativa. O estudo ampliado está em desenvolvimento: a disponibilidade de observações não demonstra associação ecológica, causalidade ou eficácia de intervenções.

## 1. Disponibilidade de observações, 2018–2026

**Reprodução completa do gráfico a partir da tabela agregada real**, sem autenticação e sem serviços externos. Python 3.10+ (biblioteca padrão).

A partir da raiz do repositório:

```sh
python reproducibility/lavras/render_thermal_coverage.py reproducibility/lavras/thermal_coverage_counts.csv /tmp/lavras-disponibilidade-atlas.svg
```

- [Tabela de contagens](thermal_coverage_counts.csv) (10 classes, zero incluído).
- [Script](render_thermal_coverage.py).
- [Produto gráfico](../../assets/investigacoes/lavras-disponibilidade-atlas.svg).
- [Manifesto de entradas e saídas](manifest.json).

A tabela agrega 2.127 áreas e 18 janelas por área. Cada ano passa se as duas estações têm ao menos 80% de cobertura válida, computada pelo protocolo V4.4.4 com pelo menos duas observações claras por célula. Ao menos sete anos são exigidos. A opção `--qa-csv /caminho/qa_candidatos.csv` verifica novamente as contagens quando a tabela original está disponível; esta última não integra o pacote público. A aquisição original em Earth Engine não é reproduzida por este script. O resultado descreve disponibilidade de informação, não temperatura ou área municipal.

## 2. Mapas comparáveis — temperatura e cobertura da terra

- [Mapa térmico Atlas](../../assets/investigacoes/lavras-landsat-atlas.webp) e [mapa MapBiomas Atlas](../../assets/investigacoes/lavras-mapbiomas-atlas.webp).
- [Script de renderização](../../scripts/render_lavras_comparison_atlas.py) e [auditoria de dados e hashes](lavras_atlas_map_audit.json).
- [Pranchas originais claras](../../assets/investigacoes/lavras-landsat-referencia.webp) e [cobertura clara](../../assets/investigacoes/lavras-mapbiomas-referencia.webp).
- [Auditoria das fontes e recortes](../../docs/audits/INVESTIGATION_VISUAL_ASSET_AUDIT_LAVRAS_2026-12-03.md).

Ambiente de referência: Python 3, dependências em `requirements-maps.txt`. Instalar em ambiente virtual. Requer os dois rasters derivados originais, limite municipal e auditoria CSV listados no manifesto (arquivos de origem não empacotados neste incremento). O limite foi recuperado de acervo municipal previamente utilizado; o ano do limite não consta do arquivo, portanto não presumir que seja equivalente à malha IBGE mais recente. Não usar um raster de outro período ou versão como substituto silencioso.

```sh
python -m pip install -r reproducibility/lavras/requirements-maps.txt
python scripts/render_lavras_comparison_atlas.py \
  landsat89_lst_median_2026_apr_jul_lavras_100m.tif \
  mapbiomas_c11_2025_lavras_30m.tif \
  limite_municipal_lavras.gpkg municipal_raster_mask_audit.csv /tmp/lavras-atlas
```

O script confere máscaras, projeção, resolução, contagens e estatísticas, utiliza a grade original de cada raster e gera as duas pranchas e um relatório. Compare os SHA-256 das entradas com o manifesto antes de executar. A reprodução foi realizada no ambiente local com esses insumos; **a aquisição orbital integral e a disponibilização pública dos insumos exatos permanecem pendentes**. A saída binária pode variar em outras versões de bibliotecas e fontes; comparar também valores e geometria, não apenas hash gráfico.

Fontes: [USGS Landsat Collection 2 Surface Temperature](https://www.usgs.gov/landsat-missions/landsat-collection-2-surface-temperature) e [MapBiomas Brasil](https://brasil.mapbiomas.org/), Coleção 11, ano 2025. Atribuição e termos dos provedores permanecem aplicáveis. As pranchas preservam as cores das classes MapBiomas, a escala inferno 18–44 °C, o cinza de lacunas e a geometria. A quadrícula de 5 km localiza, não amostra.

## 3. Piloto de 2025 — contraste sazonal descritivo

O gráfico e os três perfis utilizam o recorte autorizado de 22 pares completos (de 27 candidatos). As unidades são anônimas; os valores são arredondados a 0,1 °C, os percentuais a 0,1 ponto percentual. As duas janelas correspondem a outubro de 2024–março de 2025 e abril–setembro de 2025. O procedimento de seleção, QA e as fontes constam na [projeção editorial](pilot_seasonal_projection.json). A seleção dos exemplos usa composição ambiental e superfície construída, não a resposta térmica.

```sh
python reproducibility/lavras/render_pilot_seasonal.py reproducibility/lavras/pilot_seasonal_projection.json /tmp/lavras-piloto-sazonal.svg
```

[Produto gráfico](../../assets/investigacoes/lavras-piloto-sazonal.svg) · [Manifesto](manifest.json). A projeção não inclui coordenadas, identificação original, tabelas brutas ou inferências; reproduz-se o gráfico, não a aquisição e curadoria originais. Os pares não representam o município nem um resultado definitivo da pesquisa multianual.

## 4. Próximos produtos — não apresentados como resultados definitivos

| Produto | Gate para incorporação |
|---|---|
| Morfologia construída (GHSL) | Confirmar delineamento, unidades e suporte Built-S/H/V; separar descrição dos candidatos de resultados finais |
| Indicadores espectrais | Verificar máscaras, suporte de 10/20 m, janelas e cobertura conjuntamente aceita |
| Contrastes sazonais multianuais | Série de pares válida; incerteza e denominadores por área; o piloto de 2025 não a substitui |
| Composição–temperatura | Delineamento aprovado; controle de suporte, dependência espacial, incerteza e limites de inferência |

Não disponibilizar versões não revisadas do manuscrito ou resultados inferenciais. Os scripts de aquisição e análise ampliada serão incorporados quando identificados, auditados e aptos para uso independente, sem credenciais ou dependências privadas implícitas. A reprodução de figuras não equivale a reproduzir toda a pesquisa.

## Leitura guiada das pranchas municipais

[Marcadores e amostras de cor das duas imagens publicadas](guided_map_examples.json). Os marcadores F, P e U são sobrepostos às pranchas sem modificar seus bytes, geometrias, escalas ou legenda. Posições normalizadas comuns foram conferidas no mesmo ponto das duas imagens. As faixas são aproximações visuais entre marcas da legenda contínua, não estimativas novas de temperatura, nem pontos do estudo-piloto. O dado orbital original não integra o pacote.
