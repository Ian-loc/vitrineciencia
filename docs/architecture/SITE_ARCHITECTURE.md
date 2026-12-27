# Arquitetura do novo site — Vitrine Ciência

**Data:** 3 de dezembro de 2026  
**Status:** base técnica, percurso científico inicial e mapas municipais publicados
**Base:** main após a reorganização do repositório (PR #291)  
**Objetivo:** entregar uma Vitrine integrada, científica, educativa, acessível e publicável sem substituir desnecessariamente o catálogo que já funciona.

## 1. Decisão de produto

A Vitrine Ciência terá duas experiências complementares, com a mesma identidade e a mesma base de dados:

1. **Descobrir dados:** localizar fontes, produtos, registros, coleções e formas de acesso.
2. **Compreender e investigar:** aprender sobre fenômenos ambientais e acompanhar investigações que usam dados reais.

A camada de investigações não substituirá o catálogo nem duplicará suas fichas. Ela organizará uma trajetória educativa entre pergunta científica, fenômeno, evidência, produto de dados, interpretação e fonte original.

O site atual continua sendo a base funcional. A nova versão será construída por evolução incremental, mantendo URLs, registros, IDs e mecanismos de descoberta que já passaram por QA.

## 2. Arquitetura técnica

### 2.1 Stack adotada

| Camada | Tecnologia | Decisão |
|---|---|---|
| Marcação | HTML5 semântico | Páginas estáticas, headings estruturados, landmarks e formulários nativos |
| Estilo | CSS3 | Tokens existentes, componentes reutilizáveis, layout responsivo e impressão |
| Interação | JavaScript moderno sem framework | Módulos por página e componentes compartilhados |
| Dados no navegador | JSON estático local | Read models gerados no build; sem dependência de APIs externas em tempo de navegação |
| Build e validação | Python 3 | Geração de índices, páginas, artefatos e validação dos contratos |
| QA | Node.js + Playwright | Testes funcionais, responsivos, de navegação e regressão |
| CI/CD | GitHub Actions | Validar PR, gerar artefato, publicar e executar smoke |
| Hospedagem | GitHub Pages | Distribuir somente o artefato validado em _site/ |

Não introduzir React, Vue, Angular, banco de dados ou backend nesta entrega. O catálogo atual e a nova camada educativa são predominantemente estáticos, e o pipeline existente já gera JSON e HTML adequados a essa escala. Uma mudança de framework só será considerada se surgir requisito funcional mensurável que a stack atual não consiga atender.

### 2.2 Estrutura de código

A estrutura física definida em REPOSITORY_STRUCTURE_2026-12-03.md permanece a autoridade.

- HTML de entrada na raiz: páginas globais já publicadas.
- investigacoes/: páginas da camada educativa, organizadas por investigação.
- assets/: CSS, JavaScript e imagens do runtime ativo.
- data/: tabelas canônicas, autoridades JSON e read models.
- schema/: contratos JSON Schema.
- scripts/: builders, validadores e QA.
- archive/: protótipos e código retirados do runtime; nunca publicados.

O diretório _site/ é saída gerada. Não editar manualmente nem usar como fonte de conteúdo.

### 2.3 Responsabilidade dos módulos

**HTML**
- estrutura de página, conteúdo editorial, navegação, formulários e landmarks;
- não armazenar cópias extensas de metadados de catálogo em páginas de investigação;
- páginas por diretório usarão index.html para gerar URLs estáveis e legíveis.

**CSS**
- style.css mantém os tokens de cor, superfície, tipografia e espaçamento existentes;
- accessibility.css, print.css e institutional-support.css mantêm responsabilidades transversais;
- novos componentes devem reutilizar os tokens e classes existentes;
- evitar acumular novos arquivos de correção pontual. Quando um componente for consolidado, remover regras substituídas somente após QA.

**JavaScript**
- navigation.js: navegação responsiva global;
- source-discovery-v2.js: busca e filtros de fontes;
- products.js: busca, filtros e comparação de produtos;
- página inicial: contagens materializadas por build_site_artifact.py, sem fetch para números estáticos; CSS consolidado por composição na publicação, com chaves de cache por conteúdo;
- novos módulos de investigação devem ter escopo próprio e reutilizar helpers compartilhados quando houver necessidade real;
- não adicionar lógica de domínio científico diretamente ao módulo global de navegação.

**Python**
- builders transformam fontes canônicas e manifestos curados em read models públicos;
- validadores verificam IDs, contratos, proveniência, rotas, arquivos obrigatórios e fronteira de publicação;
- o build público deve continuar baseado em allowlist explícita.

### 2.4 Pipeline de publicação

    CSVs canônicos + autoridades JSON + manifestos curados
                         ↓
             validadores e builders Python
                         ↓
           read models JSON + páginas HTML
                         ↓
            build_site_artifact.py
                         ↓
           artefato isolado em _site/
                         ↓
          fechamento de links e QA Playwright
                         ↓
       upload do Pages artifact e deploy em main

PRs executam validação e QA sem publicar. Push validado em main gera o artefato e aciona o deploy. O conteúdo de archive/, migration/, candidates/ e data/quarantine/ não pode entrar no artefato.

## 3. Busca e filtros — contrato de implementação

### 3.1 O que já existe e deve ser reaproveitado

A busca atual não precisa ser reescrita:

- assets/source-discovery-v2.js já normaliza texto Unicode, lê parâmetros da URL, atualiza a URL com history.replaceState e restaura filtros no evento popstate.
- assets/products.js já usa URLSearchParams, history.replaceState e popstate para manter a consulta e os filtros de Dados detalhados.
- as páginas carregam JSONs locais gerados pelo build;
- os formulários usam controles HTML nativos, rótulos e áreas de status.

A nova camada deve estender esse padrão, não criar um segundo mecanismo de busca global.

### 3.2 Escopos de busca

| Escopo | Página | Corpus |
|---|---|---|
| Descoberta geral | index.html / sources.html | fontes e plataformas DR |
| Dados detalhados | products.html | produtos DP e distribuições DD relacionadas |
| Investigações | investigacoes/ | investigações e páginas educativas publicadas |

A busca da Home encaminha a consulta ao catálogo de fontes. Dados detalhados mantém sua busca própria. A seção Investigações terá busca apenas quando o número de investigações justificar; com uma única investigação, cards temáticos e navegação são mais úteis.

### 3.3 Algoritmo

1. O build gera JSON local a partir das autoridades do catálogo e dos manifestos da investigação.
2. O navegador carrega o JSON uma vez por página, sem consulta remota por tecla ou mudança de filtro.
3. A busca normaliza Unicode (NFD), remove diacríticos, converte para minúsculas e compara termos com campos científicos e descritivos definidos para aquele escopo.
4. Cada filtro aplica um predicado sobre os registros elegíveis.
5. Filtros de dimensões diferentes são combinados por AND. Se uma dimensão vier a aceitar múltiplos valores, seus valores serão combinados por OR.
6. A contagem, os chips de filtros ativos, o estado vazio e os resultados são derivados do mesmo conjunto filtrado.
7. A ordenação é aplicada depois da filtragem e nunca altera os dados de origem.

### 3.4 Estado e URL

- Cada controle possui um identificador estável e uma chave de query string documentada.
- A URL é a serialização compartilhável da consulta; abrir ou recarregar a URL restaura busca e filtros.
- Alterações frequentes de filtro atualizam a entrada atual com history.replaceState.
- Voltar/avançar restaura o estado por popstate.
- A ação Limpar filtros remove os parâmetros da consulta sem perder o caminho da página ou a âncora.
- Valores desconhecidos ou inválidos são ignorados com segurança e não devem quebrar a página.
- Não persistir filtros em localStorage: a URL compartilhável é a fonte de estado reproduzível.

### 3.5 Filtros por contexto

**Fontes:** tema/fenômeno, território, tipo de informação e forma de acesso como filtros principais; escopo Brasil, área de pesquisa, download e outros refinamentos como filtros secundários.

**Dados detalhados:** fenômeno, território, tipo de item e forma de acesso como filtros principais; fonte, formato, disponibilidade de download, período, suporte espacial, licença e autenticação como filtros secundários.

**Dados orbitais da investigação:** função científica (térmico, óptico/vegetação, cobertura, superfície construída, qualidade), missão/sensor, período e suporte espacial. Provedor, formato e autenticação ficam em filtros secundários.

Os filtros devem ser derivados de valores reais e curados. Não criar facetas com um único item se não melhorarem a descoberta.

### 3.6 Acessibilidade e estados

- formulário com label visível ou acessível, button submit e controles nativos;
- contagem em aria-live="polite";
- foco preservado após atualização de resultados;
- filtros ativos removíveis por teclado;
- mensagem de estado vazio com ação para limpar;
- nenhum conteúdo essencial dependente de hover;
- filtros avançados recolhidos inicialmente, sem esconder limitações ou informações críticas.

## 4. Arquitetura da informação — páginas e responsabilidades

### 4.1 Mapa global

    Vitrine Ciência
    ├── Início
    ├── Investigações científicas
    │   ├── Índice de investigações
    │   └── Ilhas de calor superficiais
    │       ├── Visão geral
    │       ├── O fenômeno
    │       ├── Dados de satélite
    │       ├── Estudo de caso: Lavras
    │       └── Como investigar (futuro)
    ├── Explorar dados
    ├── Dados detalhados
    ├── Índice de produtos
    ├── Análises do acervo
    ├── Registros individuais DR
    ├── Sobre a Vitrine
    └── Sobre o acervo

### 4.2 Páginas existentes — preservar e melhorar incrementalmente

| Página/rota atual | Responsabilidade |
|---|---|
| / | Entrada por pergunta científica, busca geral, temas e indicadores do acervo |
| /sources.html | Descobrir fontes e plataformas; filtros por tema, território, informação e acesso |
| /products.html | Comparar produtos detalhados, cobertura, período, formato e acesso |
| /products-list.html | Índice compacto de produtos |
| /analytics.html | Explicar composição e características do acervo |
| /analytics-products.html | Análises agregadas dos produtos |
| /registros/dr####/ | Ficha canônica de uma fonte, relações com produtos, acesso, proveniência e curadoria |
| /about.html | Método, escopo, governança e citação |

Não duplicar conteúdo da ficha DR nas páginas educativas. A página de investigação apresenta o papel do dado; a ficha do catálogo permanece a autoridade para os metadados da fonte.

### 4.3 Novas páginas de investigação

| Página/rota proposta | Pergunta respondida | Conteúdo |
|---|---|---|
| /investigacoes/ | O que posso investigar? | Índice de investigações e fenômenos |
| /investigacoes/ilhas-de-calor/ | Qual é a pergunta e como percorrer o estudo? | Hub, contexto, pergunta central e percurso |
| /investigacoes/ilhas-de-calor/fenomeno/ | O que é uma ilha de calor superficial e por que ocorre? | Processos físicos/ecológicos, escalas e distinção LST/ar |
| /investigacoes/ilhas-de-calor/dados-orbitais/ | Quais dados orbitais observam o fenômeno e seu contexto? | Famílias de dados, produtos, sensores, limitações e acesso |
| /investigacoes/ilhas-de-calor/caso-lavras/ | Como esses dados são aplicados em uma investigação real? | Área, período, produtos usados, mapas, interpretação e limites |
| /investigacoes/ilhas-de-calor/como-investigar/ | Como reproduzir o procedimento? | Tutoriais técnicos futuros; não publicar até validar os passos |

A página Como investigar é uma reserva de arquitetura, não uma página vazia a publicar. Conteúdo de drones e sensores de campo pertence a uma trilha futura separada.

## 5. Arquitetura da navegação

### 5.1 Navegação principal

A navegação global terá cinco entradas:

1. Início (marca);
2. Investigações;
3. Explorar dados;
4. Dados detalhados;
5. Sobre (menu com Sobre a Vitrine e Sobre o acervo).

O item Investigações deve ficar visível como caminho próprio, sem substituir Explorar dados. O usuário pode chegar ao catálogo sem passar pela trilha educativa e pode aprender sobre um fenômeno sem precisar conhecer previamente os nomes das fontes.

### 5.2 Navegação contextual

- Breadcrumb em páginas de investigação e registros;
- índice de seções em páginas longas, sem ocultar conteúdo;
- links contextuais entre fenômeno, dados orbitais e estudo de caso;
- chamadas para abrir o registro DR ou o provedor original;
- links de retorno à exploração geral.

### 5.3 Jornadas prioritárias

**Investigar um fenômeno:** Início → Investigações → Ilhas de calor → O fenômeno → Dados de satélite → Estudo de caso.

**Encontrar um dado:** Início → Explorar dados ou Dados detalhados → registro DR → rota de acesso → provedor.

**Entender uma evidência:** Estudo de caso → mapa/gráfico → variável e unidade → produto de origem → limitações e proveniência.

**Acessar diretamente:** link compartilhado com filtros ou capítulo abre a página e restaura o estado sem exigir navegação prévia.

## 6. Modelo de conteúdo e dados

### 6.1 Entidades

- **Investigação:** pergunta científica, território, escopo, status editorial e percurso.
- **Capítulo:** página com objetivo didático, rota, ordem e estado editorial.
- **Família de dados:** agrupamento por função científica, não por extensão de arquivo.
- **Produto orbital:** identidade oficial, missão, sensor, coleção, variável, unidade, período, suporte e qualidade.
- **Registro da Vitrine:** entidade canônica DR que descreve uma fonte/plataforma.
- **Produto catalogado:** entidade DP existente quando houver ficha própria.
- **Distribuição:** entidade DD que descreve uma rota de acesso ou entrega.
- **Produto derivado do projeto:** mapa, gráfico, raster ou tabela produzidos no estudo de caso.
- **Ativo visual:** imagem, mapa, gráfico ou diagrama com legenda, texto alternativo e proveniência.
- **Referência:** publicação científica ou documentação oficial.

### 6.2 Relações e autoridade

A investigação não cria cópia paralela do catálogo:

- DR identifica a fonte/plataforma;
- DP identifica o produto detalhado quando existir no catálogo;
- DD identifica uma distribuição/rota de acesso quando existir;
- manifesto da investigação guarda relações, papel no estudo e status de uso;
- metadados completos e rotas canônicas continuam no catálogo.

Se um produto orbital não possuir DP específico, a página pode identificar o produto oficial e ligar diretamente à documentação do provedor, mas não inventar um ID DR/DP/DD. A lacuna de catalogação será registrada como tarefa curatorial.

### 6.3 Status explícitos

Cada família/produto no estudo de caso deve ter exatamente um status editorial:

- used_in_case: há evidência de processamento/uso no caso;
- available_not_used: produto disponível e verificado, mas não utilizado;
- candidate: opção tecnicamente considerada;
- not_verified: existência, acesso ou uso ainda não confirmados.

A presença de um nome em notebook, script ou lista de candidatos não prova que o produto foi processado ou utilizado.

### 6.4 Campos mínimos para produtos orbitais

- provedor original e organização publicadora;
- missão, satélite e sensor;
- nome oficial, coleção/versão e nível de processamento;
- variável, unidade e natureza da evidência;
- cobertura temporal e datas de aquisição;
- resolução nominal, suporte efetivo e grade de análise em campos separados;
- qualidade, máscara e número de observações quando pertinentes;
- cobertura espacial;
- acesso, autenticação, licença e rota oficial;
- status no estudo de caso;
- limitações e referência de citação.

### 6.5 Regra científica transversal

Não confundir temperatura da superfície terrestre com temperatura do ar. NDVI e reflectância são variáveis ópticas, não medições térmicas. Classificações de cobertura são produtos temáticos derivados. Evapotranspiração modelada não é observação instantânea de LST. Camadas QA/NOBS descrevem qualidade/suporte e não são temperatura.

## 7. Conteúdo educativo e visualizações

A narrativa seguirá a sequência:

**pergunta → explicação do fenômeno → mecanismo ecológico/físico → evidência observável → produto orbital → interpretação → limitações → fonte.**

Uma figura não deve aparecer sem interpretação. Cada mapa ou gráfico precisa de:
- título que expresse a variável ou a mensagem;
- legenda, unidade, escala e referência temporal;
- fonte/produto e missão/sensor;
- resolução nominal e suporte espacial efetivo;
- processamento relevante;
- limitações e qualidade;
- texto alternativo e explicação textual;
- tabela equivalente ou acesso aos dados subjacentes quando possível.

Mapas e gráficos são meios de explicar evidências, não decoração. A mensagem principal deve continuar compreensível sem interação e sem depender apenas de cores.

## 8. Identidade visual e componentes

- Preservar a marca, paleta e tipografia já utilizadas pela Vitrine.
- Manter os três logos institucionais existentes nos lugares institucionais definidos, sem transformá-los em patrocinadores de produtos específicos.
- Estender os tokens CSS existentes; não criar uma identidade paralela para Investigações.
- Usar linguagem visual editorial: títulos orientados por perguntas, etapas numeradas, figuras científicas, legendas, notas de interpretação e fontes.
- Cards devem representar entradas ou produtos comparáveis; não transformar toda a narrativa em cards.
- Desktop e mobile devem manter a mesma hierarquia e leitura.
- Contraste, foco, teclado, reflow, rótulos, texto alternativo e alternativas tabulares são requisitos de implementação.

## 9. Fontes técnicas e pedagógicas

- NOAA, Data in the Classroom: https://www.noaa.gov/office-education/data-in-the-classroom
- NOAA, About Data in the Classroom: https://www.noaa.gov/office-education/data-in-the-classroom/about
- NOAA, Investigating Heat Islands — Teachers: https://www.noaa.gov/office-education/data-in-classroom/heat-islands-for-teachers
- NOAA, Investigating Heat Islands — Students: https://www.noaa.gov/office-education/data-in-classroom/heat-islands-for-students
- NASA, Urban Heat Island Resources from My NASA Data: https://www.nasa.gov/stem-content/urban-heat-island-resources-from-my-nasa-data/
- NASA Earthdata Search: https://search.earthdata.nasa.gov/
- USWDS Search: https://designsystem.digital.gov/components/search/
- USWDS Data Visualizations: https://designsystem.digital.gov/components/data-visualizations/
- WCAG 2.2 em português: https://www.w3.org/Translations/WCAG22-pt-BR/
- MDN URLSearchParams: https://developer.mozilla.org/en-US/docs/Web/API/URLSearchParams
- MDN History.replaceState: https://developer.mozilla.org/en-US/docs/Web/API/History/replaceState
- MDN popstate: https://developer.mozilla.org/en-US/docs/Web/API/Window/popstate_event
- GitHub Pages custom workflows: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site

### Princípios derivados

- NOAA/NASA: começar pela pergunta e pelo fenômeno; conduzir progressivamente até dados e interpretação.
- NASA Earthdata: distinguir descoberta de coleção, seleção do produto e obtenção dos arquivos.
- USWDS Search: manter busca simples, termo persistente, label acessível e busca avançada não dominante.
- USWDS Data Visualizations: explicitar a mensagem, fornecer texto explicativo e alternativa acessível aos gráficos.
- WCAG 2.2: garantir percepção, operação, compreensão e robustez; testar teclado, foco, reflow e contraste.
- MDN: usar APIs nativas URLSearchParams/History para serializar e restaurar o estado da consulta.

## 10. Sequência de implementação

| Etapa | Entrega | Critério de saída |
|---|---|---|
| 0. Repositório | PR #291 integrado à main | Estrutura e CI estáveis |
| 1. Arquitetura do site | Este contrato técnico e editorial | Stack, páginas, navegação, dados e interação definidos |
| 2. Auditoria de conteúdo | Inventário de produtos orbitais e registros DR/DP/DD | Status e proveniência comprovados |
| 3. Fundação de interface | PR #296 integrado: navegação global, camada CSS editorial e templates | QA responsivo sem regressão |
| 4. Índice e hub | PR #296 integrado: `/investigacoes/` e `/investigacoes/ilhas-de-calor/` | Percurso inicial publicado e responsivo |
| 5. Conteúdo científico | Fenômeno, dados orbitais e caso Lavras | Conteúdo e figuras revisados — **em andamento** |
| 6. Interações | Busca/filtros, estado de URL e navegação contextual | Testes funcionais e acessibilidade |
| 7. Publicação final | Build, QA, deploy e smoke de todas as páginas | Site completo e verificado em produção |

A etapa 2 deve ocorrer antes de publicar resultados ou afirmar que um produto foi usado. As etapas de interface podem ser construídas em paralelo apenas quando não dependem de metadados ainda não verificados.

## 11. Critérios de aceite do novo site

1. Todas as páginas existentes continuam funcionando e mantêm URLs públicas.
2. A navegação global distingue Investigações, Explorar dados e Dados detalhados.
3. A seção educativa permite percorrer fenômeno → dados → estudo de caso.
4. Cada produto e ativo visual tem proveniência, período, unidade, suporte e limitações conforme aplicável.
5. Busca e filtros são locais, combináveis, restauráveis por URL e acessíveis.
6. Não há duplicação de metadados canônicos nem IDs inventados.
7. Não há mistura de observação térmica, índice óptico, classificação temática, modelo e camada QA.
8. A interface é responsiva, operável por teclado e testada com leitor de tela.
9. Build e artefato permanecem allowlisted e sem arquivos internos/arquivados.
10. CI, QA visual, testes funcionais e smoke pós-deploy passam.
11. O site publicado corresponde ao commit validado de main.

## 12. Estado desta etapa

A reorganização do repositório foi integrada à main pelo PR #291, commit e79f107ddf7e1818b02337b8ddc720bbd64ee164. A arquitetura técnica e informacional foi consolidada pelo PR #292. A auditoria orbital e a reconciliação do catálogo foram concluídas pelos PRs #293–#295.

A fundação da interface e o primeiro percurso editorial foram publicados pelo PR #296, commit `7abcc5a582118bc31f55952f2718b6570008bd61`: navegação global, índice de investigações e hub de Lavras. O hub apresenta o escopo, os produtos confirmados, os limites de interpretação e o acesso aos capítulos.

O PR #299 publicou os capítulos sobre o fenômeno, os dados orbitais e o estudo de caso. Os PRs #300 e #301 incorporaram os mapas municipais Landsat e MapBiomas ao Caso Lavras. O trabalho editorial segue com a revisão dos ativos radiais e os testes de aceite. O PR #289 foi encerrado sem merge; sua branch permanece apenas como material para reaproveitamento seletivo e não é a arquitetura de referência.


### Navegação direta e identidade editorial (03/12/2026)
A inicial e o índice de investigações passam a oferecer acesso direto aos três capítulos; o hub permanece acessível, mas não é uma etapa obrigatória. O percurso contextual fica antes da introdução e cada capítulo oferece atalhos por âncora. No caso de Lavras, os mapas precedem a ficha detalhada da execução, sem retirar metadados ou alterar URLs. O tema editorial existente (azul-petróleo, terracota, fundos claros) é consolidado nos componentes; as legendas científicas permanecem intactas. O QA verifica atalhos, destinos internos e regressão das páginas.
