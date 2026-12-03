# Padrão editorial das investigações científicas

**Versão:** 1.0  
**Data:** 3 de dezembro de 2026  
**Escopo:** páginas públicas em `/investigacoes/` e materiais editoriais associados.

## 1. Finalidade

As investigações da Vitrine Ciência devem ajudar o público a compreender fenômenos ambientais e ecológicos por meio de evidências científicas. A página não deve funcionar como diário de processamento, inventário de arquivos ou documentação de desenvolvimento.

A pergunta editorial é: **o que o visitante precisa compreender sobre o fenômeno e o que as evidências permitem afirmar?**

## 2. Sequência narrativa

Organizar cada investigação, sempre que o escopo permitir, nesta sequência:

1. **Fenômeno:** o que está acontecendo e por que merece investigação.
2. **Mecanismos:** quais processos físicos, ecológicos ou socioambientais podem produzir o fenômeno.
3. **Evidências:** quais variáveis são observadas, quais fontes as fornecem e o que cada uma representa.
4. **Demonstração:** o que mapas, gráficos, tabelas e comparações mostram nos dados disponíveis.
5. **Interpretação:** quais conclusões são sustentadas, quais permanecem incertas e quais dados adicionais seriam necessários.

A sequência é conceitual, não uma exigência de cinco páginas. A arquitetura pode variar quando a pergunta científica justificar, mas a narrativa deve continuar orientada à compreensão do fenômeno.

## 3. Conteúdo apropriado à interface pública

Priorizar perguntas científicas compreensíveis, mecanismos físicos/ecológicos, variáveis observadas e seu significado, fontes e papéis, períodos e suportes espaciais relevantes, resultados efetivamente calculados, incertezas, lacunas, limitações, referências e acesso às fichas das fontes.

Detalhes técnicos podem aparecer quando forem necessários para interpretar a evidência. Devem ser explicados em linguagem orientada ao significado, não como uma lista de operações.

## 4. Conteúdo que não deve ocupar a narrativa pública

Não apresentar como conteúdo editorial:
- nomes de scripts, notebooks, pastas de execução ou arquivos intermediários;
- identificadores de versões internas de processamento (por exemplo, V2/V3);
- estados de execução, logs, checklists ou manifestos de pipeline;
- contagem de rasters processados ou tarefas executadas;
- nomes de variáveis internas e artefatos de controle sem significado para o fenômeno;
- detalhes de implementação que não alterem a interpretação científica.

Esses elementos pertencem a documentação de desenvolvimento, auditorias, registros de proveniência ou fichas técnicas. Retirá-los da narrativa pública não significa apagar a rastreabilidade: significa apresentá-la na camada documental apropriada.

## 5. Regras para evidências e afirmações

- Distinguir observação, variável derivada, indicador, associação e inferência causal.
- Não chamar temperatura da superfície de temperatura do ar.
- Não apresentar mapas de distribuição espacial como estimativas de intensidade de ilha de calor sem contraste e referência definidos.
- Não inferir causalidade a partir de coincidência espacial.
- Não transformar ausência de observação em zero, valor baixo ou dado interpolado sem método explícito e justificado.
- Não apresentar comparações como resultados quando ainda não foram calculadas e avaliadas.
- Informar períodos e suportes espaciais quando diferenças entre fontes possam alterar a comparação.
- Preservar incertezas e limitações junto ao resultado a que se referem.

## 6. Arquitetura de página recomendada

**Visão geral:** pergunta científica, relevância, síntese dos mecanismos e evidências, limites atuais e percurso para conteúdos aprofundados.

**Fenômeno:** conceitos essenciais, mecanismos físicos/ecológicos, escalas, fatores de controle e referências.

**Fontes de evidência:** o que cada fonte observa, papel de cada variável, período, unidade e suporte relevantes, complementaridade, qualidade, lacunas e acesso às fichas técnicas.

**Caso aplicado:** pergunta territorial, mapas e gráficos, observações sustentadas, comparações integradas somente quando calculadas, limites e próxima evidência necessária.

## 7. Princípios visuais e de interação

- Usar diagramas para explicar relações e mecanismos, não para decorar páginas.
- Dar prioridade a mapas e gráficos que respondam diretamente à pergunta científica.
- Não usar cartões de inventário de produto como substitutos de resultados.
- Evitar repetir a mesma informação em hero, cartões, tabelas e legendas.
- Manter legendas, unidades, períodos, fontes e ausência de dados visíveis.
- Usar títulos que descrevam o fenômeno ou a pergunta, não o nome de um script.
- Preservar navegação previsível, hierarquia tipográfica, responsividade, contraste e acesso por teclado.

## 8. Critérios de aceite editorial

Uma página só está pronta quando:
1. sua pergunta e seu objeto científico estão claros no primeiro bloco;
2. cada seção contribui para explicar o fenômeno ou interpretar evidências;
3. cada fonte tem papel explícito e não é confundida com outra variável;
4. resultados não realizados não são apresentados como achados;
5. limitações relevantes aparecem junto à interpretação;
6. não há metadados internos de execução na interface;
7. links, âncoras, imagens, legendas e navegação funcionam em desktop e mobile;
8. testes automatizados protegem a narrativa e os limites científicos contra regressões.

## 9. Aplicação inicial: temperatura da superfície em Lavras

A investigação de Lavras adota a sequência: diferenças na resposta térmica das superfícies; balanço de energia, evapotranspiração, albedo, armazenamento e geometria; temperatura da superfície Landsat e cobertura da terra MapBiomas; mapas municipais atualmente disponíveis; interpretação condicionada por 74,23% de cobertura térmica válida, suporte térmico efetivo de 100 m e limites para estimar SUHII, comparar classes e inferir causalidade.

A comparação estatística da temperatura entre classes de cobertura permanece uma pergunta a investigar, não um resultado já demonstrado.
