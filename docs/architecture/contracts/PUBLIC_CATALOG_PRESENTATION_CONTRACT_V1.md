# Contrato de apresentação pública do Catálogo Científico — v1

**Status:** baseline editorial inicial, em implementação · **Data:** 3 de dezembro de 2026  
**Autoridades:** `data/data_resources.csv`, `data/data_products.csv`, `data/product_distributions.csv`, `data/access_routes.json`, `data/offering_versions.json`, `data/provenance_statements.json`  
**Read model público:** `schema/public-record-v2.json`

## 1. Finalidade

Definir como dados canônicos são apresentados em cards, fichas e navegação, sem alterar identidades nem duplicar o catálogo. Este contrato não é nova fonte de dados; define campos, rótulos e superfícies.

**Localização:** a interface usa português do Brasil. Valores descritivos em inglês podem receber tradução/capitalização apenas na camada de apresentação; nomes oficiais de fontes, produtos, versões, formatos e protocolos permanecem como definidos pelos provedores. O CSV/JSON canônico não é sobrescrito pela tradução.

## 2. Hierarquia pública

1. **Fontes e plataformas** — descoberta de recursos descritos pela Vitrine, com busca, temas, cobertura e formas de acesso. Rota preservada: `sources.html`.
2. **Produtos de dados** — exploração e comparação de produtos com caracterização específica de conteúdo, cobertura, suporte, resolução, período, versão e acesso. Rota preservada: `products.html`.

Produtos são um subconjunto detalhado do catálogo. Não apresentar a contagem DP como totalidade de produtos existentes em todas as fontes.

No modelo público, `DR####` identifica um Registro da Vitrine; `resource` é o recurso externo descrito; `DP######` identifica uma oferta/produto; `DD######` identifica uma distribuição/forma concreta de acesso, representada como rota dirigida à oferta no v2.

## 3. Navegação consolidada

- **Investigações**
- **Catálogo científico**
  - Fontes e plataformas — `sources.html`
  - Produtos de dados — `products.html`
- **Sobre a Vitrine**
  - Sobre o acervo

A entrada principal abre diretamente a superfície de fontes. Produtos de dados permanece como subentrada direta, sem página intermediária. URLs atuais não mudam.

## 4. Card de fonte/plataforma

**Finalidade:** ajudar o visitante a decidir se uma fonte merece ser explorada e encaminhá-lo à ficha completa.

| Campo | Autoridade | Regra |
|---|---|---|
| Nome e sigla | `resource_name`, `acronym` | Preservar identidade; não substituir por nome de produto. |
| Identidade oficial | `official_identity` | Descrever natureza/função da fonte. |
| Descrição | `description` | Síntese factual curta. |
| Temas | `research_areas` | Vocabulário público controlado. |
| Responsabilidade informada | `owner_or_manager` / proveniência | Não rotular como produtor/mantenedor sem papel resolvido. Se só houver identidade oficial, não rotular como responsabilidade. |
| O que oferece | `data_product_types` | Tipos de conteúdo, não lista de produtos DP. |
| Cobertura geográfica | `geographic_coverage` | Não misturar resolução espacial. |
| Formas de acesso | rotas v2 | Mostrar ações verificadas. |
| Ação principal | URL persistente DR | “Ver ficha da fonte”. |

Período, resolução, licença, limitações, documentação e detalhes de produtos ficam na ficha quando disponíveis.

## 5. Card de produto

**Finalidade:** permitir triagem e comparação sem confundir dimensões científicas.

| Campo | Autoridade | Regra |
|---|---|---|
| Fonte associada | `resource_id` + fonte | Link para ficha DR. |
| Nome do produto | `product_name` | Identidade do produto, não do arquivo/serviço. |
| Família/tipo | `product_family`, `product_kind` | Distinguir conjunto, série, catálogo e serviço. |
| Natureza do produto | `primary_or_derived` | Exibir como natureza (primário, derivado, agregador, serviço etc.), não como “origem”. |
| Escopo do catálogo | `enumeration_scope` | Distinguir portfólio enumerado, detalhamento por família, índice externo e amostra representativa incompleta. |
| Descrição | `product_description` | Descrever conteúdo científico. |
| Temas | `research_areas` | Termos para descoberta. |
| Cobertura geográfica | `geographic_coverage` | Onde cobre. |
| Período coberto | `temporal_coverage` | Quando os dados se referem. |
| Suporte espacial ou estrutura do produto | `spatial_support` | Em datasets, unidade/objeto espacial representado; em catálogos/serviços, rotular como estrutura do catálogo/serviço quando o valor descrever a organização do produto, não a unidade observada. |
| Resolução espacial | `spatial_resolution` | Granularidade/escala; não inferir pelo zoom. |
| Resolução temporal | `temporal_resolution` | Granularidade temporal. |
| Acesso | distribuições/rotas | Rotas e condições verificadas. |
| Versão/coleção declarada (quando útil para triagem) | `version_or_collection` | Preservar o texto canônico; não apresentar como versão formalmente normalizada se não houver objeto em `offering_versions.json`. |
| Limitação crítica | `limitations` | Exibir quando altera uso/interpretação. |

**Regra:** suporte espacial, resolução espacial, cobertura temporal, resolução temporal e frequência de atualização são dimensões diferentes. Não as comprimir em “escala”. A expressão textual `version_or_collection` não equivale, por si só, a uma entidade de versão; quando houver registro correspondente em `offering_versions.json`, a ficha pode expor seu identificador e evidência.

## 6. Ficha do registro DR

A página individual permanece a superfície completa de compreensão, acesso e rastreabilidade:

1. **Visão geral** — identidade do recurso, tipo, escopo, cobertura e temas.
2. **Dados e produtos disponíveis** — resumo do conteúdo e ofertas DP efetivamente catalogadas.
3. **Como acessar** — rotas, condições, formatos e protocolos.
4. **Usos e limitações** — usos documentados e cautelas.
5. **Proveniência, licenças e referências** — responsabilidade declarada, agentes quando resolvidos, fontes dos dados, licença e referências.
6. **Verificação da ficha** — metadados de curadoria em bloco discreto.

Não criar páginas para cada arquivo, endpoint, formato, asset, cena ou versão por padrão.

## 7. Interações e critérios de aceite

Busca por nome/sigla/tema; filtros facetados (incluindo natureza do produto, formato/representação e licença/termos de uso); expansão progressiva; comparação de dois ou três produtos; links para fichas e rotas verificadas; navegação responsiva, teclado e leitor de tela.

Não criar chamadas a provedores externos obrigatórias para renderizar cards/fichas. O catálogo estático continua funcional sem API externa.

Aceite: rótulos semanticamente corretos; card e ficha coerentes com dado canônico; produto não confundido com distribuição/arquivo/serviço; dimensões espaciais e temporais separadas; responsabilidade não resolvida não promovida a agente; IDs/URLs preservados; filtros, comparador, build, QA e smoke aprovados.
