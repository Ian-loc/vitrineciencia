# Padrão visual das investigações da Vitrine Ciência

## Da pergunta à evidência

Antes de desenhar, escreva a pergunta que a peça ajuda a responder, a afirmação que o leitor poderá sustentar e o que ele deverá observar para sustentá-la. Organize a sequência conforme o fenômeno: reconhecer um contraste, explicar os mecanismos, identificar como seria medido e examinar uma evidência. Em cada transição, preserve o lugar, a variável ou o elemento visual que conecta as duas peças.

O infográfico deve funcionar em três níveis de leitura: a pergunta e a comparação principal; as chamadas ligadas aos elementos do desenho; e a explicação que dá significado aos mecanismos, condições e escalas. Nas figuras com várias cenas, mantenha o sentido da leitura e alinhe as grandezas comparáveis. Use um panorama para localizar, um corte para revelar processos e um mapa ou gráfico para examinar dados.

## Direção visual adotada

Em 7 de dezembro de 2026, a Vitrine adotou a **prancha de anatomia térmica (opção 1)** como referência para seus infográficos científicos e esquemas de processo. A primeira aplicação é a figura de abertura da investigação de Lavras. A decisão consolida a composição inspirada nos exemplos de anatomia da ilha de calor e regulação térmica da apresentação *Termorregulação Urbana*.

- **Estrutura:** título curto e subtítulo explicativo no topo, uma cena central integrada, chamadas técnicas que apontam para os mecanismos e uma faixa final de síntese ou de observação. Use um corte axonométrico quando ele permitir ver relações entre o que ocorre acima e abaixo da superfície.
- **Tratamento:** fundo claro, tipografia azul-petróleo, linhas-guia finas e cor com função semântica. Uma textura discreta pode ocupar as margens quando preservar a leitura. Em Lavras, o dourado acompanha a radiação, o terracota o calor armazenado e liberado, o verde o sombreamento e o azul os fluxos de água.
- **Conteúdo e aplicação:** cada chamada nomeia um mecanismo e explica seu efeito ou condição. A figura deve ter sentido quando ampliada e consultada isoladamente. A legenda em HTML mantém a leitura acessível e a página liga a explicação a evidências verificáveis.
- **Evolução:** gráficos e mapas adotam a hierarquia, o vocabulário e o cuidado com a cor da prancha, com eixos, escalas, unidades e legendas próprios. Ao evoluir a direção visual, atualize esta seção e indique uma peça publicada que demonstre a mudança.

