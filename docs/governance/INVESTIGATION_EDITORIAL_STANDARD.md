# Padrão editorial das investigações científicas

**Versão:** 1.4
**Data:** 7 de dezembro de 2026
**Estado:** padrão editorial alinhado aos três habitats da Vitrine  
**Escopo:** páginas públicas em `/investigacoes/`, navegação e materiais editoriais associados.

## 1. Finalidade e regra central

As investigações da Vitrine Ciência conduzem uma trajetória de conhecimento sobre fenômenos ambientais: explicam os processos ecológicos envolvidos, mostram como afetam ecossistemas, pessoas e outros animais e demonstram como evidências científicas disponíveis podem apoiar compreensão e decisões melhores.

A pergunta editorial que governa cada página é:

> O que o visitante precisa compreender sobre o fenômeno e o que as evidências efetivamente permitem afirmar?

A investigação não é diário de processamento, inventário de arquivos, documentação de desenvolvimento ou tutorial de scripts. Não deve se transformar em aula técnica de processamento de dados ou de sensoriamento remoto. Métodos, sensores e produtos entram apenas quando forem indispensáveis para interpretar uma evidência, em linguagem proporcional ao público. O centro da narrativa é o fenômeno, sua ecologia, seus efeitos sobre a vida e o significado das evidências.

**A ordem editorial é determinada pelo fenômeno e pela pergunta científica, não pela ordem em que os dados foram processados.**

A policrise planetária é a motivação e o contexto socioecológico, não o objeto obrigatório de cada investigação. A finalidade da Vitrine é estimular a investigação científica e o uso de dados para compreender a natureza e fundamentar ações, com especial atenção às soluções baseadas na natureza. Cada investigação oferece uma ação observável do leitor (localizar, comparar, registrar, interpretar ou avaliar), sem apresentar hipóteses como resultados.

## 2. Arquitetura narrativa: quatro etapas

Cada investigação deve oferecer quatro funções narrativas. Elas podem corresponder a páginas separadas ou a seções de uma mesma página; a divisão em quatro URLs não é obrigatória. A navegação deve permitir acesso direto às etapas publicadas, sem impor leitura linear.

| Etapa | Título público | Pergunta orientadora | Conteúdo principal |
|---|---|---|---|
| 01 | **O fenômeno** | O que acontece na natureza e por que isso importa? | Situação reconhecível, pergunta científica, princípios gerais do processo e relevância para a vida. |
| 02 | **Como a paisagem regula o fenômeno** | Quais processos e relações ecológicas o produzem ou modificam? | Mecanismos ecológicos, relações entre vegetação, água, solo, clima e uso do território. |
| 03 | **O que os dados mostram** | Como o fenômeno aparece em um território real? | Evidências, leitura orientada de mapas ou observações, resultados, incertezas e limites. |
| 04 | **O que podemos fazer?** | Como as evidências ajudam a escolher e avaliar respostas? | Efeitos sobre a vida, prioridades, intervenções e indicadores de acompanhamento. |

### 2.1. Relação entre as etapas

- A etapa 01 aproxima a pergunta científica da experiência e da paisagem, sem antecipar conclusões.
- A etapa 02 explica mecanismos ecológicos; não deve ser uma lista de métodos de análise ou de operações de sensores.
- A etapa 03 apresenta evidências de um território e orienta a leitura, com os limites junto às afirmações.
- A etapa 04 usa as evidências para discutir efeitos sobre a vida, decisões e como acompanhar os benefícios.
- A proveniência e a documentação detalhada das fontes permanecem disponíveis em conteúdo complementar e nas fichas do catálogo; não constituem uma etapa técnica obrigatória.

**Fontes e dados** é um conteúdo complementar, não uma etapa de aprendizagem nem uma aula de processamento. Pode identificar as fontes utilizadas, o que cada uma representa, sua cobertura e limitações, e encaminhar às fichas do catálogo. Informações essenciais para interpretar uma evidência — sobretudo limitações e incertezas — devem permanecer visíveis na etapa 03. Detalhes técnicos adicionais podem ficar em aprofundamento opcional.

