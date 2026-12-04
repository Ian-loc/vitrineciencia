# Documentação da Vitrine Ciência

Este diretório reúne a documentação mantida do projeto. O índice separa estado corrente, arquitetura, operação, evidências históricas e materiais de referência.

## Onde encontrar

| Área | Conteúdo |
|---|---|
| project/ | Estado canônico, direção científica e estado do workflow |
| architecture/ | Arquitetura do repositório, novo site, dados e contratos; começar por SITE_ARCHITECTURE.md |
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

## Contratos atuais em reconciliação

- `architecture/contracts/VITRINE_CANONICAL_DATA_CONTRACT.md` — contrato DR/DP/DD e read model público.
- `architecture/contracts/ACCESS_ROUTES_V1.md` — autoridade estrutural das rotas.
- `architecture/contracts/PRODUCT_DISTRIBUTION_ROLE_CONTRACT_V2.md` — classificação funcional das distribuições por DD estável.
- `project/RECONCILIATION_DECISIONS_2026-12-04.md` — decisões e sequência das quatro entregas.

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
