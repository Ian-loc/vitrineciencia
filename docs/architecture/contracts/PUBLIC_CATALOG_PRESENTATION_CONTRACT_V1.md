# Contrato de apresentação pública do Catálogo Científico — v1

**Status:** proposta para validação curatorial e de produto  
**Data:** 3 de dezembro de 2026  
**Escopo:** Fase 1 — Padronização do Catálogo Científico  
**Não altera:** schema físico, CSVs canônicos, read model v2 ou runtime publicado.

## 1. Finalidade

Definir como a Vitrine Ciência transforma os metadados canônicos em informações compreensíveis, comparáveis e rastreáveis para o visitante.

O contrato não é uma nova ontologia científica nem uma substituição do modelo de dados. É uma especificação da camada pública de apresentação.

Princípio central:

> A interface pode simplificar a linguagem, mas não pode simplificar a natureza da informação, ocultar incerteza ou atribuir ao dado uma característica que não esteja documentada.

## 2. Autoridades e precedência

| Informação | Autoridade |
|---|---|
| Identidade e descrição do recurso DR | `data/data_resources.csv` |
| Identidade e atributos do produto DP | `data/data_products.csv` |
| Formato, protocolo e condições da distribuição DD | `data/product_distributions.csv` |
| Grafo de rotas e papéis de acesso | `data/access_routes.json` |
| Versões promovidas | `data/offering_versions.json` |
| Declarações de proveniência | `data/provenance_statements.json` |
| Classificações públicas normalizadas existentes | `schema/public-discovery-v0.1.json` e `schema/public-normalization-overrides-v0.1.json` |
| Read models e HTML | artefatos derivados dos builders; nunca são fonte de edição |

`product_distribution_roles.json` é atualmente uma classificação auxiliar consumida pela interface. Antes de se tornar parte do contrato estável, precisa de chave por DD, evidência, data de verificação e validação de cobertura.

Em caso de conflito, prevalece a autoridade canônica do campo. O renderizador não pode escolher silenciosamente uma fonte alternativa.

## 3. Semântica pública das entidades

### DR — Fonte ou recurso catalogado

É o perfil persistente de uma fonte, iniciativa, plataforma, catálogo, infraestrutura, rede, base ou referência.

Não implica que todo DR seja um dataset nem que o responsável institucional esteja individualizado.

### DP — Produto ou oferta de dados

É a unidade que descreve o conteúdo científico ou a oferta consultável: conjunto de dados, série, serviço, catálogo, família de indicadores, coleção de camadas ou saída de software.

O tipo deve ser explícito. Serviço e catálogo não podem ser apresentados como se fossem datasets.

### DD — Forma de distribuição ou acesso

É uma rota concreta para obter, consultar, visualizar ou documentar um DP. Não é, por si só, um novo produto científico.

As DD permanecem subordinadas ao DP e não devem competir com os produtos na navegação principal.

### Versão/coleção

Uma entidade Version só é apresentada como tal quando houver promoção explícita em `offering_versions.json`. Um resumo textual legado não deve ser convertido automaticamente em versão.

### Proveniência

Declarações textuais, agentes e papéis resolvidos são conceitos diferentes. Uma declaração não resolvida deve continuar sendo apresentada como declaração, não como autoria comprovada.

## 4. Hierarquia de descoberta pública

A organização pública recomendada é:

**fenômeno/processo → território → tempo e escala → informação utilizável → forma de acesso → fonte/proveniência.**

Essa hierarquia organiza a descoberta, não substitui os relacionamentos internos DR → DP → DD.

O visitante deve poder começar por um fenômeno ou por um produto, sem precisar conhecer o nome da instituição ou a arquitetura do provedor.

A descoberta por fonte permanece disponível como percurso alternativo.

## 5. Regras de apresentação dos atributos científicos