### 2.2. Mapeamento do piloto de Lavras

A sequência principal do estudo de caso fica:

1. `investigacoes/ilhas-de-calor/` — O fenômeno;
2. `investigacoes/ilhas-de-calor/fenomeno/` — Como a paisagem regula o calor;
3. `investigacoes/ilhas-de-calor/caso-lavras/` — Termorregulação em Lavras;
4. `investigacoes/ilhas-de-calor/impactos/` — O que podemos fazer?

A rota `investigacoes/ilhas-de-calor/dados-orbitais/` permanece como página complementar de fontes e dados, fora da sequência principal. As URLs publicadas são preservadas.

## 3. Extensão e profundidade

Os limites abaixo são metas editoriais para a leitura principal, não cotas que autorizem retirar informação necessária à compreensão ou à integridade científica.

| Etapa | Extensão-alvo |
|---|---:|
| 01. O fenômeno | 100–180 palavras |
| 02. Explicação ecológica | 250–450 palavras |
| 03. Evidências locais | 250–450 palavras |
| 04. Respostas e avaliação | 250–450 palavras |
| **Total desejável** | **850–1.530 palavras** |

A contagem exclui títulos, legendas, referências, metadados e rótulos de interface. As descrições de fontes devem ser concisas; metadados completos continuam nas fichas do catálogo.

Regras de composição:
- Uma pergunta científica principal por investigação.
- Uma ideia central por seção; em geral, 3–5 seções principais por etapa.
- Preferir parágrafos de 2–4 frases, aproximadamente 40–90 palavras.
- Apresentar a resposta essencial antes dos detalhes.
- Definir termos técnicos no primeiro uso; evitar siglas sem expansão.
- Não repetir a mesma informação no título, texto, cartão, gráfico e legenda.
- Usar aprofundamento opcional para detalhes que não sejam necessários à primeira leitura.
- Manter visíveis no texto principal as limitações que mudam o sentido de um resultado.
- Se a complexidade científica exigir mais texto, justificar a extensão pela necessidade explicativa, não pela quantidade de métodos disponíveis.

### 3.1. Camadas de leitura

1. **Leitura imediata:** título informativo, pergunta, síntese e imagem ou figura principal.
2. **Leitura narrativa:** explicação dos mecanismos e interpretação das evidências.
3. **Aprofundamento:** definições, equações, métodos, incertezas adicionais, referências e documentação.

A camada técnica complementa a narrativa; não deve ser requisito para entender a conclusão principal.

## 4. Linguagem e voz editorial

- Escrever em português claro, preciso e direto.
- Preferir termos concretos a jargões; quando um termo técnico for necessário, explicá-lo pelo significado.
- Formular títulos como perguntas ou afirmações sobre o fenômeno, não como nomes de scripts, sensores ou arquivos.
- Distinguir o que foi observado, calculado, inferido e apenas proposto.
- Evitar tom alarmista, sensacionalista, promocional ou de falsa certeza.
- Conectar a compreensão científica a decisões possíveis, adaptação e mitigação, sem transformar a página em campanha ou chamada de mobilização genérica. O objetivo da Vitrine é compreensão científica, interpretação e demonstração de como evidências podem informar decisões.
- Não antropomorfizar processos naturais nem transformar correlação em explicação causal.

O *Guia Prático para Comunicar Futuros* oferece princípios úteis: imagens reconhecíveis e contextualizadas, correspondência entre imagem e mensagem, linguagem acessível e teste de compreensão (especialmente páginas 19 e 24–31). Esses princípios são adaptados à comunicação científica da Vitrine; sua lógica de mobilização não é transferida automaticamente.

## 5. Sistema visual

### 5.1. Direção de arte

