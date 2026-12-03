# Arquitetura da plataforma educativa e de investigações científicas — Vitrine Ciência

**Data:** 3 de dezembro de 2026  
**Status:** proposta arquitetural para revisão; não é autorização para publicar conteúdo científico ainda não validado  
**Repositório canônico:** Ian-loc/vitrineciencia  
**Base de trabalho:** main, commit 2678bd662a8c6fe33ad405748430a82e2242cb37  
**Escopo inicial:** investigação demonstrativa sobre ilhas de calor superficiais em Lavras (MG), baseada exclusivamente em dados e produtos de sensoriamento remoto orbital.

---

## 1. Decisão arquitetural

A Vitrine Ciência ganhará uma camada editorial e educativa chamada **Investigações científicas**, integrada ao site atual e conectada ao catálogo de dados já existente.

A nova camada não substituirá o catálogo, não duplicará suas fichas e não será um portal técnico de processamento. Sua função será organizar uma trajetória compreensível entre:

**fenômeno ecológico → explicação dos mecanismos → dados orbitais capazes de observá-lo → exemplo de investigação com esses dados → acesso às fontes originais.**

Uma camada posterior acrescentará tutoriais de descoberta, obtenção, processamento e análise. Essa camada será prevista na arquitetura, mas não será publicada como conteúdo vazio nem antecipada nesta primeira entrega.

A unidade principal de navegação será a **investigação científica**, e não o arquivo, o sensor, a instituição ou o formato de distribuição.

## 2. Problema que a arquitetura resolve

O catálogo atual responde principalmente a perguntas como “quais fontes e conjuntos de dados existem?” e “como posso acessá-los?”. A camada de investigações responderá a outra pergunta:

> **Como posso compreender um fenômeno ambiental e acompanhar uma investigação que utiliza dados reais para estudá-lo?**

As duas experiências são complementares:

- **Catálogo:** descoberta, curadoria, comparação, proveniência e encaminhamento para os dados.
- **Investigações:** contexto científico, explicação, leitura de evidências e demonstração de uso.
- **Guias futuros:** instruções para o usuário reproduzir ou adaptar procedimentos de obtenção e análise.

A página de investigação deve encaminhar o usuário ao registro correspondente na Vitrine sempre que uma fonte, plataforma ou conjunto de dados já estiver catalogado. A ficha do catálogo continua sendo a autoridade para identidade, proveniência, condições de acesso e rotas verificadas.

## 3. Escopo e fronteiras do primeiro módulo

### Incluído

- dinâmica térmica da paisagem;
- distinção entre ilha de calor atmosférica e ilha de calor superficial;
- balanço de energia da superfície e fatores ecológicos/territoriais associados;
- sensoriamento remoto orbital;
- produtos térmicos, ópticos e temáticos derivados de satélites;
- fontes e plataformas públicas ou comerciais relevantes, com suas condições reais de acesso;
- estudo demonstrativo de Lavras, utilizando somente produtos orbitais;
- mapas, imagens, gráficos e outros produtos derivados de dados orbitais, desde que tenham proveniência e limitações documentadas;
- links internos para registros da Vitrine e links externos para os provedores originais.

### Excluído desta etapa

- dados de drones, sensores embarcados em aeronaves e levantamentos de campo;
- integração drone–satélite;
- tutoriais de DJI, WebODM, processamento térmico de drones ou fotogrametria;
- exposição de código, scripts e detalhes de implementação da infraestrutura;
- estatística avançada, inferência causal ou discussão metodológica extensa;
- backend, API pública nova ou consulta síncrona a APIs de provedores;
- publicação de rasters brutos ou produtos derivados sem verificação de licença, atribuição e autorização.

A distinção entre temperatura da superfície e temperatura do ar deverá ser explícita em todo o módulo. Produtos ópticos, mapas de cobertura da terra e índices de vegetação podem ajudar a interpretar os padrões térmicos, mas não são medições de temperatura.

## 4. Princípios de projeto derivados de referências institucionais

A arquitetura foi desenhada após examinar referências oficiais de educação científica, descoberta de dados, visualização e acessibilidade.

### 4.1 NOAA — Data in the Classroom

