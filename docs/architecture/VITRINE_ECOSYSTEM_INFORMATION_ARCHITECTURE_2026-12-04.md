# Vitrine Ciência — arquitetura de informação e experiência de aprendizagem
Versão 1.0 · 04/12/2026

## Propósito
A Vitrine Ciência aproxima conhecimento científico e decisões diante da policrise planetária: mudanças climáticas, transformações ambientais, perda de biodiversidade, degradação dos ecossistemas e desigualdades socioambientais.

A plataforma não é apenas um catálogo de arquivos nem um curso de processamento de dados. Seu propósito é demonstrar como fenômenos naturais podem ser compreendidos pela ecologia, como afetam pessoas, outros animais e ecossistemas e como evidências científicas disponíveis podem apoiar decisões de adaptação, mitigação, conservação e restauração.

## Modelo do ecossistema: três habitats
### 1. Investigações científicas
Conduzir uma trajetória de aprendizagem centrada em um fenômeno natural. Cada investigação começa por uma pergunta relevante; explica os processos ecológicos; apresenta consequências para ecossistemas, pessoas e outros animais; mostra evidências científicas; explicita o que elas permitem afirmar e seus limites; e conecta o conhecimento a decisões e soluções possíveis.

A investigação não deve se transformar em tutorial de software, sensoriamento remoto ou processamento. Métodos e sensores entram apenas quando necessários para interpretar a evidência, em linguagem proporcional ao público.

### 2. Catálogo científico
Localizar, compreender e acessar fontes, conjuntos de dados e produtos científicos. O catálogo mantém fichas, proveniência, cobertura, versões, limitações e rotas de acesso. Comparação, dados detalhados e análises do acervo são rotas subordinadas a este habitat, não destinos principais equivalentes às três áreas.

### 3. Soluções e adaptação
Conectar fenômenos e evidências a respostas reais, especialmente soluções baseadas na natureza e experiências brasileiras. Cada caso deve distinguir desafio e território, intervenção documentada, estágio de implementação e data da fonte, benefícios esperados versus medidos, comunidades e biodiversidade envolvidas, evidências de acompanhamento, limitações, manutenção, governança e justiça socioambiental.

Não classificar uma iniciativa como bem-sucedida sem evidência de resultado. Não confundir área planejada com área implantada, nem benefícios esperados com impactos medidos.

## Landing page
A página inicial deve explicar: (1) por que a Vitrine existe; (2) o que ela é; (3) como os três habitats se conectam; (4) como percorrer o ecossistema; (5) como acessar o catálogo quando a pessoa já souber o que procura.

A busca do catálogo é um acesso secundário útil, não a identidade da plataforma. A landing page não deve ser uma lista de produtos, um painel de downloads ou uma apresentação de ferramentas técnicas.

## Rotas principais
- /investigacoes/ — investigações;
- /sources.html — catálogo científico;
- /solucoes/ — soluções e adaptação;
- /about.html — identidade, autoria e informações institucionais.

Rotas secundárias do catálogo: /products.html (dados detalhados e comparação), /products-list.html (lista complementar), /analytics.html (visão geral do acervo) e /analytics-products.html (análise dos produtos).

## Sistema visual
A referência editorial é o material Dinâmica Térmica Multiescala (3), previamente fornecido: fundo claro, tipografia sem serifa, diagramas com geometria simples, círculos e conexões, traços finos e paleta contida de verdes, azuis, ferrugem e tons neutros.

Tokens centrais: tinta #1c2d31; texto secundário #596b6c; fundo #f7f8f5; superfície #ffffff; verde #356f59 / #214d3d; azul #356d86; ferrugem #a65d3d; linha #dce4df.

Princípios: uma única navegação global; menu acessível em telas menores; título editorial sem segunda faixa de navegação; hierarquia tipográfica consistente; cartões discretos; mapas e gráficos legíveis; diagramas com função explicativa; interações acessíveis por teclado e toque; respeito a prefers-reduced-motion e contraste WCAG.

## Regras editoriais e de experiência
- Priorizar o fenômeno, seus mecanismos ecológicos, consequências e significado social.
- Apresentar primeiro a interpretação; detalhes técnicos ficam em notas recolhíveis quando necessários.
- Diferenciar temperatura da superfície de temperatura do ar, indicador relativo de temperatura absoluta e evidência local de inferência geral.
- Não apresentar interpolação ou ampliação visual como aumento de resolução espacial.
- Não apresentar um produto como completo se houver cobertura NoData ou lacunas documentadas.
- Não afirmar que um conjunto de dados é gratuito para download com base em um único campo ou em um subconjunto de rotas; descrever separadamente consulta, página de acesso, serviço/API e download direto.
- Reduzir duplicação entre páginas. Cada página deve ter função editorial e próximo passo claros.
- Cada investigação deve apontar para fontes no catálogo e soluções pertinentes; cada solução deve apontar para fenômenos e evidências que permitam avaliá-la.

## Referências de projeto e boas práticas
GOV.UK Design System: navegação previsível, conteúdo escaneável e componentes consistentes. W3C WCAG 2.2: contraste, foco visível, alvos de interação e reflow responsivo. NASA Earth Observatory: narrativa visual centrada no fenômeno e nas evidências. Our World in Data: integração entre explicação editorial, gráficos, fontes e limites dos dados. UrbVerde/IAU-USP: exemplo brasileiro de plataforma que aproxima mapas ambientais e questões de planejamento urbano.

Este documento orienta a evolução do site. A implementação deve ser validada com páginas reais, rotas funcionais, acessibilidade, consistência visual e evidências de publicação.