| Dimensão | Significado | Regra pública |
|---|---|---|
| Abrangência geográfica | Territórios efetivamente cobertos | Mostrar o texto específico do produto; o resumo do DR deve ser identificado como geral |
| Suporte espacial | Unidade/objeto espacial observado ou representado | Não confundir ponto, parcela, estação, polígono, célula raster, grade ou unidade administrativa |
| Resolução espacial | Granularidade espacial declarada | Exibir unidade e contexto; separar grade de entrega, suporte efetivo do sensor e resolução de análise quando coexistirem |
| Cobertura temporal | Intervalo de tempo representado | Não confundir período coberto com frequência de atualização |
| Resolução temporal | Granularidade das observações ou registros | Distinguir evento, aquisição, hora, dia, mês, ano e mapa estático |
| Frequência de atualização | Ritmo de atualização/publicação do provedor | Não tratar como resolução temporal |
| Versão/coleção | Identificação de uma edição ou coleção | Usar a entidade Version quando promovida; não duplicar o resumo legado |
| Status | Condição declarada do produto | Sinalizar especialmente experimental, descontinuado e arquivado |
| Escopo de enumeração | Extensão do inventário/representação catalogada | Informar se é completo no escopo declarado, família, índice externo ou amostra; nunca confundir com completude espacial ou temporal |
| Tipo do produto | Dataset, série, serviço, catálogo etc. | `product_kind` é controlado e não deve ser substituído por `product_family` |
| Família do produto | Linha temática ou família descritiva | Apresentar como agrupamento/subtítulo, não como tipo |
| Natureza | Primário, derivado, agregador, serviço etc. | Apresentar separadamente do tipo de produto |
| Unidade/variável | Unidade e variável efetivamente representadas | Exibir somente quando documentadas no nível adequado; não inferir a partir do nome do produto |

### 5.1. Unidades e resolução

1. Preservar o valor original canônico.
2. Quando o valor for simples e inequívoco, apresentar valor e unidade com notação consistente.
3. Para valores mistos, intervalos, múltiplos sensores ou múltiplas grades, manter a descrição explicativa e separar os componentes quando a evidência permitir.
4. Não converter unidades automaticamente para uniformizar cards.
5. Não tratar escala cartográfica, resolução espacial e suporte espacial como sinônimos.
6. Não inferir resolução efetiva a partir do tamanho do pixel ou do zoom do visualizador.

DP000868 é um caso obrigatório de validação: 30 m da grade de entrega, aproximadamente 100 m de suporte térmico efetivo e 100 m de grade de análise são três fatos diferentes.

### 5.2. Tempo

Manter quatro campos conceitualmente distintos:

- **Cobertura temporal:** quais datas/períodos os dados representam.
- **Resolução temporal:** com que granularidade os registros são observados ou publicados.
- **Frequência de atualização:** com que ritmo o provedor atualiza o produto.
- **Verificação pela Vitrine:** quando a Vitrine conferiu o metadado ou destino.

`last_verified` não é data de atualização do dado.

### 5.3. Informação desconhecida

Não colapsar:

- valor desconhecido;
- valor não confirmado;
- não se aplica;
- ausência de informação;
- rota não aplicável;
- produto experimental.

Não converter desconhecido em “não”, nem ausência de documentação em prova de indisponibilidade.

## 6. Regras de acesso

A interface deve distinguir:

1. Download/arquivo de dados.
2. Página específica para obtenção de dados.
3. Serviço/API de dados.
4. Visualizador ou consulta.
5. Catálogo/índice.
6. Metadados/documentação.
7. Software, modelo ou notebook.
8. Site institucional.

O rótulo da ação deve descrever o destino real. “Acessar dados” só é permitido quando a rota oferece acesso efetivo a dados ou a uma página específica que explicita sua obtenção.

Uma página institucional, documentação ou visualizador não deve receber CTA de download apenas por pertencer ao mesmo provedor.

Quando as licenças diferirem entre DD de um mesmo DP, apresentá-las por distribuição. Um filtro agregado só pode ser rotulado como “possui ao menos uma distribuição com licença aberta” se essa for, de fato, sua regra; não declarar que o produto inteiro é aberto quando apenas uma rota possui licença aberta.

As classes A–E são classificações curatoriais de acesso, não tipos de produto. A interface pública deve usar descrições humanas, sem exigir que o visitante conheça os códigos.

