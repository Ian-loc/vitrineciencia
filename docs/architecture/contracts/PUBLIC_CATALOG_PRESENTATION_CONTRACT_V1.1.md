# Contrato de apresentação pública do Catálogo Científico — v1.1

**Status:** contrato reconciliado para implementação; classificações continuam sujeitas à validação curatorial por registro  
**Data:** 4 de dezembro de 2026  
**Escopo:** Entrega 1 — reconciliação dos dados e contratos públicos; base para a reconstrução funcional  
**Preserva:** schema físico legado e separação DR → DP → DD. Esta versão registra a atualização curatorial dos CSVs canônicos, rotas e classificações auxiliares na branch de reconciliação; não altera o modelo relacional físico.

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

`product_distribution_roles.json` é uma classificação auxiliar curada, indexada exclusivamente pelo identificador estável `distribution_id` (`DD######`). Cada entrada contém o vínculo ao DP, o rótulo, o papel funcional, a classe A–E, a ação pública, a data de verificação, a referência de evidência e o estado da rota. O nome da distribuição é um rótulo, nunca uma chave. A identidade, URL, formato e condições continuam sob autoridade de `product_distributions.csv` e `access_routes.json`. A cobertura do mapa deve corresponder exatamente ao conjunto de DD canônicos.

Em caso de conflito, prevalece a autoridade canônica do campo. O renderizador não pode escolher silenciosamente uma fonte alternativa.

## 2.1. Reconciliação da baseline em 04/12/2026

A baseline candidata desta versão contém **64 DR, 25 DP, 43 DD e 199 rotas**: 156 rotas no nível do recurso e 43 distribuições. Ela preserva o núcleo histórico de 51 DR e a quarentena imutável de 135/843/876. As 13 fontes pós-core são auditadas individualmente em `data/post_core_access_audit.json`.

A promoção dos sete exemplos anteriormente exibidos na página de fontes foi feita como registros DP e DD associados às fontes corretas. Cinco fontes foram cadastradas para sustentar esses produtos; os relacionamentos são fiscalizados por identificadores, não por nomes.

A classificação de rota principal das 64 fontes é A=2, B=43, C=0, D=15 e E=4. As 43 distribuições possuem classificação funcional por DD: A=9, B=10, C=12, D=11 e E=1. Essas contagens descrevem papéis de acesso, não qualidade científica nem completude do acervo.

`DD000916` é documentação do painel SICAR e permanece na classe D; o PDF do dicionário não é um arquivo de microdados nem download do dataset. A classe D inclui visualização ou documentação. A classe E identifica acesso não confirmado, como a rota da base territorial IEDE-MG.

A política de prioridade territorial distingue origem da fonte e extensão geográfica. `covers_brazil=sim` significa que há cobertura espacial em território brasileiro, não que a fonte cubra todo o país. A abrangência efetiva continua descrita em `geographic_coverage`. Uma fonte brasileira de abrangência estadual pode ser P0 independentemente do valor controlado de `covers_brazil`; a prioridade não autoriza alterar esse metadado.

A auditoria de entidades e rotas desta baseline está registrada em `docs/audits/CATALOG_ENTITY_AUDIT_2026-12-04.csv` e `docs/audits/CATALOG_ACCESS_ROUTE_AUDIT_2026-12-04.csv`. Os snapshots de 03/12 permanecem preservados como evidência histórica.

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

### 3.1. Áreas científicas não são fenômenos nem tecnologias

`research_areas` usa um único vocabulário controlado para DR e DP, definido em `schema/product-catalog-v0.1.json`. Os valores canônicos são preservados nos registros; `schema/public-discovery-v0.1.json` mapeia esses valores para rótulos públicos mais amplos.

Áreas científicas, fenômenos/processos, tipos de informação e tecnologias/infraestruturas são dimensões distintas:
- área científica: domínio de pesquisa ao qual o recurso/produto contribui;
- fenômeno/processo: o que pode ser investigado e deve orientar a descoberta;
- tipo de informação: o que o dado efetivamente contém;
- tecnologia/infraestrutura: como o dado é produzido, processado, organizado ou acessado.

A classificação temática inferida por correspondência textual pode apoiar sugestões de navegação, mas não é uma atribuição curatorial validada. A autoridade final deve ser uma atribuição explícita, revisável e vinculada ao DR/DP. Tecnologias e infraestruturas não devem ser apresentadas como fenômenos.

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

### 5.4. Cobertura territorial e relação com o Brasil

- `covers_brazil` registra se existe cobertura espacial em território brasileiro; não significa cobertura nacional integral.
- `geographic_coverage` descreve o recorte efetivo: municipal, estadual, regional, nacional, global ou outro escopo documentado.
- Origem institucional brasileira, presença de dados no Brasil e extensão nacional da cobertura são dimensões distintas.
- A prioridade P0 é determinada pela origem institucional brasileira curada, mesmo quando `covers_brazil=não`. P1 continua exigindo `covers_brazil=sim`; P2 e P3 conservam suas restrições. Não se deve exigir cobertura nacional para reconhecer a origem brasileira.
- Não inferir a extensão territorial a partir de `covers_brazil` nem substituir a descrição geográfica pelo booleano.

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

| Classe | Significado operacional |
|---|---|
| A | Arquivo de dados para download direto |
| B | Página específica de dados com obtenção/exportação |
| C | Serviço, API ou catálogo programático |
| D | Visualizador ou documentação; não equivale a download |
| E | Acesso quebrado, restrito ou ainda não confirmado |

A classe e a ação são atribuídas a cada DD, nunca inferidas do nome. A seleção de rota deve priorizar A, B, C e D; E só pode aparecer com rótulo explícito de acesso em revisão.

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

- Todos os 64 DR, 25 DP e 43 DD da baseline reconciliada mantêm seus identificadores e relações.
- Todas as 199 rotas continuam rastreáveis; as 156 rotas de recurso não são confundidas com as 43 DD.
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