O módulo NOAA sobre ilhas de calor parte de perguntas de investigação e conecta explicações a mapas, gráficos, dados e consequências no mundo real. A página para professores descreve cinco aulas progressivas e recursos de apoio; a página para estudantes apresenta mapas, aplicativos, vídeos e mídia interativa. A página institucional sobre a abordagem pedagógica descreve níveis graduais de participação, desde a introdução orientada até a investigação conduzida pelo estudante, além de StoryMap, guia do professor e atividades.

**Princípio adotado:** a pessoa não deve receber primeiro uma lista de datasets. Deve começar com uma pergunta ambiental, compreender o fenômeno, observar evidências e então chegar aos dados e às fontes.

Referências:
- NOAA, Data in the Classroom: https://www.noaa.gov/office-education/data-in-the-classroom
- NOAA, About Data in the Classroom: https://www.noaa.gov/office-education/data-in-the-classroom/about
- NOAA, Investigating Heat Islands — For Teachers: https://www.noaa.gov/office-education/data-in-classroom/heat-islands-for-teachers
- NOAA, Investigating Heat Islands — For Students: https://www.noaa.gov/office-education/data-in-classroom/heat-islands-for-students

### 4.2 NASA — My NASA Data

A NASA organiza recursos sobre ilhas de calor relacionando atmosfera, geosfera e biosfera, com story maps, minilições e visualizações de dados da Terra.

**Princípio adotado:** a explicação deve conectar processos físicos e ecológicos, escalas espaciais e observações orbitais, em vez de reduzir o fenômeno a um mapa de temperaturas.

Referência:
- NASA, Urban Heat Island Resources From My NASA Data: https://www.nasa.gov/stem-content/urban-heat-island-resources-from-my-nasa-data/

### 4.3 NASA Earthdata — descoberta e acesso

A documentação de Earthdata Search organiza a descoberta por área geográfica, período, coleção, instrumento, organização e palavras-chave. Também separa a descoberta de uma coleção da seleção e obtenção de arquivos específicos.

**Princípio adotado:** a página de dados deve permitir que a pessoa refine a busca por características científicas e espaciais compreensíveis. A ficha resumida deve levar à documentação e ao ponto de acesso do produto original.

Referências:
- NASA Earthdata Search: https://search.earthdata.nasa.gov/
- NASA LP DAAC, Getting Started with Earthdata Search: https://earthdata.nasa.gov/s3fs-public/2024-08/Getting_Started_with_Earthdata_Search.pdf
- NASA Earth Science Data Systems, Data Product Development Guide v2.0: https://www.earthdata.nasa.gov/s3fs-public/2024-07/ESDS-RFC-041%20DPDG%20V2.0.pdf

### 4.4 US Web Design System — busca e visualizações

As recomendações do USWDS favorecem busca simples, campo claramente identificado, manutenção do termo pesquisado nos resultados e ausência de busca avançada como padrão. Para visualizações, recomendam uma mensagem central, explicação em linguagem comum, acesso à fonte e representação alternativa dos dados em tabela; informação essencial não deve depender de hover.

**Princípio adotado:** filtros progressivos e enxutos, visualizações interpretáveis sem interação obrigatória e acesso à tabela ou aos dados subjacentes quando possível.

Referências:
- USWDS, Search: https://designsystem.digital.gov/components/search/
- USWDS, Data visualizations: https://designsystem.digital.gov/components/data-visualizations/

### 4.5 Acessibilidade

A implementação seguirá WCAG 2.2 como referência de projeto: conteúdo perceptível, operável por teclado, compreensível e robusto. Mapas, imagens, gráficos e controles terão alternativas textuais ou tabulares adequadas.

Referência:
- W3C, Web Content Accessibility Guidelines 2.2: https://www.w3.org/TR/WCAG22/

---

## 5. Arquitetura de informação e mapa de páginas

A navegação será hierárquica. O usuário poderá seguir a sequência educativa, mas também poderá entrar diretamente na página de dados ou no estudo de caso.

### 5.1 Árvore de páginas

    Vitrine Ciência
    ├── Início
    ├── Explorar dados                  [catálogo atual]
    ├── Dados detalhados               [catálogo atual]
    ├── Investigações científicas      [nova seção]
    │   └── Ilhas de calor superficiais
    │       ├── Visão geral da investigação
    │       ├── O fenômeno
    │       ├── Dados de satélite
    │       ├── Estudo de caso: Lavras
    │       └── Como investigar         [etapa futura; não publicar vazia]
    ├── Sobre a Vitrine
    └── Sobre o acervo

