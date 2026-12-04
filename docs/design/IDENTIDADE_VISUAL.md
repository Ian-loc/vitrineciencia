# Identidade visual da Vitrine Ciência

**Mosaico Vivo** é o símbolo aplicado à Vitrine. Seus módulos representam elementos da paisagem, como vegetação, relevo, água e áreas construídas. A assinatura é **Compreender. Investigar. Agir.** A forma compacta conserva a abertura entre os módulos mesmo em tamanhos pequenos.

![Comparação dos cinco conceitos, com cor, monocromia, 24 px, 16 px e aplicação ao cabeçalho](estudos-de-marca.svg)

| Conceito | O que comunica | Aplicação reduzida |
| --- | --- | --- |
| Mosaico Vivo | Diversidade e relações da paisagem | Silhueta compacta e separações visíveis |
| Janela da Paisagem | Observação do território pela Vitrine | Moldura aberta legível e horizonte simplificado |
| Atlas em Camadas | Escalas e evidências espaciais | As linhas internas ficam menos distintas a 16 px |
| Três Percursos | Investigações, evidências e soluções | Silhueta leve, com os três percursos visíveis |
| Livro-Território | Leitura científica da paisagem | Silhueta legível, com menos definição do horizonte |

O Mosaico Vivo foi escolhido pela aplicação a diferentes fenômenos e territórios e pela leitura em tamanho de favicon. A Janela da Paisagem é a alternativa mais diretamente ligada ao nome.

## Marca em uso

- [Símbolo](../../assets/marca/mosaico-vivo.svg) e [favicon](../../assets/marca/mosaico-vivo.svg), a partir de 16 px. No cabeçalho, use 44 px em telas largas e 36 px em telas compactas.
- [Assinatura horizontal](../../assets/marca/vitrine-ciencia-horizontal.svg), [vertical](../../assets/marca/vitrine-ciencia-vertical.svg), [monocromática](../../assets/marca/vitrine-ciencia-horizontal-mono.svg) e [negativa](../../assets/marca/vitrine-ciencia-horizontal-negativo.svg). A versão negativa foi desenhada para fundo escuro.
- [Símbolo monocromático](../../assets/marca/mosaico-vivo-mono.svg) e [símbolo negativo](../../assets/marca/mosaico-vivo-negativo.svg). Preserve o desenho, as cores e uma margem livre equivalente a pelo menos um oitavo da largura do símbolo.
- O cabeçalho usa o símbolo com o nome e a assinatura em HTML. As assinaturas para uso externo têm as letras convertidas em curvas. No celular, o menu abre em uma coluna com os mesmos quatro destinos.

## Componentes e cores

Os tokens em [assets/style.css](../../assets/style.css) são a referência para cores, tipografia, espaçamento, contêiner e cabeçalho. [assets/ecosystem.css](../../assets/ecosystem.css) reúne os layouts editoriais. As camadas especializadas mantêm as regras dos filtros, mapas, acessibilidade, impressão e apoio institucional. Reutilize os componentes de botão, cartão e navegação antes de criar variações.

| Token visual | Valor | Uso |
| --- | --- | --- |
| Azul profundo | `#17324a` | Marca, títulos e navegação |
| Verde floresta | `#214d3d` | Investigações e ações primárias |
| Verde vegetação | `#56866a` | Acentos e ilustrações |
| Azul mineral | `#477e96` | Acentos de dados e água |
| Terracota | `#a65d3d` | Acentos de soluções e solo |
| Ocre | `#d3a451` | Elementos naturais |
| Papel e superfícies | `#f7f8f5` e `#ffffff` | Fundo e cartões |
| Cinza mineral e bordas | `#596b6c` e `#dce4df` | Texto secundário e divisórias |

- **Títulos** em Barlow Condensed, com tamanho responsivo. **Interface e corpo** em Inter. **Coordenadas, identificadores e código** em IBM Plex Mono quando a leitura monoespaçada ajuda. As fontes são locais e as licenças estão em [assets/fonts](../../assets/fonts).
- **Espaçamento** de 4, 8, 12, 16, 24, 32, 48 e 64 px. O contêiner principal tem até 1.180 px. Controles interativos centrais têm pelo menos 44 px de altura e foco visível.

## Nomes públicos

| Nome | Onde aparece | Sentido |
| --- | --- | --- |
| Investigações | Menu, início e índice | Perguntas, fenômenos, impactos e evidências |
| Dados científicos | Menu, cartões de entrada e breadcrumbs | Entrada para buscar fontes e produtos científicos |
| Catálogo de dados científicos | Título da página de fontes | Fontes, conjuntos, produtos, proveniência e rotas de acesso |
| Dados detalhados | Título e acesso à comparação de produtos | Visão especializada dentro do catálogo |
| Soluções e adaptação | Menu e página correspondente | Experiências documentadas e desafios que as motivaram |
| Sobre a Vitrine | Menu e acesso secundário | Propósito, equipe e instituições |

## Ilustrações e evidências

A biblioteca [Atlas Vivo Editorial](../../assets/atlas) usa contornos cartográficos suaves, cores botânicas e minerais e cortes esquemáticos de paisagem. A família inclui uma paisagem geral, um corte térmico, camadas de evidências espaciais e três tipos de intervenção. As peças são originais. O material *Dinâmica Térmica Multiescala* orientou a representação espacial e o guia *Cultura e Clima* serviu de referência para o contraste editorial. O *Guia científico da dinâmica térmica da paisagem de Lavras* orientou a explicação dos mecanismos. A legenda e o texto da página explicam o que a imagem representa.

Nos SVGs explicativos, mantenha os textos na interface e descreva no atributo `alt` a informação indispensável à leitura. Os mapas observacionais de Lavras conservam suas escalas, legendas, proveniência, datas e indicação da cobertura válida. As ilustrações de soluções representam os tipos de intervenção. As fichas de cada experiência contêm a documentação dos projetos.

A paisagem interativa usa os mesmos textos dos controles de teclado. O comparador permite ler separadamente as duas camadas observacionais ou consultar ambas com as legendas originais. A investigação liga os mecanismos aos dados pertinentes e às experiências relacionadas ao calor. Com JavaScript indisponível, os links, os detalhes da página inicial, as explicações da paisagem e os dois mapas permanecem acessíveis.
