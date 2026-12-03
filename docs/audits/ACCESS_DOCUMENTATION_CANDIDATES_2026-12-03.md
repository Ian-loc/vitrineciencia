# Candidatos a documentação técnica de acesso — Catálogo Científico

**Data da revisão:** 3 de dezembro de 2026  
**Escopo:** 18 registros DR sem `access_documentation_url` no snapshot canônico.  
**Estado:** triagem externa inicial; nenhum candidato foi promovido ao CSV canônico nesta rodada.

## 1. Regra de curadoria

O campo `access_documentation_url` deve apontar para documentação técnica do acesso — API, protocolo, autenticação, credenciais, fluxo de solicitação ou instruções técnicas de obtenção. Não preencher com:
- página institucional ou homepage (`homepage_url`);
- página de busca, catálogo, viewer ou download (`data_access_url`);
- página de metodologia científica quando não explica o acesso;
- documentação de produto ou versão que não cobre o recurso descrito;
- página de terceiro como se fosse documentação oficial do provedor.

A existência de uma página útil não autoriza a promoção automática. A URL precisa ser conferida no contexto do registro, o escopo documentado deve corresponder ao recurso e a rota correspondente precisa ser criada em `data/access_routes.json`. O CSV, as rotas, o read model, a ficha HTML e a matriz devem ser atualizados em conjunto.

## 2. Candidatos oficiais com correspondência técnica plausível

| DR | Recurso | URL candidata | Tipo de documentação | Evidência e ressalva | Decisão nesta rodada |
|---|---|---|---|---|---|
| DR0005 | CEMADEN — serviços de dados | https://sws.cemaden.gov.br/PED/api/ui/ | Referência de API (Swagger UI) | Interface oficial de documentação da API PED. A página não expõe texto legível no navegador automatizado; confirmar se cobre a rota de acesso descrita no DR. | Candidato forte; não promovido |
| DR0018 | INMET — dados meteorológicos | https://portal.inmet.gov.br/noticias/saiba-como-acessar-os-dados-meteorologicos-disponiveis-no-site-do-inmet | Guia oficial de acesso | O INMET descreve acesso ao BDMEP, mapa de estações e tabelas, e informa observações sobre UTC, valores ausentes e dados brutos. Publicado em 2024; confirmar se os passos permanecem atuais. | Candidato forte; não promovido |
| DR0039 | GBIF Integrated Publishing Toolkit (IPT) | https://ipt.gbif.org/manual/en/ipt/latest/ | Manual técnico do software | Manual oficial; a página de releases indica versão estável 3.3.8 em novembro de 2026. Adequado ao recurso IPT, mas verificar se o DR descreve o software ou também o serviço hospedado. | Candidato forte; não promovido |
| DR0040 | TRY Plant Trait Database | https://www.try-db.org/TryWeb/Prop0.php | Fluxo de solicitação e acesso | A página explica solicitação de dados, registro, diretrizes de propriedade intelectual, acesso público/restrito e entrega. A TRY anunciou a versão 7 em setembro de 2026; a página de solicitação foi modificada em novembro de 2025. Não usar o PDF de formato legado como documentação da versão 7 sem conferência. | Candidato forte; não promovido |
| DR0043 | FLUXNET | https://fluxnet.org/data/data-policy/ | Política de acesso e uso | Explica política CC BY, política Tier Two e a declaração de uso solicitada no formulário de download. É documentação de condições de acesso/uso, não manual técnico de API. | Candidato plausível; confirmar escopo do campo |
| DR0049 | DEIMS-SDR | https://deims.org/docs/export.html | Documentação de extração/API | A documentação oficial descreve a REST API, respostas JSON/CSV e exemplos de endpoints. Correspondência direta com acesso programático. | Candidato forte; não promovido |
| DR0136 | REDEMET | https://ajuda.decea.mil.br/assuntos/redemet | Central de ajuda e tutoriais | Central oficial do DECEA com política de uso e tutoriais de consulta, produtos meteorológicos e API-REDEMET; conteúdo atualizado em outubro/novembro de 2026. | Candidato forte; não promovido |

## 3. Candidatos com escopo limitado ou evidência insuficiente

| DR | Recurso | URL candidata | Limite identificado | Decisão |
|---|---|---|---|---|
| DR0004 | SIRENE | https://www.gov.br/mcti/pt-br/acompanhe-o-mcti/sirene/dados-e-ferramentas/Manual_dados_espaciais_UF.pdf | Manual específico de dados espaciais por Unidade Federativa; não cobre necessariamente o acesso geral ao SIRENE. | Manter como candidato de escopo específico |
| DR0014 | SiBBr | https://ppbio.inpa.gov.br/SiBBr_Guia | Guia produzido pelo PPBio/INPA, não pela equipe mantenedora do SiBBr; útil como tutorial, mas não deve ser rotulado como documentação oficial do provedor. | Não promover sem confirmação |
| DR0022 | WorldClim | https://www.worldclim.org/data/v1.4/formats.html | Documentação de formatos da versão 1.4; não representa necessariamente versões atuais e produtos diferentes. | Não promover como documentação geral |
| DR0041 | BIEN | https://bien.nceas.ucsb.edu/bien/methods-and-workflow/ | Documenta métodos e fluxo de processamento, não o acesso em si; a página Data & Access é uma superfície de acesso separada. | Manter como documentação metodológica, não de acesso |
| DR0046 | EDGAR | https://edgar.jrc.ec.europa.eu/methodology | Página de metodologia de cálculo e distribuição espacial, não instruções técnicas de acesso. | Manter como documentação metodológica, não de acesso |
| DR0051 | COSMOS-Europe | https://ddp.tereno.net/ddp/dispatch?metadata.detail.view.id=519e0691-7eb3-4351-aff5-c0a0335933ab | Registro do dataset no TEODOOR informa condições de acesso; a documentação científica consultada descreve acesso por token, mas a evidência localizada é de 2021–2022. Confirmar disponibilidade e procedimento atuais. | Não promover sem revalidação |

## 4. Sem documentação técnica separada localizada nesta busca

| DR | Recurso | Resultado da busca |
|---|---|---|
| DR0001 | Clima Gerais | Encontrada página institucional/portal; não foi localizado manual técnico de acesso. |
| DR0007 | UrbVerde | Encontrada plataforma e materiais educativos; não foi localizado manual técnico de acesso à plataforma/API. |
| DR0023 | CHELSA | Encontrado catálogo atual de datasets e versões; não foi localizada documentação separada de protocolo/autenticação. |
| DR0035 | Climate Data Guide | A própria plataforma é um guia de dados; não foi localizada documentação técnica de acesso distinta da superfície principal. |
| DR0045 | Global Carbon Atlas | Encontrada descrição das ferramentas de exploração/download; não foi localizada documentação técnica separada de acesso. |

## 5. Próxima ação recomendada

1. Revisar os sete candidatos fortes/plausíveis com a definição de `access_documentation_url` e as rotas atuais de cada DR.
2. Para cada URL aprovada, criar rota `access_documentation` correspondente em `data/access_routes.json`, atualizar o campo canônico e regenerar as fichas.
3. Manter candidatos de escopo limitado em documentação de auditoria até que o escopo seja confirmado.
4. Não preencher os demais 11 registros com homepage ou data_access_url apenas para eliminar campos vazios.

**Resultado:** esta triagem reduz a lacuna documental de “18 campos vazios” a um conjunto de candidatos verificáveis e de casos em que a ausência pode ser legítima. Não altera dados canônicos nem afirma que todas as fontes deveriam possuir documentação técnica separada.