### 5.2 Rotas propostas

| Página | Rota proposta | Função |
|---|---|---|
| Índice de investigações | /investigacoes/ | Apresentar as investigações disponíveis e orientar a escolha |
| Hub da investigação | /investigacoes/ilhas-de-calor/ | Apresentar pergunta central, percurso e conexões entre páginas |
| O fenômeno | /investigacoes/ilhas-de-calor/fenomeno/ | Explicar processos ecológicos e físicos |
| Dados de satélite | /investigacoes/ilhas-de-calor/dados-orbitais/ | Descobrir produtos, imagens, missões e fontes de acesso |
| Estudo de caso | /investigacoes/ilhas-de-calor/lavras/ | Demonstrar o uso de dados orbitais em uma investigação real |
| Como investigar | /investigacoes/ilhas-de-calor/como-investigar/ | Reservada para guias técnicos futuros; não publicar até haver conteúdo validado |

A rota é uma proposta de arquitetura. Não se deve criar uma página pública apenas para ocupar cada endereço previsto.

## 6. Responsabilidade editorial de cada página

### 6.1 Índice de investigações — /investigacoes/

**Pergunta respondida:** que fenômenos e processos posso explorar na Vitrine?

Conteúdo:
- apresentação curta da proposta educativa;
- investigações disponíveis, organizadas por fenômeno e território;
- indicação do tipo de evidência utilizada (por exemplo, dados orbitais);
- acesso direto à investigação de ilhas de calor em Lavras;
- espaço para investigações futuras.

Não terá filtros complexos enquanto houver poucas investigações. A busca só será introduzida quando o volume de investigações justificar esse mecanismo.

### 6.2 Hub — /investigacoes/ilhas-de-calor/

**Pergunta respondida:** qual é a pergunta científica e como percorrer esta investigação?

Conteúdo:
- pergunta central;
- localização e contexto do exemplo;
- apresentação breve do fenômeno;
- percurso em etapas: compreender o fenômeno → conhecer os dados orbitais → acompanhar o estudo de caso → aprender a investigar;
- mapa ou imagem de abertura, quando houver material validado;
- indicação explícita de que o exemplo se concentra em ilhas de calor superficiais observadas por sensoriamento remoto orbital.

Essa página funciona como um mapa de navegação da investigação, não como uma repetição integral dos capítulos.

### 6.3 O fenômeno — /investigacoes/ilhas-de-calor/fenomeno/

**Pergunta respondida:** o que é uma ilha de calor e quais processos explicam sua ocorrência?

Conteúdo:
1. diferença entre ilha de calor atmosférica e superficial;
2. o que significa temperatura da superfície terrestre (LST);
3. balanço de energia na superfície;
4. papel da vegetação, sombra, evapotranspiração e umidade;
5. propriedades térmicas e armazenamento de energia em superfícies construídas;
6. influência da cobertura da terra, morfologia urbana, relevo e contexto da paisagem;
7. escalas espaciais e temporais do fenômeno;
8. consequências ecológicas e socioambientais, com distinção entre evidência, mecanismo e hipótese.

Elementos didáticos:
- diagramas explicativos;
- comparações visuais entre tipos de superfície;
- perguntas curtas de observação e interpretação;
- glossário de termos essenciais;
- referências científicas e institucionais.

A página deve explicar o que os satélites conseguem observar e o que não conseguem inferir diretamente.

### 6.4 Dados de satélite — /investigacoes/ilhas-de-calor/dados-orbitais/

**Pergunta respondida:** quais dados orbitais ajudam a observar a temperatura e a compreender os fatores associados?

Esta é a página central de descoberta de dados do módulo. Os produtos serão organizados pela função científica que cumprem, e não apenas pelo nome do satélite ou da instituição.

Grupos previstos:

