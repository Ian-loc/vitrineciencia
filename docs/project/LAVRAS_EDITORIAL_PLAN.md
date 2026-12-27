# Lavras — plano editorial e de experiência de investigação científica

**Decisão de 27/12/2026 (America/Sao_Paulo).** Implementar incrementalmente na Vitrine Ciência; preservar propósito, identidade Atlas e estrutura das investigações. O conteúdo deve aproveitar dados reais derivados de sensoriamento remoto orbital sem reproduzir o artigo ou suas análises estatísticas. Aceite científico e autorização para divulgação de resultados inéditos continuam sendo gates separados do aceite do plano.

Base pública: `d26a481fca05174a5976c1561b128523eaa56a98` (#345); candidato: #344, HEAD inicial `79db423120a51a257ffead6b75812c8910284dcf`. Gestão: [MEI-20](https://linear.app/ianloc/issue/MEI-20/encerrar-ciclo-de-estabilizacao-da-vitrine-ciencia-dezembro-de-2026). Padrões vigentes: [editorial](../governance/INVESTIGATION_EDITORIAL_STANDARD.md) e [visual](../governance/INVESTIGATION_VISUAL_STANDARD.md). #347 permanece frente documental separada, sem duplicar seu diff.

## Finalidade e recorte

**Pergunta:** por que locais de uma mesma paisagem aquecem de maneiras diferentes, e por que esses contrastes variam ao longo do ano? A trajetória é reconhecer o fenômeno, compreender os mecanismos ecológicos, interpretar evidências e pensar em respostas e indicadores.

- Rigor: distinguir temperatura radiométrica superficial de temperatura do ar, conforto, exposição e intensidade de ilha de calor; registrar contexto, suporte, período, unidade, QA, procedência e denominadores. Não inferir causalidade ou eficácia de intervenções.
- Flexibilidade: reusar ilustrações, mapas, dados e gramática visual; reorganizar ou adaptar para melhor cumprir função narrativa. Número de peças é uma meta de concisão, não uma restrição científica.
- Escopo: acervo orbital; nenhum dado de drone, campo, social ou modelagem causal é incorporado como evidência. Não alterar artigo, notebook, catálogo canônico ou outras investigações.
- Direitos: este documento é a versão publicável do plano; não contém tabelas de resultados inéditos, geometrias candidatas, links privados, manuscrito nem autoria provisória. Seleção e transformação privada precedem eventual divulgação. O repositório e as PRs são públicos.

## Percurso editorial

| Etapa / rota relativa a investigacoes/ilhas-de-calor/ | Decisão |
| --- | --- |
| 01 / | Preservar o balanço de energia e a distinção superfície/ar; conectar contrastes espaciais e temporais. |
| 02 /fenomeno/ | Reusar os esquemas de sombra, água, forma e composição/configuração; não apresentar configuração como medida já analisada. |
| 03 /caso-lavras/ | A: onde o calor aparece? Comparação municipal alinhada; B: o que diferencia as paisagens? Perfis comparáveis e tarefa de leitura; C: como o contraste muda com a época? Pares sazonais somente quando autorizados. A faixa de leitura crítica distingue lacuna de valor baixo. |
| 04 /impactos/ | Conectar padrões observados a hipóteses de intervenção e indicadores de acompanhamento; não prometer benefícios não medidos. |
| Complemento /dados-orbitais/ | Fonte, papel, período, escala, QA, limites; ligação a fichas específicas e documentação de reprodução. Não virar aula de GEE ou painel de auditoria. |

## Matriz de incorporação

| Acervo | Decisão | Gate |
| --- | --- | --- |
| Mapas municipais Landsat 2026 e MapBiomas C11 2025 | Preservar comparador, legenda, quadrícula de localização, ampliação e referência espacial. | Já publicados; preservar máscara, suporte efetivo de ~100 m para LST e grade de 30 m da C11. |
| Controle agregado de observações (#344): F02/F05/F06/F07 como referências | Manter a figura agregada já presente na PR na página complementar. Na leitura principal, distinguir ausência de dado e temperatura baixa. | Não incorporar lacunas georreferenciadas individuais ou novas tabelas privadas; não atribuir causa local antes de diagnóstico. |
| F12–F14, piloto estático, MapBiomas C4 10 m e GHSL | Adaptar perfis comparáveis por composição e superfície construída. | Escolha ambiental predefinida, não por resultado térmico; Built-S de 2018 e Built-V de 2020 não são série anual; não confundir C4 com C11. |
| F16/F17/F20 e piloto sazonal | Reexpressar em gráfico pareado conciso, mesma escala de °C, seleção e alternativa textual. | Divulgação dos resultados e eventual localização depende de autorização; manter controles especiais separados; não tratar pares como amostra municipal. |
| F18/F19/F27 e atlas de rasters histórico | Reaproveitar apenas para aprofundamento, se QA, CRS, máscara, período e função estiverem conferidos. | NDVI/NDMI são proxies, não fluxo; NDBI é inverso de NDMI neste processamento. Não misturar baseline com piloto corrigido. |
| F08–F11/F15/F28–29, F21–26/F30 | Manter fora da narrativa pública nesta etapa. | Delineamento e inferência da série ampliada não homologados. Não reproduzir modelos, scripts científicos ou conclusões do artigo. |

Fonte e reprodução: [pacote de Lavras](../../reproducibility/lavras/README.md), [auditoria](../audits/LAVRAS_V44_EVIDENCE_UPDATE_2026-12-08.md). LST e MapBiomas C11: DR0143/DP000868 e DR0010/DP000862. Copernicus Data Space DR0047 identifica acesso à plataforma, não um produto específico Sentinel-2. GHSL e outros produtos só têm ficha própria após decisão curatorial; referenciar provedor/coleção verificados sem inventar IDs.

## Execução e aceite

1. **VC-L01 — baseline e registro.** Reconciliar #344 com main; não restaurar tema antigo ou diffs obsoletos. Registrar este plano, atualizar MEI-20 e confirmar fronteira do pacote.
2. **VC-L02 — composição editorial.** Reorganizar a etapa 03 e seu complemento, com os mapas e evidência agregada já disponíveis. Controlar ligações, leitura, ampliação e hierarquia; não adicionar placeholders de resultados inéditos. Pode avançar sem o gate de divulgação.
3. **VC-L03 — evidência quantitativa aprovada.** Preparar em ambiente privado perfis e gráfico pareado do piloto; publicar apenas projeção mínima autorizada, com fonte, período, unidade, suporte, n, QA e manifesto de transformação. Sem CSVs brutos, geometrias privadas, tabelas de inferência ou regressão. Não substituir o mapa de 2026 com observações de 2025.
4. **VC-L04 — transições e fontes.** Integrar às quatro etapas e aos registros do catálogo; complementar com produtos pertinentes sem expandir o corpus automaticamente. Links diretos a fontes e às soluções.
5. **VC-L05 — aceite e consolidação.** Build e validações canônicas, smoke/QA visual do SHA; desktop/tablet/mobile, teclado, foco, alternativas textuais, impressão, links e ausência explícita. Testar compreensão por leitor novo. Merge/publicação exigem autorização específica; site atual permanece referência até o aceite.

Arquitetura: HTML/CSS/JS estático, componentes já existentes e GitHub Pages; sem backend, nova biblioteca de mapas, federação, duplicação de rotas ou novo pipeline estatístico. Pranchas preservam escalas e cores informativas, respeitam contraste, acessibilidade e ampliação. Conteúdo fundamental não depende de JS. A Vitrine apresenta a evidência necessária à investigação, não o diário de processamento.

**Estado de entrega:** plano autorizado para execução incremental. O conteúdo já público e os derivados agregados presentes em #344 podem ser revisados como candidato. Autorizado em 27/12 o recorte descritivo do piloto: 22 pares anônimos e três perfis, sem coordenadas, IDs originais, tabelas brutas ou inferências. Uma nova série, resultados inferenciais ou outros dados inéditos seguem fora de escopo. Critério de parada: encerrar o incremento técnico quando verificado, registrar o gate remanescente, não repetir validações sem mudança.

**Incremento VC-L03/04 (27/12):** recorte autorizado incorporado como projeção arredondada, gráfico SVG reprodutível, perfis, seleção ambiental e transições entre as quatro etapas. Documentação de reprodução e QA no pacote Lavras. Preservados os mapas municipais, as rotas e o acervo. Aceite científico/visual final e merge continuam separados.


## Ajuste de trajetória aprovado em 27/12/2026 — experiência, mecanismo, evidência e resposta

A experiência térmica cotidiana passa a abrir a investigação. Mantêm-se quatro rotas e navegação, o Atlas, as figuras e os resultados descritivos autorizados. O objetivo é explicar a heterogeneidade térmica das paisagens e sua relação com a vida, não reproduzir um estudo científico.

1. O fenômeno começa pelo calor percebido na rua, em áreas agrícolas e na floresta. Panorama conceitual; estimativa nacional de óbitos associados a ondas de calor de 2000–2019 divulgada pela Fiocruz em 2026; painel de Excesso de Calor do Ministério da Saúde. Distinguir temperatura de superfície, do ar e sensação.
2. A explicação ecológica reúne prancha realista, cinco conceitos no fluxo, setores comparativos e esquema físico redesenhado em formato vetorial como aprofundamento. Ilhas de calor urbanas são um contraste com referência definida, não sinônimo de qualquer mancha quente.
3. Lavras: mapas reais em destaque; comparação primária dos três exemplos de 2025 (medianas de LST por unidade de 10 ha, não médias de classe ou temperatura do ar). Contraste sazonal dos 22 pares permanece acessível em aprofundamento. Fontes e QA técnico mantidos no complemento, sem divulgar dados inéditos adicionais, modelos ou manuscrito.
4. Respostas retomam a experiência inicial e conectam sombra, água, refúgios, uso dos espaços e acompanhamento de resultados.

Mantêm-se as correções de qualidade visual, hierarquia de títulos, respiro e contraste. [Fiocruz, 2026](https://efa2030.fiocruz.br/brasil-registrou-120-mil-mortes-associadas-a-ondas-de-calor-em-20-anos/) · [Painel do Ministério da Saúde](https://clima.saude.gov.br/?modo=ehf) · [EPA, ilhas de calor](https://www.epa.gov/heatislands/what-are-heat-islands).