[Referência aplicada: termorregulação da paisagem em Lavras](https://ian-loc.github.io/vitrineciencia/investigacoes/ilhas-de-calor/)

## Gramática visual

- **Composição.** Uma cena principal, com detalhes e chamadas organizados em torno dela. Linhas-guia terminam no elemento explicado. Setas indicam um fluxo ou uma direção; linhas-guia sem ponta localizam um objeto. Use vistas equivalentes para comparar e recortes adicionais para mudar de escala.
- **Tipografia.** A família tipográfica da interface sustenta os títulos, chamadas e legendas da página. Use caixa de frase, unidades SI e vírgula decimal no português. Defina o termo científico no primeiro contato: “evapotranspiração: evaporação do solo e transpiração pelas plantas”. Evite texto miúdo, siglas soltas e títulos duplicados.
- **Cor.** A base da figura é marfim e o texto é azul-petróleo. No piloto térmico, ocre indica radiação solar, terracota indica aquecimento ou armazenamento de energia, azul indica água e verde indica vegetação. Repita significado, rótulo e direção entre figuras. Para dados quantitativos use uma escala perceptualmente ordenada; para classes nominais use cores distintas e preserve a legenda oficial quando ela fizer parte do produto. O sentido da informação precisa sobreviver à leitura sem cor.
- **Estilo.** Cortes, vistas axonométricas, ícones geométricos e diagramas planos pertencem à mesma família quando compartilham hierarquia, traço, paleta e rótulos. O grau de realismo depende do que precisa ser reconhecido. A perspectiva organiza a cena; os dados mantêm geometria e escala próprias.
- **Continuidade.** Introduza a paisagem no panorama, retome a mesma lógica cromática no detalhe e use palavras consistentes na passagem para os dados. Preserve o vocabulário entre imagem, legenda, página e catálogo.

## Ilustrações conceituais e distinção de evidências

Ilustrações vetoriais ajudam a reconhecer elementos de uma paisagem ou a acompanhar relações possíveis, mas não constituem observações de campo nem resultados medidos.

- Identifique a peça na legenda HTML como **ilustração conceitual** ou **esquema ilustrativo** sempre que a cena não representar um local documentado.
- Não use ilustrações para substituir mapas, fotografias de campo, gráficos ou produtos científicos. Mapas e dados preservam geometria, escala, legenda, valores, NoData e proveniência originais.
- Mantenha texto essencial fora da imagem quando a redução para telas estreitas comprometer a leitura. Diagramas com ícones podem usar uma legenda HTML responsiva.
- Cada SVG público deve conter título e descrição; cada elemento `img` deve ter texto alternativo que descreva a informação visual relevante.
- Use a mesma espessura de traço, paleta semântica e tratamento de fundo entre peças relacionadas. Não atribua às cores valores quantitativos quando a figura não representa uma escala de dados.

## Formatos e requisitos

| Formato | Trabalho que o leitor consegue realizar | Inspeção antes da publicação |
| --- | --- | --- |
| Ilustração de contexto | Reconhecer as partes da paisagem | Motivo visual reconhecível e ligação com a pergunta |
| Esquema de processo | Seguir fluxos, mecanismos ou relações | Direção das setas, condições, sequência e significado das cores |
| Infográfico científico | Comparar situações e interpretar por que diferem | Comparações equivalentes, chamadas ancoradas e explicações complementares |
| Mapa | Localizar e comparar padrões espaciais | Lugar, período, unidade, legenda, escala quando aplicável, fonte e áreas sem observação |
| Gráfico | Comparar magnitudes, distribuições ou tendências | Eixos, unidade, período, variável, referência, incerteza quando estimada e fonte |
| Fotografia | Identificar um fenômeno ou observar um lugar real | Local, autoria, crédito e contexto da observação conforme disponíveis |

Em figuras de evidência, vincule a fonte a um registro do catálogo quando houver. Números, escalas, contornos e curvas provêm dos dados e são verificados separadamente da ilustração. Em esquemas, apresente condições e tendências com linguagem proporcional à evidência. Informe em texto os contrastes relevantes, as unidades e as lacunas da observação.

## Implementação e aceite

1. Definir a pergunta, o tipo de figura e a próxima ação do leitor.
2. Rascunhar três níveis de leitura e verificar mecanismo, texto, procedência e permissão de uso.
3. Integrar com texto alternativo e legenda em HTML. Oferecer ampliação para figuras com rótulos internos. Reorganizar os blocos explicativos para telas estreitas e preservar a leitura na impressão.
4. Conferir visualmente a peça integrada e a versão ampliada. Revisar contraste, consistência das palavras, legibilidade e relação entre cada seta e o processo. Conferir no site publicado o carregamento e o destino das ligações.
5. Em Lavras, verificar que é possível seguir da radiação ao aquecimento, armazenamento e evapotranspiração, distinguir temperatura da superfície de temperatura do ar e localizar a comparação proposta nos mapas reais.

## Referências estudadas

- **NOAA Data in the Classroom.** Progressão entre níveis e combinação de mapas, gráficos e atividades orientadas por perguntas. [Módulo de acidificação oceânica](https://www.noaa.gov/office-education/data-in-the-classroom/ocean-acidification-for-teachers)
- **My NASA Data.** Sequência que começa pela comparação de superfícies e desenvolve a investigação da ilha de calor em etapas. [Urban Heat Islands Implementation Sequence](https://mynasadata.larc.nasa.gov/print/pdf/node/889)
- **NASA Science e EPA.** Distinção entre a explicação dos mecanismos, os contrastes observados e as condições em que aparecem. [NASA Science](https://science.nasa.gov/kids/earth/what-is-an-urban-heat-island/) · [EPA](https://www.epa.gov/heatislands/what-are-heat-islands)
- **Referências fornecidas para a Vitrine.** Nos slides de ecologia subterrânea, a passagem floresta → corte → comparação e o uso de pares visuais dão continuidade à investigação. Nos materiais térmicos, o panorama reúne o gradiente e as chamadas localizam processos. Os painéis modulares ajudam a repartir conteúdo em partes escaneáveis. A Vitrine adota esses recursos de composição e mantém a própria paleta, linguagem, recorte e evidência.


Para diagramas vetoriais responsivos, declare dimensões intrínsecas coerentes com o viewBox e com o HTML. Quando houver legenda externa, use identificadores textuais ou numéricos compartilhados com os elementos da figura; cor e ícones complementam, mas não substituem a identificação. Verifique a leitura em tela estreita sem exigir distinção cromática.