| Grupo | O que representa | Papel na investigação |
|---|---|---|
| Temperatura da superfície | Produtos termais orbitais, como Landsat ST e ECOSTRESS LST | Evidência térmica direta para estudar padrões de temperatura superficial |
| Reflectância e vegetação | Imagens ópticas e índices derivados, como Sentinel-2 SR e NDVI | Caracterizar vegetação, umidade espectral e cobertura da paisagem; não são medições térmicas |
| Cobertura e uso da terra | Produtos temáticos derivados de imagens, como MapBiomas | Descrever classes de cobertura e mudanças territoriais |
| Superfície construída | Produtos derivados de sensoriamento remoto, como GHSL e EMC-BUILT | Contextualizar a estrutura construída e a ocupação urbana |
| Evapotranspiração e contexto biofísico | Produtos orbitais ou modelados associados, quando pertinentes | Investigar mecanismos complementares, sem confundir estimativa modelada com observação direta |
| Qualidade e suporte da observação | Camadas como ST_QA e número de observações válidas | Informar incerteza, qualidade e suficiência da observação; não são mapas de temperatura |

Cada grupo poderá conter várias famílias de dados. Não haverá uma página para cada arquivo, banda ou exportação.

Cada ficha resumida deverá informar:
- o que o produto mede ou representa;
- missão, satélite e sensor, quando identificáveis;
- nome oficial, coleção e nível de processamento;
- variável e unidade;
- cobertura espacial e temporal;
- resolução nominal, suporte espacial efetivo e grade de análise, apresentados separadamente;
- papel do produto na investigação;
- limitações e condições de interpretação;
- provedor original;
- plataforma de descoberta/processamento, se diferente do provedor;
- forma de acesso e necessidade de cadastro, autenticação ou licença;
- link para o registro correspondente na Vitrine, quando existente;
- link para a página oficial do produto e para o mecanismo efetivo de acesso;
- status no estudo de caso: utilizado, disponível mas não utilizado, candidato ou ainda não verificado.

A página deverá distinguir claramente produtos efetivamente utilizados no estudo de Lavras de produtos apenas candidatos ou disponíveis para investigações futuras.

### 6.5 Estudo de caso — /investigacoes/ilhas-de-calor/lavras/

**Pergunta respondida:** como dados orbitais reais podem ser usados para investigar a dinâmica térmica de uma paisagem?

Conteúdo:
1. pergunta e contexto territorial;
2. extensão espacial e período analisado;
3. produtos orbitais efetivamente utilizados;
4. mapas e imagens derivados dos produtos;
5. leitura guiada das evidências;
6. relação entre contexto térmico e características da paisagem;
7. limitações espaciais, temporais e de qualidade;
8. o que os resultados permitem afirmar e o que ainda não permitem;
9. links para cada produto, registro da Vitrine e provedor original.

O estudo de caso deve ser uma demonstração científica transparente, não uma apresentação promocional. Resultados exploratórios ou ainda não validados serão identificados como tais.

### 6.6 Como investigar — etapa futura

A arquitetura reservará uma página para guias que ensinem a:
- localizar e selecionar dados orbitais;
- entender missões, sensores, bandas e produtos;
- avaliar cobertura temporal e espacial;
- interpretar qualidade, nuvens, máscaras e NoData;
- obter e organizar dados;
- preparar mapas e séries;
- realizar análises e interpretar resultados.

Essa página só será publicada quando os procedimentos forem documentados e validados. Não incluirá procedimentos de drones nesta trilha.

---

## 7. Navegação e percurso de aprendizagem

### Navegação global

A navegação principal deverá expor três caminhos diferentes, sem confundi-los:

- **Investigações:** aprender sobre fenômenos e acompanhar exemplos científicos;
- **Explorar dados:** descobrir fontes e recursos do catálogo;
- **Dados detalhados:** comparar produtos e condições de acesso.

A nova seção usará breadcrumb e navegação contextual própria. Dentro da investigação, o percurso será:

**1. Entenda o fenômeno → 2. Conheça os dados de satélite → 3. Veja os dados em uso → 4. Aprenda a investigar.**

A etapa 4 permanecerá identificada como futura, sem simular conteúdo disponível.

### Fluxos de uso prioritários

**Pessoa interessada no fenômeno:** Início → Investigações → Ilhas de calor → O fenômeno → Estudo de caso.

**Pessoa que procura dados:** Início → Investigações → Ilhas de calor → Dados de satélite → ficha do produto → registro da Vitrine → provedor original.

