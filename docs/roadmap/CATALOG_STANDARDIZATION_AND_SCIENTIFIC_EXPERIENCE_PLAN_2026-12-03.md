# Plano integrado — padronização do catálogo e experiência científica

**Registro:** 3 de dezembro de 2026 · **Estado:** ativo — Fase 1 em andamento.

## Direção da experiência

A conexão entre fenômenos ambientais e pessoas deve aparecer **no primeiro momento da experiência**, e não ser postergada para uma seção final. Cada investigação começa contextualizando, conforme as evidências disponíveis: o fenômeno, os lugares e atividades humanas com os quais se relaciona, por que essa relação merece atenção e qual pergunta científica orienta a investigação.

A dimensão humana pode envolver impacto documentado, exposição potencial, serviço ecossistêmico, risco, benefício, dependência, uso territorial ou planejamento. Distinguir impactos demonstrados, hipóteses e perguntas em aberto. Não atribuir impacto, risco ou causalidade sem evidência.

## Sequência narrativa transversal

1. **Fenômeno e relevância para as pessoas** — situação real, contexto territorial e humano, importância e pergunta científica.
2. **Como funciona** — mecanismos físicos, ecológicos e socioambientais; escalas e fatores de controle.
3. **O que as evidências mostram** — variáveis, mapas, gráficos, resultados, interpretações, incertezas e limites.
4. **De onde vêm os dados** — fontes, produtos, versões, métodos, suportes, condições de acesso e rastreabilidade.

As quatro etapas são uma estrutura de compreensão, não uma obrigação de criar quatro páginas. Aprofundamento técnico e referências podem ser progressivos.

## PRIORIDADE 1 — Fase 1: Padronização do Catálogo Científico

**Primeiro trabalho efetivo.** Auditar e reorganizar o que já existe antes de ampliar a experiência narrativa.

Atividades:
1. Inventariar os 59 registros, 18 produtos e 33 distribuições.
2. Verificar relações entre registros, recursos, produtos, versões e rotas de acesso.
3. Comparar metadados canônicos com a apresentação em cards, fichas e páginas.
4. Identificar campos inconsistentes, redundantes, ausentes ou ambíguos.
5. Padronizar nomenclatura, unidades, descrições e apresentação das características científicas.
6. Definir a organização pública entre fontes e produtos.

Entregas:
- matriz de auditoria do catálogo;
- contrato de apresentação pública;
- vocabulário controlado da interface;
- modelos de card e ficha;
- proposta de navegação consolidada.

Critérios de conclusão:
- os 110 objetos canônicos (59 DR + 18 DP + 33 DD) aparecem no inventário;
- integridade das relações e correspondência das rotas verificadas;
- campos públicos têm significado e hierarquia definidos;
- ambiguidades e ausências são registradas, não preenchidas por inferência;
- correções de dados exigem evidência e rastreabilidade;
- build, validação, QA visual e smoke preservam URLs e IDs.

## PRIORIDADE 2 — Fase 2: Modelo editorial e experiência narrativa

- definir as quatro etapas narrativas, com relevância humana no primeiro bloco;
- definir limites de extensão e profundidade;
- estabelecer padrões de fotografia, gráficos, diagramas e mapas;
- especificar interações visuais com finalidade explicativa;
- definir como fontes e produtos utilizados serão apresentados e vinculados ao catálogo.

**Entrega:** template editorial reutilizável e protótipo de navegação.

## PRIORIDADE 3 — Fase 3: Aplicação piloto em Lavras

- reorganizar a abertura para relacionar padrões térmicos, ambientes cotidianos e relevância para as pessoas, sem afirmar exposição ou conforto térmico não medidos;
- condensar e ilustrar a explicação dos mecanismos;
- reorganizar resultados, interpretações e limitações;
- integrar as fichas Landsat/USGS e MapBiomas;
- implementar interações visuais pertinentes.

**Entrega:** primeira investigação integralmente alinhada ao padrão.

## PRIORIDADE 4 — Fase 4: Validação e publicação

- testar navegação e descoberta do catálogo;
- verificar links entre evidências e registros;
- auditar consistência científica;
- testar desktop, tablet e celular;
- verificar acessibilidade e desempenho;
- executar QA visual, funcional e smoke pós-deploy.

**Entrega:** experiência publicada e validada.

## Regras de escopo

- `main` e os dados canônicos permanecem como autoridade.
- Preservar IDs, URLs e relações existentes.
- Não reconstruir o catálogo nem criar ontologia paralela.
- Não alterar schema físico ou modelo público sem demonstrar necessidade.
- Não criar backend, banco ou API como parte destas fases.
- Manter arquitetura estática e read model v2.
- Não promover automaticamente candidatos, produtos ou fontes.
- Não converter ausência de informação em resposta negativa.
- Não inventar dados para preencher lacunas.

## Linha de base registrada em 03/12/2026

| Camada | Quantidade | Autoridade |
|---|---:|---|
| Registros DR | 59 | `data/data_resources.csv` |
| Produtos DP | 18 | `data/data_products.csv` |
| Distribuições DD | 33 | `data/product_distributions.csv` |
| Rotas de acesso v2 | 176 | `data/access_routes.json` |
| Versões/coleções promovidas | 6 | `data/offering_versions.json` |
| Declarações de proveniência | 59 | `data/provenance_statements.json` |

A auditoria inicial encontrou 143 rotas no nível dos recursos e 33 no nível das ofertas. Cada DR tem exatamente uma rota principal; as 33 distribuições DD correspondem a rotas v2. Os 18 produtos estão ligados a 8 DR; os outros 51 registros não têm produto detalhado associado no catálogo atual — isso não significa que não disponibilizem dados.

O lint descritivo existente apontou seis advertências em `access_conditions`, nos registros DR0047 e DR0138–DR0142. As 59 declarações de proveniência ainda têm identidade de agente e papel não resolvidos.

**Fase ativa:** Fase 1. A Fase 2 só começa após aprovação das entregas da Fase 1 e estabilização dos contratos de apresentação.
