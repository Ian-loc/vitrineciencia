# Reconciliação da Vitrine Ciência — decisões de 04/12/2026

## 1. Objetivo

Convergir os caminhos paralelos de desenvolvimento em uma linha única, com direção científica, semântica, funcional e visual explícita. A reconciliação é seletiva: nenhum PR ou branch anterior é considerado correto por precedência temporal ou por estar mais próximo de main.

## 2. Autoridade e preservação

- `main` permanece a autoridade do site publicado e não é alterada diretamente.
- A branch única de integração é `reconcile/catalog-contracts-2026-12-04`.
- `feat/source-product-discovery-restructure-2026-12-03` fornece a promoção dos sete produtos, cinco fontes e dez distribuições.
- PR #305 fornece componentes semânticos, contrato de apresentação e padrão editorial.
- PR #306 fornece contratos, matrizes de auditoria e proposta de navegação.
- PR #267 e a documentação de setembro preservam a política histórica de núcleo 51 e quarentena.
- A expansão 135/843/876 continua preservada em quarentena.

Não fazer merge integral das branches doadoras. A integração será composta por contribuições selecionadas e testadas.

## 3. Baselines

Produção main antes da reconciliação: 59 DR, 18 DP, 33 DD.

Baseline candidata: 64 DR, 25 DP, 43 DD, 156 rotas de recurso e 43 rotas de distribuição (199 rotas totais). São 51 DR do núcleo e 13 pós-core (DR0136–DR0148). Quatorze fontes possuem pelo menos um produto detalhado associado.

## 4. Decisões de dados e contratos

1. `covers_brazil` representa presença de cobertura em qualquer parte do território brasileiro, inclusive estadual/municipal; não representa cobertura nacional. A abrangência específica permanece em `geographic_coverage`.
2. `access_routes.json` é a autoridade estrutural das rotas. `route_type=distribution` significa relação com DD, não download confirmado.
3. `product_distribution_roles.json` é autoridade funcional complementar, indexada por `distribution_id` (DD######), nunca por nome textual.
4. A–C indicam download, página específica com obtenção explícita ou serviço programático; D indica visualizador, catálogo genérico, metadados/documentação/software; E indica acesso não confirmado.
5. Catálogos genéricos DD000012/13 são D. A página MapBiomas de estatísticas DD000910 é D enquanto exportação não for comprovada. DD000916 é documentação SICAR D. DD000911 IEDE permanece E.
6. Proveniência, versões e acesso são autoridades separadas. Campos desconhecidos permanecem desconhecidos; não completar lacunas por inferência.
7. A expansão dos sete exemplos é uma promoção curatorial específica, não autorização para ingestão automática em lote.

## 5. Sequência das quatro entregas

| Ordem | Entrega | Critério para avançar |
|---|---|---|
| 1 | Reconciliação de contratos e dados | Catálogo, schemas, papéis DD, cobertura, proveniência e rotas coerentes; CI verde |
| 2 | Harmonização da interface e do catálogo | Navegação, fontes/produtos, filtros, cards, comparação e ações de acesso validados |
| 3 | Reconstrução da narrativa científica | Fenômeno, relevância humana, mecanismos, evidências, resultados e limites revisados |
| 4 | QA e publicação | Acessibilidade, responsividade, QA visual, smoke pós-deploy e documentação final aprovados |

Não iniciar uma entrega antes do gate da anterior. Manter uma única branch e commits separados por etapa. A publicação ocorre somente após a Entrega 4.

## 6. Estado inicial desta linha

Em 04/12, os arquivos de dados e contratos da Entrega 1 foram materializados na branch de reconciliação. A validação completa por GitHub Actions ainda é necessária. Até a aprovação, a Entrega 1 permanece pendente de gate e as Entregas 2–4 não foram iniciadas.