**Pessoa que quer compreender uma evidência:** Estudo de caso → figura/mapa → explicação da variável → produto orbital → fonte e acesso.

**Pessoa que já conhece a fonte:** Explorar dados ou Dados detalhados → registro existente, sem precisar percorrer a trilha educativa.

Nenhum fluxo deverá obrigar o usuário a ler todas as páginas em sequência.

---

## 8. Busca e filtros

A busca será contextual. Não será criada uma segunda busca global concorrente com a busca e os filtros do catálogo atual.

### 8.1 Índice de investigações

Na primeira versão, com uma única investigação, a descoberta será feita por cards e navegação temática. Busca e filtros só serão acrescentados quando houver diversidade suficiente de investigações.

Quando crescer, os filtros poderão incluir:
- fenômeno;
- território;
- componente ambiental;
- tipo de evidência;
- família de dados.

### 8.2 Página de dados orbitais

A busca textual será simples e complementar aos filtros. Ela deverá pesquisar:
- nome do produto;
- satélite, missão e sensor;
- variável;
- coleção e nível de processamento;
- palavras-chave e sinônimos em português e inglês;
- identificadores de registros da Vitrine.

Exemplos de equivalência de busca: “temperatura da superfície”, “LST” e “land surface temperature”; “vegetação”, “NDVI” e “Sentinel-2”.

**Filtros principais visíveis:**
1. função do dado: térmico, óptico/vegetação, cobertura da terra, superfície construída ou qualidade;
2. missão/satélite/sensor;
3. período de observação ou cobertura temporal;
4. resolução ou suporte espacial efetivo.

**Filtros secundários, em seção recolhida:**
- provedor;
- forma de acesso;
- formato;
- necessidade de cadastro/autenticação;
- licença ou condição de uso;
- cobertura territorial.

### 8.3 Comportamento obrigatório

- contagem de resultados atualizada;
- filtros ativos visíveis e removíveis individualmente;
- ação “Limpar filtros”;
- termo de busca preservado após a filtragem;
- estado dos filtros representado na URL, permitindo compartilhar uma busca;
- mensagem clara quando não houver resultados;
- navegação por teclado e rótulos acessíveis;
- resultados sem dependência de chamadas externas em tempo real.

A lista de filtros será proporcional ao número de produtos. Não se deve mostrar um painel avançado extenso quando poucos itens estiverem disponíveis.

---

## 9. Modelo de conteúdo e relações com o catálogo

A nova seção não deve copiar o catálogo nem manter uma segunda versão manual dos metadados das fontes.

### 9.1 Entidades conceituais

- **Investigação:** unidade editorial que organiza uma pergunta e um percurso.
- **Capítulo:** página com função pedagógica definida.
- **Família de dados:** agrupamento de produtos que respondem a uma função científica semelhante.
- **Produto orbital:** conjunto de dados com identidade, missão, sensor, variável, versão e cobertura.
- **Produto derivado do projeto:** mapa, gráfico, raster ou tabela produzidos a partir de um ou mais produtos de origem.
- **Registro da Vitrine:** referência canônica a uma fonte, plataforma, catálogo ou infraestrutura já catalogada.
- **Rota de acesso:** download, API, serviço, visualizador ou página de dados, com seu papel explicitado.

### 9.2 Relação com os identificadores atuais

Quando disponíveis, as páginas usarão os identificadores canônicos:
- DR#### para registros da Vitrine;
- DP###### para produtos detalhados;
- DD###### para distribuições e rotas documentadas.

Os IDs serão referências, não serão recriados nem renomeados pela nova camada.

### 9.3 Registros existentes relevantes

A inspeção de main identifica registros que podem sustentar parte dos encaminhamentos:

| Registro | Papel correto na experiência |
|---|---|
| DR0010 — MapBiomas Brasil | Fonte/produtor de produtos temáticos, incluindo cobertura e uso da terra |
| DR0019 — Google Earth Engine Data Catalog | Catálogo e ambiente de processamento; não é o produtor original da maioria dos datasets |
| DR0020 — AppEEARS | Serviço NASA para extração de subconjuntos; não é o produtor original de todos os produtos extraídos |
| DR0047 — Copernicus Data Space Ecosystem | Descoberta, acesso e processamento de dados Sentinel e outras missões Copernicus |
| DR0050 — ORNL DAAC | Arquivo NASA para datasets de ecologia terrestre e processos ambientais; o provedor e a coleção específicos devem ser identificados em cada produto |

