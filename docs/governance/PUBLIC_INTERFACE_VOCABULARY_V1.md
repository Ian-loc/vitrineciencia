# Vocabulário controlado da interface pública — v1

**Status:** baseline inicial para padronização do catálogo · **Data:** 3 de dezembro de 2026  
**Idioma público:** português do Brasil

## 1. Entidades e superfícies

| Termo público | Significado | Não confundir com |
|---|---|---|
| Catálogo científico | Conjunto das fontes e produtos descritos pela Vitrine | Uma tabela ou página intermediária |
| Fonte ou plataforma | Recurso externo descrito pela Vitrine | Registro DR ou produto DP |
| Registro da Vitrine | Identidade catalográfica persistente DR####; termo principalmente técnico | Produtor, plataforma ou dataset |
| Produto de dados | Oferta científica DP com identidade e conteúdo próprios | Arquivo, formato, endpoint, viewer ou distribuição |
| Forma de acesso | Caminho concreto para obter, consultar ou processar um produto | Produto científico |
| Distribuição | Entidade técnica DD######; preferir “forma de acesso” na interface | Fonte ou produto |
| Versão/coleção declarada | Texto descritivo do campo `version_or_collection`; pode ser uma edição, coleção, estado ou nota de atualização | Objeto de versão normalizado ou prova de versão atual. |
| Versão/coleção normalizada | Registro com ID próprio em `offering_versions.json`, ligado a um produto DP e com evidência | Texto livre sem entidade correspondente. |
| Proveniência | Declarações e relações de responsabilidade preservadas | Papel institucional resolvido automaticamente |

A presença de texto em `version_or_collection` não significa que exista um objeto formal em `offering_versions.json`. A interface deve preservar essa distinção e não fabricar IDs ou datas.

## 2. Cobertura e escala

| Rótulo preferido | Campo canônico | Definição |
|---|---|---|
| Cobertura geográfica | `geographic_coverage` | Extensão territorial geral. |
| Período coberto | `temporal_coverage` | Intervalo/edição a que os dados se referem. |
| Suporte espacial | `spatial_support` | Unidade ou objeto espacial representado/observado. |
| Resolução espacial | `spatial_resolution` | Granularidade espacial ou escala cartográfica. |
| Resolução temporal | `temporal_resolution` | Granularidade temporal da observação/produto. |
| Frequência de atualização | `update_frequency` | Política/periodicidade de atualização ou publicação. |

Não usar “Escala” como substituto de suporte, resolução espacial e resolução temporal. Não inferir resolução a partir de zoom, tamanho de tela ou grade de exportação sem evidência.

## 3. Responsabilidade e proveniência

| Rótulo | Quando usar |
|---|---|
| Responsabilidade declarada | Há declaração de responsabilidade, mas identidade/papel não foi resolvido individualmente. |
| Identidade oficial | O campo descreve a natureza/função oficial do recurso; não é declaração de responsabilidade. |
| Produtor | Somente quando o papel de produtor estiver identificado e sustentado por evidência. |
| Mantenedor | Somente quando a manutenção estiver identificada e sustentada. |
| Publicador/distribuidor | Somente quando o papel correspondente estiver identificado. |
| Proveniência informada | Rótulo neutro quando a declaração não permite especificar o papel. |

Não transformar cadeias institucionais em agentes ou papéis por inferência. O estado atual preserva 59 declarações com identidade e papel não resolvidos.

## 4. Tipos de produto

| Valor canônico | Rótulo público |
|---|---|
| `dataset` | Conjunto de dados |
| `dataset_series` | Série de conjuntos de dados |
| `catalog` | Catálogo |
| `federated_catalog` | Catálogo federado |
| `data_service` | Serviço de dados |
| `indicator_family` | Família de indicadores |
| `map_layer_collection` | Coleção de camadas cartográficas |
| `software_output` | Saída de software |

## 5. Natureza do produto

| Valor canônico | Rótulo público |
|---|---|
| `primário` | Dado primário |
| `derivado` | Dado derivado |
| `agregador` | Agregador |
| `serviço` | Serviço |
| `misto` | Misto |
| `desconhecido` | Não confirmado |

“Primário” não significa necessariamente “produtor original”. A atribuição de produtor é relação de proveniência separada.

## 6. Acesso e disponibilidade

| Conceito | Rótulo preferido | Regra |
|---|---|---|
| `free_download` | Download gratuito | Não equivale a licença aberta. |
| `programmatic_access` | Acesso programático | Capacidade automatizada; não significa que toda API seja aberta. |
| `authentication_required` | Exige conta ou credencial | “Parcial” permanece quando depende da rota/produto. |
| `access_conditions` | Condições de acesso | Não misturar classe controlada com nota operacional longa. |
| `format` | Formato | Formato concreto da distribuição, não tipo de produto. |
| `access_protocol` | Protocolo de acesso | HTTP(S), REST, OGC etc.; não é formato de arquivo. |
| `access_tool` | Ferramenta de acesso | Navegador, cliente, plataforma ou software, quando verificado. |

Disponibilidade: `sim` → Sim; `parcial` → Parcial; `não` → Não; `desconhecido` → Não confirmado; `não se aplica` → Não se aplica. Não converter vazio, desconhecido ou não documentado em “Não”.

## 7. Estado do produto

| Valor canônico | Rótulo público |
|---|---|
| `ativo` | Ativo |
| `experimental` | Experimental |
| `descontinuado` | Descontinuado |
| `arquivado` | Arquivado |
| `desconhecido` | Não confirmado |

## 8. Rótulos de navegação

- **Investigações**
- **Catálogo científico**
  - Fontes e plataformas
  - Produtos de dados
- **Sobre a Vitrine**
  - Sobre o acervo

A página de fontes continua como entrada direta do Catálogo científico; produtos de dados permanece acessível diretamente, sem clique intermediário obrigatório.