A direção vigente da interface é o **Atlas Científico**, publicada no PR #341. A apresentação **Dinâmica Térmica Multiescala** permanece referência de composição de figuras. Aplicar:
- fundo grafite esverdeado e superfícies verde profundo na interface;
- tipografia marfim de alto contraste; pranchas de evidência podem manter fundo claro e texto escuro;
- verde para ecologia e ação;
- azul para água, evidência e informação;
- âmbar para calor e energia, respeitando as legendas científicas originais;
- linhas finas, textura topográfica discreta, divisões e respiro editorial;
- hierarquia tipográfica nítida e títulos curtos;
- figuras científicas limpas, com legendas e rótulos legíveis.

Anéis concêntricos, gradientes térmicos e metáforas de escala só devem ser usados quando representarem uma relação científica real. Diagramas devem explicar relações ecológicas ou a conexão entre os habitats, não representar pipelines ou rotinas de processamento. Não transformar a identidade visual em ornamento repetido. Cores de mapas e gráficos que codificam dados não devem ser recoloridas para atender ao tema do site.

### 5.2. Fotografias

- Priorizar fotografias próprias, documentais ou de fontes identificadas, contextualizadas no território e no fenômeno.
- Evitar bancos de imagens genéricos, cenas encenadas e pessoas ou paisagens que não representem o contexto descrito.
- Não usar imagem gerada por IA como se fosse registro fotográfico de uma localidade, evento ou observação real.
- Imagem ilustrativa deve ser identificada como tal e não pode ser apresentada como evidência.
- Informar autoria/fonte, local e data quando conhecidos, licença ou condição de uso e texto alternativo.
- A legenda deve dizer o que observar e por que a imagem está ali; não apenas repetir o título.

### 5.3. Diagramas e esquemas

- Usar para explicar mecanismos, fluxos físicos, relações ecológicas, escalas ou estruturas conceituais.
- Cada diagrama deve responder a uma pergunta explicativa.
- Setas, cores, formas e distâncias precisam ter significado definido.
- Distinguir esquema conceitual de representação quantitativa ou espacial.
- Não apresentar fluxogramas de scripts, pipelines, etapas de processamento ou arquitetura computacional como explicação do fenômeno.
- Incluir legenda, rótulos, unidade quando aplicável e texto alternativo ou descrição equivalente.

### 5.4. Gráficos

- Usar apenas resultados efetivamente calculados e revisados.
- O título deve antecipar a pergunta ou o padrão demonstrado, sem exagerar a conclusão.
- Identificar variáveis, eixos, unidades, período, grupos, amostra e incerteza quando pertinentes.
- Explicar barras de erro, intervalos, linhas de tendência e suavizações.
- Não usar eixo truncado, escala inconsistente, dupla escala ou paleta que induza interpretação indevida.
- Não ocultar valores ausentes, tamanho amostral ou baixa cobertura.
- Garantir legibilidade em celular; se necessário, simplificar o gráfico ou oferecer versão ampliada acessível.

### 5.5. Mapas

- Informar variável mapeada, território, período, unidade, fonte, legenda e referência espacial.
- Indicar escala, resolução ou suporte espacial quando relevantes para a interpretação.
- Identificar explicitamente NoData/áreas sem observação; ausência de dado não é zero nem valor baixo.
- Usar cores com significado consistente e contraste suficiente.
- Não sugerir causalidade ou precisão maior do que a fonte e o suporte permitem.
- Mapas devem responder à pergunta da investigação; não criar mapas apenas para preencher a página.

### 5.6. Quantidade e hierarquia

- Uma figura principal por seção é preferível.
- Na etapa 03, priorizar 2–4 figuras centrais; usar até 5 quando cada uma acrescentar evidência independente.
- Evitar fotografias decorativas, galerias extensas e repetição da mesma figura em diferentes tamanhos.
- Legendas e fontes fazem parte da figura e não podem ser removidas em layouts responsivos ou de impressão.

## 6. Interações visuais permitidas

Interação só deve ser implementada quando aumentar compreensão, comparação ou descoberta. O conteúdo essencial deve permanecer disponível sem interação.