A página de dados deverá identificar separadamente **produtor original**, **catálogo/arquivo**, **plataforma de processamento** e **forma de acesso**.

A inspeção do catálogo atual não encontrou fichas detalhadas específicas para todos os produtos térmicos considerados no notebook, como Landsat Collection 2 Level-2 Surface Temperature e ECOSTRESS L2T LSTE. Portanto:
- não atribuir a esses produtos um DR ou DP inexistente;
- usar o registro de plataforma apenas quando a relação for verdadeira e rotulada corretamente;
- manter o link oficial do produto original;
- registrar como tarefa curatorial avaliar novos registros específicos para USGS/Landsat e NASA/ECOSTRESS, caso sejam necessários à descoberta pública.

### 9.4 Manifesto próprio da investigação

A investigação terá um manifesto estruturado, separado dos metadados canônicos do catálogo. Ele guardará apenas relações e informações específicas do exemplo:
- identificador e slug da investigação;
- páginas/capítulos e seus estados editoriais;
- famílias de dados;
- status de uso no caso;
- DR, DP e DD relacionados;
- produtos derivados do projeto;
- imagens e gráficos associados;
- referências científicas;
- limitações e notas de interpretação.

A estrutura inicial do contrato está em schema/investigation-content-v1.json. O manifesto não será preenchido com produtos ou metadados sem evidência.

---

### 9.5. Inventário inicial conhecido para planejar a página de dados

A inspeção dos materiais orbitais do projeto identificou os seguintes produtos de trabalho. A presença de um arquivo na pasta de processamento significa que existe um produto de trabalho; **não significa, por si só, que ele esteja validado ou pronto para publicação**.

| Produto/arquivo identificado | Papel científico | Situação para a arquitetura |
|---|---|---|
| landsat89_lst_median_2026_apr_jul_lavras_100m.tif | Mediana sazonal de temperatura da superfície Landsat 8/9, abril–julho de 2026 | Raster de trabalho existente; elegível para o caso após revisão de QA, legenda, interpretação e proveniência |
| landsat89_stqa_median_2026_apr_jul_lavras_100m.tif | Camada auxiliar de qualidade/incerteza da temperatura de superfície | Raster de trabalho existente; deve acompanhar a interpretação do LST, não ser apresentado como temperatura |
| landsat89_nobs_mean_2026_apr_jul_lavras_100m.tif | Número médio de observações Landsat válidas | Raster de trabalho existente; camada de suporte para avaliar suficiência de observação |
| mapbiomas_c11_2025_lavras_30m.tif | Classificação temática de cobertura e uso da terra, Coleção 11, 2025 | Raster de trabalho existente; produto derivado de imagens, não medição térmica; DR0010 e DP000862 são referências internas disponíveis |
| emc_built_2022_10m_landscape_54009.tif | Fração/superfície construída, referência temporal 2022 | Produto contextual identificado; confirmar proveniência, licença, cobertura e uso no caso antes de promovê-lo |
| Sentinel-2 SR Harmonized e índices derivados | Reflectância óptica e variáveis espectrais de vegetação/umidade | Família prevista no notebook; tratar como contexto espectral, não como temperatura; confirmar quais saídas foram efetivamente exportadas |
| ECOSTRESS L2T LSTE V003 | Temperatura da superfície e camadas auxiliares de qualidade | Candidato no pipeline; exige confirmação de aquisição, autenticação, cobertura e QA antes de aparecer como utilizado |
| ECOSTRESS L3T JET V003 | Estimativa de evapotranspiração diária | Candidato modelado/derivado; não equivale a uma medição instantânea de temperatura e não deve ser apresentado como LST |
| Dynamic World V1 e GHSL | Contexto de cobertura e estrutura construída | Produtos contextuais candidatos; registrar ano, resolução, dependência de Sentinel-2 e limitações |

O primeiro recorte público do caso deverá priorizar apenas os produtos com saída existente e revisão concluída. Produtos candidatos poderão aparecer em uma seção separada de “outras fontes que podem ampliar a investigação”, desde que sua situação seja inequívoca.