## 7. Regras de proveniência e responsabilidade

- Não usar “Responsável” quando a declaração não discriminar o papel.
- Não converter `owner_or_manager` automaticamente em produtor, autor, mantenedor ou distribuidor.
- Se a declaração for útil, usar “Vínculo institucional informado” e qualificar o estado do papel.
- Só apresentar produtor, mantenedor, distribuidor ou publicador como papel individualizado quando houver evidência e resolução curatorial.
- Referências científicas e fontes de verificação não são rotas de acesso.

## 8. Contrato de cards e fichas

### Card de DP — principal unidade de descoberta

Deve permitir uma decisão inicial rápida:

- nome do produto;
- tipo de produto;
- fonte associada;
- descrição científica curta;
- fenômeno/área;
- território;
- período;
- suporte e resolução espacial, quando comparáveis;
- resolução temporal;
- status e escopo quando relevantes;
- ação principal derivada de uma DD confirmada.

Não precisa reproduzir toda a ficha técnica. Aprofundamento deve estar na ficha do produto.

### Card de DR — perfil de fonte

Deve apresentar:

- nome e tipo público do recurso;
- finalidade;
- temas;
- abrangência geral;
- síntese do que oferece;
- ligação para produtos associados.

Não deve colocar a declaração de responsabilidade não resolvida como autoria ou gestão comprovada.

### Ficha de DR

Deve separar visualmente:

1. Identidade e finalidade do recurso.
2. Resumo geral da cobertura, explicitamente não substitutivo dos atributos de cada DP.
3. Produtos/serviços associados.
4. Rotas próprias do recurso (site, documentação, portal, serviço etc.).
5. Proveniência e referências.
6. Limitações, condições e data de verificação pela Vitrine.

### Detalhe de DP e DD

Para cada DP, apresentar tipo, status, escopo, cobertura, suporte, resoluções, frequência, versão, limitações e data de verificação.

Para cada DD, apresentar rótulo da ação, papel funcional, URL, formato, protocolo/ferramenta, download, autenticação, condições, licença, atribuição, suporte a subconjunto e verificação.

DD é apresentada dentro do DP, não como card científico autônomo.

## 9. Regras de integridade da apresentação

Toda informação pública deve ser rastreável a um campo ou a uma classificação curada com evidência.

É proibido:

- inventar valores para completar fichas;
- inferir classe de acesso, licença, autoria ou status a partir de palavras-chave;
- usar resumo do DR como se fosse atributo de todos os DP;
- tratar API, viewer, documentação ou catálogo como dataset sem classificação explícita;
- apresentar um produto experimental como estável;
- apresentar uma família ou índice externo como inventário exaustivo;
- duplicar versão promovida e resumo legado;
- usar a data de verificação da Vitrine como atualização do provedor.

## 10. Critérios de aceite da implementação futura

- Todos os 59 DR, 18 DP e 33 DD mantêm seus identificadores e relações.
- Todas as 176 rotas continuam rastreáveis; as 143 rotas de recurso não são confundidas com as 33 DD.
- Cards e fichas não colapsam dimensões espaciais ou temporais.
- Status e escopo do DP são visíveis no detalhe.
- Versões promovidas aparecem uma única vez.
- CTA seleciona rota compatível com a ação documentada.
- Proveniência não resolvida não aparece como autoria/responsabilidade comprovada.
- Classificações públicas são curadas e validadas por ID estável.
- Valores ausentes e desconhecidos continuam explícitos.
- Nenhuma URL ou página pública existente é quebrada.
- Desktop, tablet, celular, teclado, leitor de tela e contraste são testados.

## 11. Fora do escopo desta versão

- Nova API ou backend.
- Integration Registry e harvesting.
- Mudança no schema físico do catálogo.
- Promoção automática de versões.
- Resolução automática de agentes institucionais.
- Criação de novos produtos sem evidência.
- Desenvolvimento de novas narrativas científicas.

Esses itens não são pré-requisitos para padronizar a camada pública atual.