### Permitidas
- Navegação persistente entre as quatro etapas, com etapa atual claramente identificada.
- Navegação por âncoras para seções longas.
- Acordeões ou elementos `details/summary` para aprofundamento técnico secundário.
- Comparação antes/depois ou imagem convencional/térmica quando as imagens forem da mesma cena, com registro espacial/temporal compatível e identificação explícita.
- Alternância entre séries, classes ou camadas quando a comparação mantiver escalas, unidades e legendas coerentes.
- Tooltips apenas para definições complementares; informação essencial não pode depender de hover.
- Links diretos para fichas do catálogo e fontes originais.

### Não incorporar como padrão
- reprodução automática de vídeo, áudio ou animação;
- carrossel automático ou conteúdo essencial escondido em carrossel;
- parallax, scroll-jacking, animação decorativa ou transições que atrasem o acesso;
- interações dependentes exclusivamente de hover;
- quizzes, pontuação, gamificação ou atividades escolares recorrentes;
- pop-ups intrusivos ou modais para conteúdo necessário;
- geovisualizador ou ferramenta cartográfica independente como destino principal;
- filtros complexos que desviem a atenção da pergunta científica.

Toda interação deve funcionar por teclado, ter foco visível, rótulos acessíveis, alternativa textual e comportamento responsivo. Respeitar `prefers-reduced-motion`. Nenhuma interação pode esconder limitações, unidades, fontes ou resultados essenciais.

## 7. Fontes, produtos e proveniência

O complemento de fontes e dados apresenta os recursos efetivamente utilizados. Os mapas e resultados da etapa 03 ligam diretamente às fichas e fontes pertinentes.

Para cada fonte/produto, informar, conforme disponível e relevante:
1. nome reconhecível e produtor/responsável;
2. papel na investigação (observação principal, contexto, validação ou dado auxiliar);
3. variável ou informação fornecida;
4. período de referência e período efetivamente utilizado;
5. abrangência territorial e suporte/resolução espacial ou temporal;
6. identificador da ficha da Vitrine (DR e, quando aplicável, DP);
7. link para a ficha completa e link para a fonte/provedor original;
8. limitações que afetem a interpretação.

Regras:
- Diferenciar fonte/provedor, produto, distribuição e rota de acesso.
- Mostrar primeiro o nome e a função científica; IDs são identificadores auxiliares, não o título principal.
- Distinguir claramente produto utilizado, fonte contextual e recurso apenas candidato ou recomendado.
- Não apresentar candidato como dado utilizado.
- Não criar identificador, período, unidade, resolução, licença ou rota que não esteja confirmado.
- Se não houver ficha catalográfica, ligar à fonte oficial disponível e registrar a lacuna; não inventar DR/DP.
- A legenda de cada figura deve identificar a fonte dos dados e o período. Quando a figura for derivada, descrever em linguagem pública a operação relevante (por exemplo, composição sazonal ou agregação espacial), sem expor nomes de scripts ou arquivos internos.
- Metadados completos, versões, distribuições, condições de acesso e proveniência detalhada permanecem nas fichas do catálogo.

## 8. Integridade científica

Toda investigação deve:
- distinguir observação, dado derivado, indicador, associação e inferência causal;
- informar o que a variável mede e o que não mede;
- respeitar unidade, período, resolução, suporte espacial e desenho amostral;
- manter incertezas, lacunas e limitações junto à afirmação afetada;
- não converter ausência de observação em zero, valor baixo ou dado interpolado sem método explícito;
- não apresentar como resultado uma comparação ainda não calculada e validada;
- não generalizar além do território, período, amostra ou desenho de estudo;
- distinguir evidência publicada de análise exploratória da própria Vitrine.

No piloto térmico, por exemplo, temperatura da superfície não equivale a temperatura do ar ou conforto térmico; um mapa de LST não demonstra sozinho intensidade de ilha de calor superficial; coincidência espacial não comprova causalidade.

## 9. Estrutura editorial reutilizável

### Etapa 01 — O fenômeno
- título específico e pergunta principal em linguagem direta;
- cena, situação ou observação que ajude a reconhecer o fenômeno;
- explicação breve de por que ele importa para os ecossistemas e para a vida;
- indicação do território e da escala, quando pertinente;
- orientação clara para continuar a investigação.