## 10. Regras científicas para dados e imagens orbitais

As regras abaixo são invariantes editoriais do módulo:

1. Temperatura da superfície terrestre não é temperatura do ar.
2. Ilha de calor superficial e ilha de calor atmosférica não são termos intercambiáveis.
3. Produto térmico, índice óptico, classe de cobertura e estimativa modelada não são a mesma classe de evidência.
4. NDVI e outros índices ópticos não são medidas de temperatura.
5. MapBiomas e Dynamic World são produtos temáticos derivados de imagens; não são imagens térmicas.
6. Dynamic World deriva de Sentinel-2 e não deve ser apresentado como evidência independente de Sentinel-2.
7. Resolução da grade de distribuição/exportação não equivale automaticamente ao suporte espacial efetivo do sensor.
8. Para Landsat Surface Temperature, a resolução térmica efetiva deve ser informada corretamente; a grade de 30 m do produto não deve ser apresentada como resolução térmica nativa. No exemplo atual, o raster exportado está em grade de análise de 100 m.
9. ST_QA e número de observações (NOBS) são camadas auxiliares de qualidade/suporte, não mapas alternativos de temperatura.
10. Datas de aquisição, período composto, número de observações válidas e critérios de QA devem acompanhar as figuras.
11. Correlação espacial ou associação exploratória não será apresentada como causalidade.
12. Produtos candidatos, ainda não processados ou não verificados não serão apresentados como se tivessem sido utilizados no estudo.

### Requisitos para cada figura, mapa ou imagem

Cada recurso visual deverá ter:
- título interpretativo;
- legenda e unidades;
- descrição textual e texto alternativo;
- fonte e produto de origem;
- missão/sensor, quando aplicável;
- data ou janela temporal;
- resolução nominal e suporte espacial efetivo;
- processamento ou transformação relevante;
- qualidade/limitações;
- referência para os dados originais.

Mapas e gráficos deverão ter explicação em texto e, quando viável, tabela equivalente. A interação poderá ampliar a exploração, mas não será necessária para compreender a mensagem científica principal.

---

## 11. Arquitetura técnica

### 11.1 Implementação inicial

A seção será construída sobre a infraestrutura já existente:
- GitHub Pages;
- HTML, CSS e JavaScript locais;
- scripts Python de build e validação;
- GitHub Actions;
- read models JSON do catálogo;
- páginas individuais dos registros DR####.

Não será introduzido framework de frontend, banco de dados ou backend apenas para criar a seção educativa.

As páginas de investigação serão arquivos estáticos integrados ao build existente. Os dados do catálogo serão referenciados por IDs e lidos dos artefatos públicos já gerados. O conteúdo narrativo e os metadados específicos da investigação ficarão em arquivos próprios, validados por schema.

### 11.2 API e federação — etapa posterior

A nova seção não fará consultas síncronas a APIs externas no navegador.

A arquitetura futura permanece:
**provedores/API/STAC/OGC/CKAN → conectores e harvesting → normalização e curadoria → índice/read model local → interface pública → acesso no provedor original.**

O padrão continua sendo static-first, com snapshot público resiliente, revalidação assíncrona, staging/diff e promoção curatorial. A futura API de leitura poderá servir os mesmos contratos públicos; não é pré-requisito para a primeira publicação das investigações.

---

## 12. Diretrizes visuais e de experiência

- Manter identidade institucional e tokens visuais da Vitrine; não criar uma marca paralela.
- Usar hierarquia editorial clara: título, pergunta científica, explicação, figura, interpretação e fonte.
- Dar prioridade a mapas, imagens orbitais e gráficos reais do projeto, não a imagens decorativas genéricas.
- Uma visualização deve comunicar uma ideia central; evitar painéis que misturem muitas variáveis sem explicação.
- Cards serão usados para entradas independentes, não para transformar toda a narrativa em blocos.
- A sequência de leitura deverá ser clara em desktop e celular.
- Breadcrumbs e navegação contextual deverão manter orientação do usuário.
- Informações técnicas extensas ficarão em detalhes progressivos, sem ocultar limitações críticas.
- Não depender de hover, animações, cores isoladas ou mapas interativos para transmitir informação essencial.
- Garantir contraste, foco visível, teclado, reflow, rótulos de formulário, alt text e alternativas tabulares.

