# Vitrine Ciência — contrato de dados físico e modelo público

**Status:** contrato físico legado ativo; modelo público v2 implementado; v1 preservado para compatibilidade  
**Atualização:** 3 de dezembro de 2026

## 1. Escopo

Este documento define como interpretar o contrato físico `DR → DP → DD` no estado atual da Vitrine.

O contrato continua necessário para:

- preservar IDs;
- validar o catálogo vivo;
- reproduzir a release histórica;
- gerar o site;
- manter rastreabilidade entre o contrato físico e o read model público v2.

Ele **não é a ontologia final**.

## 2. Estado material atual

As tabelas canônicas são:

- `data/data_resources.csv`;
- `data/data_products.csv`;
- `data/product_distributions.csv`.

O catálogo vivo contém:

- 59 registros DR;
- 18 produtos detalhados DP;
- 33 distribuições DD.

O núcleo `DR0001–DR0051` permanece preservado. As entradas pós-core são `DR0136–DR0143`.

A expansão histórica `v1.0.0` com 135/843/876 permanece em quarentena e não define o runtime atual.

## 3. Interpretação dos IDs

`DR####` é identificador estável de **Registro da Vitrine**.

Não prova que o objeto externo seja:

- provedor;
- plataforma;
- dataset;
- catálogo;
- programa;
- serviço.

`DP######` identifica um produto detalhado no contrato físico atual.

`DD######` identifica uma distribuição/forma concreta de acesso associada ao produto.

IDs não são reciclados.

## 4. Modelos públicos v1 e v2

O v1 permanece publicado como camada de compatibilidade. O HTML público e os JSONs correntes são derivados do `public-record-v2`, com 59 páginas individuais e o mesmo read model como origem.

O renderer v2 consome as autoridades canônicas de rotas, versões e proveniência. As URLs públicas `/registros/dr####/` permanecem estáveis.

## 5. Separação registro–recurso no v2

O v2 materializa:

```
record
  └── describes → resource
```

`DR####` identifica o registro mantido pela Vitrine. Tipos como iniciativa, plataforma, catálogo, base ou rede pertencem ao recurso externo descrito, não ao identificador catalográfico.

## 6. Estrutura lógica materializada

O modelo público v2 já representa as seguintes entidades e relações:

- `record`;
- `resource`;
- `offering/product`;
- `version/collection`;
- `distribution`;
- `data_service`;
- `access_route`;
- `agent/provenance role`;
- `reference/evidence`;
- `curation`.

Nem toda entidade precisa virar tabela imediatamente.

## 7. Regras permanentes

- identidade e proveniência devem ser preservadas;
- propriedades específicas não devem ser promovidas indevidamente ao nível do recurso;
- formato, protocolo e ferramenta são conceitos distintos;
- API/serviço não é dataset por padrão;
- viewer e documentação não comprovam distribuição;
- desconhecido não significa não;
- licença deve ser registrada no nível mais específico verificado;
- produto não é sinônimo de arquivo;
- versão deve ser distinguida quando afeta citação ou reprodutibilidade;
- CI comprova conformidade estrutural, não verdade externa.

## 8. Rotas de acesso

As rotas são representadas explicitamente em `data/access_routes.json`, sob `schema/access-routes-v1.json`.

Cada objeto registra, conforme aplicável:

- alvo;
- tipo;
- URL;
- protocolo;
- formato;
- autenticação;
- condição de acesso;
- licença;
- data de verificação;
- estado operacional.

A classificação A–E é uma avaliação de acesso e não deve ser confundida com o tipo da rota.

Durante a transição, `homepage_url`, `data_access_url` e as tabelas DD permanecem sincronizados e são usados por QA de compatibilidade. O read model v2, porém, consome `data/access_routes.json` diretamente.

Referências científicas e fontes de verificação são excluídas dessa autoridade e representadas em `references`.

## 9. Relação com API/federação

O contrato público futuro deve ser independente do mecanismo de ingestão.

Hoje:

`CSV/auditoria → read model → HTML/JSON`

Futuramente:

`API externa → staging → normalização → curadoria → read model → HTML/JSON/API`

A API da Vitrine não está implementada em produção.

## 10. Gate de ativação do v2 — concluído

O v2 está ativo no renderer HTML e nos JSONs públicos. Os critérios de separação record/resource, preservação de IDs e URLs, rotas explícitas, versões curadas, proveniência conservadora e geração HTML/JSON do mesmo read model estão materializados e protegidos por validadores.

A evolução para Integration Registry e API/federação permanece futura e fora do escopo desta entrega de padronização do catálogo.
## 11. Release histórica

A release `v1.0.0`, sua tag, DOI e depósito permanecem imutáveis e reproduzíveis. A transição do modelo corrente não altera retrospectivamente essa release.

Referências:

- `docs/legacy/docs/legacy/CODEBOOK.md`;
- `docs/project/PROJECT_STATE.md`;
- `docs/architecture/contracts/PUBLIC_RECORD_PAGES_V1.md`;
- `docs/architecture/web/WEB_API_EVOLUTION_PLAN.md`.
