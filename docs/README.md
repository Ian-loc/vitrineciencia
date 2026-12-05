# Documentação da Vitrine Ciência

Este diretório reúne a documentação mantida do projeto. O índice separa estado corrente, arquitetura, operação, evidências históricas e materiais de referência.

## Onde encontrar

| Área | Conteúdo |
|---|---|
| project/ | Estado canônico, direção científica e estado do workflow |
| architecture/ | Arquitetura do repositório, experiência da Vitrine, dados e contratos; começar por SITE_ARCHITECTURE.md e VITRINE_ECOSYSTEM_INFORMATION_ARCHITECTURE_2026-12-04.md |
| governance/ | Fronteira institucional, responsabilidades, modelo operacional e padrão editorial das investigações |
| operations/ | Procedimentos de desenvolvimento, QA, auditoria e publicação |
| policies/ | Políticas vigentes |
| decisions/ | Decisões técnicas e científicas registradas |
| milestones/ | Marcos concluídos, critérios de execução e estado |
| audits/ | Auditorias, evidências e relatórios datados |
| roadmap/ | Roadmaps e trilhas de implementação |
| legacy/ | Documentos e modelos substituídos, preservados para rastreabilidade |
| releases/ | Notas e registros de versões publicadas |
| drive/ | Índices e contratos de espelhamento documental |

## Arquitetura de informação da Vitrine Ciência

- [Arquitetura dos três habitats e percurso de aprendizagem (04/12/2026)](architecture/VITRINE_ECOSYSTEM_INFORMATION_ARCHITECTURE_2026-12-04.md).
- A landing page apresenta o propósito diante da policrise planetária e orienta a navegação entre Investigações, Catálogo científico e Soluções e adaptação.
- O padrão editorial das investigações prioriza fenômeno, explicação ecológica, impactos sobre a vida, evidências e decisões; detalhes de ferramentas permanecem complementares.

## Trabalho corrente — padronização do catálogo

- Auditoria factual: [relatório de 03/12/2026](audits/CATALOG_PUBLIC_PRESENTATION_AUDIT_2026-12-03.md).
- Matriz de entidades: [59 DR + 18 DP + 33 DD](audits/CATALOG_ENTITY_AUDIT_2026-12-03.csv).
- Matriz de rotas: [176 rotas](audits/CATALOG_ACCESS_ROUTE_AUDIT_2026-12-03.csv).
- Contrato: [apresentação pública](architecture/contracts/PUBLIC_CATALOG_PRESENTATION_CONTRACT_V1.md).
- Vocabulário: [vocabulário da interface](architecture/contracts/PUBLIC_INTERFACE_VOCABULARY_V1.json).
- Componentes: [modelo de cards e fichas](architecture/contracts/PUBLIC_CATALOG_CARD_AND_FICHE_MODEL_V1.md).
- Navegação: [proposta consolidada](architecture/PUBLIC_CATALOG_NAVIGATION_PROPOSAL_V1.md).

Os contratos e modelos são propostas de apresentação para validação curatorial e implementação posterior. Sua integração documental não altera o runtime ou os dados canônicos.

## Autoridade e precedência

1. main e os arquivos canônicos do repositório definem o estado material.
2. docs/project/PROJECT_STATE.md descreve o estado factual do projeto.
3. docs/project/WORKFLOW_STATUS.md descreve o marco e a sequência operacional.
4. Contratos em docs/architecture/, schemas em schema/ e autoridades em data/ definem estruturas.
5. Políticas e decisões explicam regras e justificativas.
6. Auditorias datadas, checkpoints e arquivos em docs/legacy/ são evidências históricas, não estado corrente.

Se dois documentos divergirem, prevalecem os arquivos canônicos e a documentação de estado atual. Um documento histórico não deve ser atualizado para parecer vigente; deve ser classificado como histórico e apontar para a autoridade atual.

## Regras editoriais

- Manter um único documento de estado corrente por assunto.
- Evitar duplicar metadados que já existem em data/ ou contratos em schema/.
- Dar datas explícitas a auditorias e snapshots.
- Usar nomes descritivos, estáveis e sem espaços.
- Atualizar links internos quando arquivos forem movidos.
- Não guardar logs transitórios ou notas de sessão como documentação permanente.
- Nas investigações públicas, priorizar fenômeno, mecanismos, evidências, resultados e limites; manter detalhes de scripts e execução fora da interface, conforme `governance/INVESTIGATION_EDITORIAL_STANDARD.md`.

Para preparar outra investigação, copie a ficha e a matriz do [roteiro editorial e visual](governance/INVESTIGATION_EDITORIAL_TEMPLATE.md). O piloto aplicado está nas quatro páginas de Lavras e no complemento de fontes.
