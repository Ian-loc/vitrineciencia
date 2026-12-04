# Política de seleção e cobertura — Vitrine Ciência

**Status:** vigente  
**Atualização:** 4 de dezembro de 2026

## 1. Escopo

A Vitrine prioriza dados ecológicos, ambientais e socioecológicos relevantes ao Brasil, além de informação territorial/contextual necessária à interpretação.

Origem brasileira ou internacional não é uma nota de qualidade.

## 2. Estado do catálogo

A produção em main permanece com 59 registros até a integração da reconciliação. A baseline candidata desta branch contém 64 registros, 25 produtos e 43 distribuições.

O núcleo histórico `DR0001–DR0051` permanece preservado. A produção anterior contém oito entradas pós-core (`DR0136–DR0143`); a baseline candidata acrescenta DR0144–DR0148 e passa a conter 13 entradas pós-core (`DR0136–DR0148`), por decisões curatoriais explícitas.

A expansão histórica 135/843/876 permanece em quarentena.

Isso significa que “sem nova ingestão” não deve ser lido como proibição absoluta de qualquer adição pontual. A regra vigente é:

> **A expansão de novas fontes, produtos e distribuições está pausada como processo automático ou em lote e só pode ser retomada por instrução humana explícita. Adições pontuais podem ser aprovadas por decisão curatorial documentada.**

Portanto, a expansão continua controlada e explícita, sem reabrir a ingestão indiscriminada.

## 3. Critério para nova entrada

Um novo registro de alto nível só deve ser criado quando existir um recurso catalogável materialmente distinto e útil para descoberta.

Antes de criar um DR, determinar:

- identidade real do recurso;
- tipo do recurso;
- provedor e papéis institucionais;
- relevância territorial;
- dados/produtos que oferece;
- acesso real disponível;
- licença/condições conhecidas;
- evidência oficial;
- risco de duplicação com registro existente.

Não criar novo DR apenas por:

- novo arquivo;
- novo formato;
- novo endpoint;
- nova página de documentação;
- camada do mesmo produto;
- asset STAC;
- cena;
- pluma;
- download alternativo.

## 4. Granularidade científica

Uma distinção justifica nova entidade subordinada quando muda de forma material:

- significado científico;
- variável/fenômeno;
- método;
- população/unidade observada;
- cobertura;
- versão citável;
- licença;
- interpretação;
- reprodutibilidade.

Diferenças apenas de entrega pertencem normalmente à distribuição ou rota de acesso.

## 5. Prioridade territorial

A classificação corrente usa:

- **P0** — fonte brasileira;
- **P1** — cobertura sistemática do Brasil;
- **P2** — cobertura parcial ou indireta;
- **P3** — referência comparativa.

Baseline candidata: P0=23, P1=25, P2=14, P3=2. A produção anterior em main permanece em P0=18 até a integração.

A classificação territorial orienta descoberta e prioridade de curadoria; não mede qualidade científica.

### Semântica de `covers_brazil`

`covers_brazil=sim` significa que existe cobertura de dados em alguma parte do território brasileiro, inclusive estadual ou municipal. Não significa cobertura nacional integral. `geographic_coverage` descreve a abrangência efetiva; origem institucional e cobertura geográfica são dimensões distintas. Assim, registros de dados limitados a Minas Gerais devem ser marcados `sim`, não `não`.

## 6. Acesso

Distinguir sempre:

- download direto (A);
- página específica com obtenção/exportação explícita (B);
- serviço/API de dados (C);
- visualizador, catálogo genérico, metadados, documentação ou software (D);
- acesso informado, mas não confirmado (E).

A classificação funcional de cada DD é indexada por `distribution_id` em `data/product_distribution_roles.json`; não usar o nome textual como chave. Catálogo genérico e documentação não são downloads de dados.

Distinguir também:

- download direto;
- página específica de dados;
- serviço/API;
- catálogo;
- visualizador;
- documentação;
- acesso restrito;
- acesso não confirmado.

HTTP 200 não comprova acesso a dados.

Uma rota principal pode ser D mesmo quando existe API secundária.

## 7. Produtos e versões

Produtos não devem ser enumerados apenas para aumentar cobertura.

Priorizar produtos/famílias que ajudam a responder:

- o que o recurso oferece;
- que fenômeno representa;
- onde e quando se aplica;
- em que escala/resolução;
- qual versão deve ser citada;
- como acessar.

Versões devem ser estruturadas quando forem necessárias à comparação e reprodutibilidade, mas não recebem página pública automaticamente.

## 8. Quarentena

Resultados provenientes de:

- expansão histórica;
- harvesting;
- conectores;
- importações em lote;
- fontes com evidência incompleta;

não entram diretamente na superfície pública.

O caminho é:

`candidate/raw → evidence → normalization → classification → QA/curation → accept or quarantine`.

## 9. Federação e seleção

A futura federação não altera o critério científico de entrada.

Uma API pode descobrir centenas de objetos; somente os objetos relevantes e adequadamente classificados entram no catálogo público.

O Integration Registry registra capacidade técnica; ele não é uma lista automática de conteúdo publicado.

## 10. Revisão e remoção

Um registro pode ser corrigido, dividido, fundido, descontinuado ou mantido como histórico quando houver evidência para isso.

IDs não devem ser reciclados.

Mudanças devem preservar rastreabilidade e, quando possível, redirecionamento ou relação explícita entre estados.

Estado factual: `docs/project/PROJECT_STATE.md`.  
Execução: `docs/project/WORKFLOW_STATUS.md`.  
Plano de evolução: `docs/architecture/web/WEB_API_EVOLUTION_PLAN.md`.
