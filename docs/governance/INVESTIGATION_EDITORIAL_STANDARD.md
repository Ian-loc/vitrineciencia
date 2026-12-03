# Padrão editorial das investigações científicas

**Versão:** 1.1  
**Data:** 3 de dezembro de 2026  
**Escopo:** páginas públicas em `/investigacoes/` e materiais editoriais associados.  
**Alteração principal:** a relação entre fenômeno e pessoas passa a integrar obrigatoriamente a abertura da experiência.

## 1. Finalidade

As investigações da Vitrine Ciência devem ajudar o público a compreender fenômenos ambientais e ecológicos por meio de evidências científicas, relacionando processos naturais, estrutura da paisagem e vida das pessoas.

A página não deve funcionar como diário de processamento, inventário de arquivos ou documentação de desenvolvimento.

A pergunta editorial é: **o que está acontecendo, por que isso importa para os lugares e para as pessoas, e o que as evidências permitem afirmar?**

## 2. Sequência narrativa

1. **Fenômeno e relevância para as pessoas:** o que está acontecendo, onde ocorre, com quais atividades, grupos, serviços ou decisões humanas se relaciona e por que merece investigação. Formular a pergunta científica.
2. **Como funciona:** quais processos físicos, ecológicos ou socioambientais produzem ou modificam o fenômeno; quais escalas e fatores importam.
3. **O que as evidências mostram:** quais variáveis são observadas, o que cada fonte mede, quais mapas, gráficos e resultados existem, o que pode ser interpretado e quais são as incertezas e limitações.
4. **De onde vêm os dados:** quais fontes, produtos, versões, métodos, suportes, períodos, referências e formas de acesso sustentam a demonstração.

As quatro etapas são uma estrutura de compreensão, não uma obrigação de criar quatro páginas. A relevância humana deve aparecer no primeiro bloco da experiência, e não ser adiada para uma seção final.

## 3. Regra de evidência para a dimensão humana

A conexão com pessoas pode envolver impactos observados, exposição potencial, risco, benefício, dependência de serviços ecossistêmicos, uso do território, saúde, trabalho, mobilidade ou planejamento.

- Distinguir impacto demonstrado, associação, hipótese, relevância potencial e pergunta em aberto.
- Não inferir exposição individual, risco à saúde, conforto térmico ou causalidade a partir de variável que não os mede.
- Quando os dados não medirem diretamente a dimensão humana, apresentar essa relação como motivação, contexto ou pergunta, declarando o limite.
- Não usar “relevância social” como justificativa genérica; indicar qual relação concreta está sendo considerada.
- Não retirar a dimensão humana quando a evidência for limitada; ajustar a força da afirmação ao que foi medido.

## 4. Conteúdo apropriado à interface pública

Priorizar perguntas científicas compreensíveis, relevância territorial e humana, mecanismos físicos/ecológicos, variáveis observadas e seu significado, fontes e papéis, períodos e suportes espaciais relevantes, resultados efetivamente calculados, incertezas, lacunas, limitações, referências e acesso às fichas das fontes.

Detalhes técnicos devem ser explicados em linguagem orientada ao significado, não como uma lista de operações.

## 5. Conteúdo que não deve ocupar a narrativa pública

Não apresentar como conteúdo editorial:
- nomes de scripts, notebooks, pastas de execução ou arquivos intermediários;
- identificadores de versões internas de processamento (por exemplo, V2/V3);
- estados de execução, logs, checklists ou manifestos de pipeline;
- contagem de rasters processados ou tarefas executadas;
- nomes de variáveis internas e artefatos de controle sem significado para o fenômeno;
- detalhes de implementação que não alterem a interpretação científica.

Esses elementos pertencem a documentação de desenvolvimento, auditorias, registros de proveniência ou fichas técnicas.

## 6. Regras para evidências e afirmações

- Distinguir observação, variável derivada, indicador, associação e inferência causal.
- Distinguir temperatura da superfície de temperatura do ar.
- Não apresentar mapas de distribuição como estimativas de intensidade de ilha de calor sem contraste e referência definidos.
- Não inferir causalidade a partir de coincidência espacial.
- Não transformar ausência de observação em zero ou dado interpolado sem método explícito.
- Não apresentar comparações como resultados quando ainda não foram calculadas e avaliadas.
- Informar períodos, unidades e suportes espaciais quando diferenças entre fontes alterarem a comparação.
- Preservar incertezas e limitações junto ao resultado.
- Não afirmar impactos humanos que não foram medidos.

## 7. Arquitetura de página recomendada

**Abertura/visão geral:** situação real, pergunta científica, relação com pessoas e território, relevância, síntese do que será investigado e limites iniciais.

**Mecanismos:** conceitos essenciais, mecanismos físicos/ecológicos, escalas, fatores de controle e referências.

**Evidências e demonstração:** o que cada fonte observa, papel de cada variável, período, unidade e suporte, mapas, gráficos, resultados calculados e complementaridade.

**Interpretação e rastreabilidade:** conclusões sustentadas, incertezas, limites, dados adicionais necessários e links para fichas de fontes/produtos.

## 8. Princípios visuais e de interação

- Usar diagramas para explicar relações e mecanismos, não para decorar páginas.
- Priorizar mapas e gráficos que respondam à pergunta científica.
- Não usar cartões de inventário como substitutos de resultados.
- Evitar repetir a mesma informação em hero, cartões, tabelas e legendas.
- Manter legendas, unidades, períodos, fontes e ausência de dados visíveis.
- Usar títulos que descrevam o fenômeno ou a pergunta, não o nome de um script.
- Preservar navegação previsível, hierarquia tipográfica, responsividade, contraste e acesso por teclado.
- Usar interações apenas quando acrescentarem comparação, exploração ou compreensão.

## 9. Critérios de aceite editorial

Uma página só está pronta quando:
1. a primeira seção conecta fenômeno, território e pessoas e apresenta a pergunta;
2. a força da afirmação humana corresponde ao que os dados sustentam;
3. cada seção contribui para explicar o fenômeno ou interpretar evidências;
4. cada fonte tem papel explícito;
5. resultados não realizados não são apresentados como achados;
6. limitações relevantes aparecem junto à interpretação;
7. não há metadados internos de execução na interface;
8. links, âncoras, imagens, legendas e navegação funcionam em desktop e mobile;
9. testes automatizados protegem narrativa e limites científicos.

## 10. Aplicação inicial: temperatura da superfície em Lavras

A abertura deve explicar por que padrões térmicos das superfícies importam para os ambientes cotidianos e para perguntas de planejamento territorial, sem sugerir que o mapa Landsat mede diretamente temperatura do ar, exposição humana ou conforto térmico.

A investigação descreve padrões de temperatura da superfície e os contextualiza com cobertura e uso da terra. A interpretação permanece condicionada por 74,23% de cobertura térmica válida, suporte térmico efetivo de 100 m e limites para estimar SUHII, comparar classes e inferir causalidade. A relação com as pessoas é contexto inicial e motivação científica, não impacto já demonstrado.

A comparação estatística da temperatura entre classes de cobertura permanece uma pergunta a investigar, não um resultado já demonstrado.
