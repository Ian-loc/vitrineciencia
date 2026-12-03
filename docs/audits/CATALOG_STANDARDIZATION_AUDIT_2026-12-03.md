# Auditoria inicial de padronização do Catálogo Científico

**Data:** 3 de dezembro de 2026  
**Estado:** inventário e integridade estrutural iniciais concluídos; revisão manual semântica/factual pendente.

## Escopo e método

Foram lidas diretamente as tabelas canônicas `data/data_resources.csv`, `data/data_products.csv`, `data/product_distributions.csv` e as autoridades JSON `access_routes.json`, `offering_versions.json` e `provenance_statements.json`.

A auditoria separa integridade de identificadores e relações, completude estrutural, advertências do lint descritivo, correspondência entre metadados e apresentação pública e questões que exigem julgamento editorial ou verificação externa.

**Limite:** esta rodada é um inventário estrutural e uma auditoria inicial da interface. Não certifica a atualidade, a exatidão externa ou a adequação científica de cada metadado individual.

## 1. Inventário e integridade

| Verificação | Resultado |
|---|---:|
| Registros DR | 59 |
| Produtos DP | 18 |
| Distribuições DD | 33 |
| Rotas v2 | 176 |
| Rotas direcionadas a recursos | 143 |
| Rotas direcionadas a ofertas | 33 |
| Registros com exatamente uma rota principal | 59/59 |
| Distribuições DD correspondentes a rotas v2 | 33/33 |
| Produtos ligados a DR existente | 18/18 |
| Distribuições ligadas a DP existente | 33/33 |
| Versões ligadas a DP existente | 6/6 |
| Declarações de proveniência ligadas a DR existente | 59/59 |
| IDs duplicados ou relações órfãs encontrados nesta verificação | 0 |

Os 18 produtos detalhados pertencem a 8 registros DR. Os outros 51 registros não têm DP detalhado associado no snapshot atual. Isso é uma característica do escopo de detalhamento, não evidência de inexistência de dados nas fontes.

Tipos de produto: 11 séries de conjuntos de dados, 3 conjuntos de dados, 2 serviços de dados, 1 catálogo e 1 catálogo federado. Estado: 17 ativos e 1 experimental. Natureza registrada: 13 derivados, 2 serviços, 2 agregadores e 1 primário.

## 2. Advertências descritivas

O lint existente `scripts/audit_descriptive_fields.py`, aplicado a `schema/descriptive-field-contract-v0.1.json`, aponta seis advertências, todas em `data_resources.csv.access_conditions`:

| Registro | Problema observado |
|---|---|
| DR0047 | Condição geral, credenciais e condições específicas de canais aparecem no mesmo campo. |
| DR0138 | Consulta/exportação, condições do repositório e estado da API aparecem juntos. |
| DR0139 | Consulta pública, termos de uso, redistribuição e autenticação da API aparecem juntos. |
| DR0140 | Disponibilidade, tamanho de arquivos, requisitos do Earth Engine e custos de transferência aparecem juntos. |
| DR0141 | Contratação, credencial, autorização por AOI/período e gratuidade aparecem juntos. |
| DR0142 | Consulta pública, ausência de exportação, restrição de redistribuição e uso comparativo aparecem juntos. |

Não dividir nem reescrever esses valores automaticamente. Separar, com evidência, condição classificável e nota explicativa, preservando rastreabilidade.

Não houve alerta do lint atual nos 18 produtos. Isso não significa que suporte espacial, resolução, cobertura temporal, frequência e versão estejam semanticamente harmonizados. As distribuições DD não são cobertas por esse lint.

## 3. Proveniência

Há 59 declarações de proveniência, uma por DR. Todas mantêm `agent_resolution_status` e `role_resolution_status` como `unresolved_legacy_statement`.

Consequência: não rotular indiscriminadamente a declaração como “produtor”, “mantenedor” ou “responsável técnico”. Usar “Responsabilidade declarada” ou “Proveniência informada” até que identidade e papel tenham sido resolvidos por curadoria.

## 4. Comparação entre metadados e interface

### Card de fonte

Implementado em `assets/app.js` e complementado por `assets/source-discovery-v2.js`. Apresenta nome, sigla, identidade oficial, descrição, áreas de pesquisa, responsabilidade informada, tipos de conteúdo, cobertura geográfica, formas de acesso e ligação para ficha DR.

**Achado:** o código usava “Responsável” tanto para `owner_or_manager` quanto, como fallback, para `official_identity`. Identidade oficial não é necessariamente atribuição de responsabilidade. A implementação desta rodada distingue “Responsabilidade informada” de “Identidade oficial”.

### Card de produto

Implementado em `assets/products.js`. Apresenta fonte associada, nome, família/tipo, descrição, temas, cobertura geográfica, cobertura temporal, suporte/resolução, acesso e alerta de limitação.

**Achado:** o campo visual “Escala?” combinava suporte espacial, resolução espacial e resolução temporal. São dimensões diferentes. A implementação passa a apresentá-las separadamente.

### Ficha DR

Gerada por `scripts/build_record_pages_v2.py` a partir do read model v2. Organiza visão geral, dados e produtos, acesso, usos/limitações e proveniência/referências.

**Achado:** “Responsáveis, licenças e referências” pode sugerir papéis já resolvidos. A implementação passa a usar “Proveniência, licenças e referências” e “Responsabilidade declarada”.

### Navegação

A navegação separava “Explorar dados” e “Dados detalhados”. A proposta agrupa as duas sob **Catálogo científico**, com **Fontes e plataformas** (`sources.html`) e **Produtos de dados** (`products.html`). Não criar página intermediária; preservar URLs atuais.

## 5. Decisões iniciadas

1. Distinguir responsabilidade declarada de produtor identificado.
2. Distinguir suporte espacial, resolução espacial e resolução temporal.
3. Apresentar fontes e produtos como níveis relacionados.
4. Tratar DD como formas de acesso, não como produtos científicos.
5. Não apresentar os 18 DP como totalidade de produtos existentes nas 59 fontes.
6. Preservar valores desconhecidos e limitações; não inferir respostas negativas.
7. Manter fichas DR como páginas de rastreabilidade e acesso.

## 6. Pendências da Fase 1

- revisão manual das 110 linhas da matriz, priorizando advertências e produtos usados em Lavras;
- comparar cada campo público com valor canônico e semântica do schema;
- verificar unidades, intervalos, suporte, resolução e frequência;
- auditar formato, protocolo, licença, autenticação e condições nas 33 distribuições;
- verificar rótulos e descrições nas fichas DR;
- decidir se campos que misturam classe e nota exigem normalização editorial ou evolução de schema;
- validar navegação e componentes em desktop, tablet e celular.

Nenhuma correção factual será feita apenas com base nesta auditoria estrutural. Mudanças nos dados exigem evidência rastreável e atualização coordenada dos validadores/documentação.
