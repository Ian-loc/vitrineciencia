# Vitrine Ciência — contrato canônico de dados e apresentação pública

**Status:** contrato físico DR → DP → DD ativo; read model público v2 ativo; access-routes-v1 canônico; registro funcional de distribuições v2 em reconciliação.  
**Atualização:** 4 de dezembro de 2026.

## 1. Escopo e autoridades

Este documento define a interpretação dos registros físicos, do read model público e das rotas de acesso. Não constitui a ontologia científica final do projeto.

Autoridades:
- `data/data_resources.csv`: registros DR e atributos do recurso catalogado;
- `data/data_products.csv`: produtos/ofertas DP;
- `data/product_distributions.csv`: distribuições DD;
- `data/access_routes.json`: rotas estruturais de acesso;
- `data/product_distribution_roles.json`: classificação funcional de cada DD;
- `data/brazil_scope_priorities.json`: prioridade territorial das fontes;
- `data/post_core_access_audit.json` e `data/static_core_51_access_audit.json`: avaliação A–E das rotas principais de recurso;
- `data/provenance_statements.json`: declarações de responsabilidade/proveniência;
- `data/offering_versions.json`: versões e coleções explicitamente promovidas;
- schemas em `schema/` e validadores em `scripts/`.

## 2. Baselines e preservação

A produção em `main`, antes da integração, permanece em 59 DR, 18 DP e 33 DD.

A baseline candidata desta reconciliação contém:
- 64 DR;
- 25 DP;
- 43 DD;
- 156 rotas no nível do recurso e 43 rotas de distribuição, totalizando 199.

O núcleo `DR0001–DR0051` permanece preservado. A linha candidata contém 13 registros pós-core, `DR0136–DR0148`. A expansão histórica `v1.0.0` (135/843/876) permanece integralmente em quarentena e não define o catálogo vivo.

## 3. Identidade e granularidade

- `DR####`: Registro da Vitrine, identidade pública persistente que descreve um recurso externo. Não prova que o recurso seja uma instituição, plataforma, dataset ou serviço.
- `DP######`: produto/oferta científica descrita individualmente e vinculada a um DR.
- `DD######`: distribuição ou forma concreta de disponibilização vinculada a um DP.

Os identificadores são estáveis e não recicláveis. Uma distribuição, arquivo, cena, asset, formato ou endpoint não gera automaticamente um novo produto ou registro.

## 4. Read model público

O `schema/public-record-v2.json` separa:
- `record`: unidade pública e identidade DR;
- `resource`: recurso externo descrito;
- `offerings`: produtos DP;
- `access_routes`: rotas estruturais;
- `versions`, `provenance`, `references` e `curation`: dimensões próprias.

O v1 permanece temporariamente disponível para compatibilidade. HTML e JSON públicos são gerados a partir das autoridades canônicas; não devem reconstruir ou inferir relações independentes.

## 5. Semântica de cobertura territorial

`covers_brazil` é um indicador de presença de cobertura de dados em território brasileiro. **Não significa cobertura nacional integral.** Uma fonte ou produto com dados restritos a Minas Gerais, por exemplo, pode e deve ser marcado `sim`.

- `sim`: existe cobertura confirmada em alguma parte do território brasileiro, inclusive estadual ou municipal;
- `parcial`: cobertura brasileira parcial, descontínua ou condicionada, conforme a evidência;
- `não`: não há cobertura de dados no Brasil;
- `não se aplica`: o campo não é aplicável ao objeto.

`geographic_coverage` descreve a abrangência efetiva. Origem institucional (`source_origin`) e cobertura territorial são dimensões distintas. A prioridade P0/P1/P2/P3 é curatorial e não mede qualidade científica.

## 6. Rotas e papéis funcionais

`access_routes.json` é a autoridade para identidade, alvo, URL, protocolo, formato, condições, status e papéis estruturais. Uma rota de offering usa `route_type=distribution` porque aponta para uma distribuição DD.

A classificação funcional da distribuição é separada e mantida em `product_distribution_roles.json`, indexada exclusivamente pelo `distribution_id` (DD######). O nome textual da distribuição não é chave e não pode ser usado para resolver papéis.

Classes funcionais:
- A: download direto;
- B: página específica com mecanismo explícito de obtenção/exportação;
- C: serviço/API com consulta ou extração programática;
- D: visualizador, catálogo, metadados, documentação ou software;
- E: acesso informado, mas ainda não confirmado.

A–C indicam acesso a dados confirmado; D não deve ser apresentado como download ou extração; E deve permanecer sinalizado como não confirmado. `free_download` não transforma documentação em distribuição de dados. O contrato detalhado está em `PRODUCT_DISTRIBUTION_ROLE_CONTRACT_V2.md`.

## 7. Regras permanentes

- API/serviço não é dataset por padrão.
- Viewer, catálogo genérico e documentação não são equivalentes a distribuição de dados.
- Produto não é sinônimo de arquivo.
- Formato, protocolo, ferramenta e suporte são conceitos distintos.
- Desconhecido não significa não.
- Não inferir classificação científica exclusivamente por palavras-chave ou domínio de URL.
- Proveniência institucional não deve atribuir automaticamente os papéis de produtor, mantenedor e distribuidor.
- Versão/coleção só é promovida quando relevante para citação, comparação ou reprodutibilidade.
- CI comprova consistência estrutural e semântica declarada, não a verdade externa de um link.

## 8. Pipeline e API futura

Fluxo atual:

`CSV + JSON curados → validação → read model v2 → HTML/JSON estáticos`

Fluxo futuro, ainda não implementado em produção:

`API externa → staging → normalização → evidência → curadoria → read model → HTML/JSON/API`

O Integration Registry e o harvesting automático não fazem parte desta entrega. A API futura deve consumir o mesmo contrato canônico, sem duplicar a autoridade de rotas ou inferir papéis.

## 9. Release histórica

A release `v1.0.0`, sua tag, DOI e depósito permanecem imutáveis e reproduzíveis. Nenhuma reconciliação do catálogo vivo altera retrospectivamente essa release.