---

## 13. Fases de implementação e dependências

| Fase | Entrega | Dependência / critério de saída |
|---|---|---|
| 0. Arquitetura | Plano, mapa de páginas, modelo de conteúdo, rotas e critérios de qualidade | Revisão e aprovação da arquitetura |
| 1. Auditoria de conteúdo e dados | Inventário orbital; distinção entre utilizado, candidato e não verificado; mapeamento de DR/DP/DD e lacunas do catálogo | Proveniência, acesso e limitações confirmados |
| 2. Fundação de interface | Navegação, templates, breadcrumb, estrutura responsiva e componentes comuns | Build e QA visual sem regressões no catálogo atual |
| 3. Conteúdo científico | Hub, página do fenômeno, página de dados e estudo de caso | Conteúdo revisado, figuras rastreáveis e afirmações sustentadas |
| 4. Descoberta interativa | Busca local, filtros, chips, contagem, URLs compartilháveis e visualizações | Testes funcionais e de acessibilidade |
| 5. Publicação | Build, validação de links, QA visual desktop/mobile e smoke pós-deploy | Todas as rotas e dependências públicas verificadas |
| 6. Guias técnicos | Tutoriais de acesso, processamento e análise de dados orbitais | Procedimentos testados e documentados |

A fase 0 não autoriza pular diretamente para a fase 3. A auditoria de produtos e de relações com o catálogo é uma dependência da escrita do conteúdo.

## 14. Critérios de aceite da primeira versão pública

A primeira versão estará pronta quando:

1. a seção estiver integrada à navegação principal sem prejudicar as páginas atuais;
2. as páginas tiverem funções distintas e não repetirem o mesmo texto;
3. a pessoa conseguir seguir fenômeno → dados orbitais → estudo de caso;
4. cada produto exibido tiver identidade, variável, período, suporte espacial, limitações e status de uso;
5. cada produto tiver uma rota de acesso real e rotulada corretamente;
6. links internos levarem a registros existentes da Vitrine quando a relação estiver confirmada;
7. lacunas de catalogação estiverem identificadas, sem IDs inventados;
8. figuras tiverem legenda, unidade, fonte, período, escala e limitações;
9. nenhuma página confundir LST com temperatura do ar ou produto óptico com dado térmico;
10. nenhum arquivo interno de trabalho ou link privado do Drive for exposto;
11. busca e filtros funcionarem sem API externa síncrona;
12. a seção funcionar em celular, teclado e leitores de tela;
13. build, validadores, QA visual e smoke pós-deploy passarem;
14. as páginas atuais de catálogo, fichas de registros e demais funcionalidades permanecerem sem regressão.

## 15. Riscos e decisões que exigem evidência

- **Catálogo incompleto em nível de produto:** algumas plataformas estão registradas, mas nem todos os produtos orbitais usados ou considerados possuem ficha específica na Vitrine.
- **Status de processamento:** um produto mencionado no notebook não deve ser marcado como utilizado sem saída processada e evidência correspondente.
- **Resolução espacial:** resolução de grade e suporte efetivo do sensor podem divergir.
- **Comparabilidade temporal:** produtos de missões, horários, estações e janelas diferentes não devem ser apresentados como se fossem simultâneos ou diretamente comparáveis.
- **Licença e redistribuição:** visualização pública de um mapa não autoriza automaticamente redistribuir o raster original.
- **Dependência de provedor:** falha de um portal externo não deve derrubar as páginas educativas; o snapshot e a explicação permanecem disponíveis.
- **Escopo editorial:** materiais de drones e de campo pertencem a outra trilha, não a este módulo orbital.

## 16. Estado do trabalho após este plano

Esta entrega estabelece a arquitetura e o contrato inicial de conteúdo. Não cria ainda as páginas públicas, não publica mapas e não altera os registros do catálogo.

O PR #289 permanece uma implementação anterior em revisão e não é tratado como arquitetura aprovada. A nova implementação deverá seguir este plano após sua revisão, reaproveitando apenas os componentes e materiais que forem compatíveis com o escopo orbital e com os contratos aqui definidos.