### Etapa 02 — Explicação ecológica
- resposta à pergunta sobre como o fenômeno acontece;
- relações ecológicas e processos indispensáveis à compreensão;
- diagrama ou ilustração que explique essas relações;
- fatores ambientais e territoriais que modificam o fenômeno;
- escalas temporal e espacial relevantes;
- distinções necessárias para evitar confusão entre variáveis.

### Etapa 03 — Evidências no território
- pergunta empírica e território/período analisados;
- evidências verificadas com figuras, legendas, lacunas e orientação para leitura;
- distinção entre observação, associação e explicação;
- links para as fichas DR/DP e para as fontes originais.

### Etapa 04 — Respostas e avaliação
- efeitos sobre ecossistemas, pessoas e outros animais que ajudem a entender a finalidade da ação;
- vínculo entre evidência, o que observar no local, resposta possível e indicador de acompanhamento;
- condições para comparar antes e depois e, quando possível, local de referência;
- encaminhamento ao habitat de Soluções e adaptação.

### Conteúdo complementar — Fontes e dados
- identificação concisa das fontes e produtos efetivamente utilizados;
- papel de cada recurso, cobertura e limitações;
- complementaridade entre as fontes;
- acesso às fichas do catálogo e às fontes originais;
- detalhes técnicos adicionais apenas quando necessários para interpretar a evidência.

### Camada transversal — Aprofunde
- métodos e critérios que alterem a interpretação;
- equações e definições indispensáveis;
- incerteza e qualidade;
- referências científicas;
- documentação técnica e proveniência adicional, sem converter a investigação em tutorial de ferramentas.

## 10. Critérios de aceite editorial e funcional

Uma investigação só está pronta quando:
1. a pergunta científica e o fenômeno ficam claros no primeiro bloco;
2. as quatro funções narrativas estão presentes ou justificadamente combinadas;
3. a navegação permite acessar diretamente cada etapa publicada;
4. cada seção contribui para compreender o fenômeno ou interpretar evidências;
5. métodos e ferramentas não substituem a explicação científica;
6. cada figura tem função, legenda, fonte e alternativa textual;
7. mapas e gráficos informam unidades, período, suporte e ausência de dados quando pertinentes;
8. cada fonte tem papel explícito e ligação correta à ficha e ao provedor;
9. resultados não realizados não aparecem como achados;
10. limitações importantes permanecem visíveis junto à interpretação;
11. não há metadados internos de execução na interface pública;
12. navegação, âncoras, links, teclado, responsividade e impressão funcionam;
13. a página é compreensível sem depender de tooltips, animações ou interação;
14. o teste editorial é feito também por alguém que não participou da produção.

## 11. Referências de direção

- **Dinâmica Térmica Multiescala** — referência visual para hierarquia, espaço, tipografia, paleta e esquemas de escala.
- **O Fim do Mês Chega Antes do Fim do Mundo — Guia Prático para Comunicar Futuros** — referência de comunicação acessível, autenticidade visual e teste de compreensão; adaptar os princípios ao propósito científico da Vitrine.
- **Narrative Visualization: Telling Stories with Data** — referência conceitual para equilibrar narrativa editorial e exploração pelo leitor.
- **WCAG 2.2** — referência de acessibilidade para navegação, conteúdo visual e interações.

Este padrão deve ser versionado quando houver mudança de regra editorial. Ajustes de conteúdo de uma investigação não alteram o padrão por si só.

A interface e os materiais públicos devem falar diretamente com o leitor sobre o fenômeno. Registre justificativas de produção e decisões de edição na documentação interna. Nas legendas, nomeie o processo ilustrado. Quando um limite científico afetar a leitura, formule-o como orientação para interpretar a evidência.

As figuras seguem o [Padrão visual das investigações](INVESTIGATION_VISUAL_STANDARD.md), com critérios específicos para ilustração, esquema, infográfico, mapa, gráfico e fotografia.
