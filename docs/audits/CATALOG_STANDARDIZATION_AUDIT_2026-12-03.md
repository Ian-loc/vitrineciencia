# Auditoria inicial de padronização do Catálogo Científico

**Data:** 3 de dezembro de 2026  
**Estado:** inventário estrutural e primeira triagem de completude/atualidade concluídos; revisão semântica e factual externa pendente.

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


## 8. Revisão de completude, versões, rotas e atualidade (03/12/2026)

A matriz foi ampliada para explicitar IDs de produtos, distribuições, versões e rotas, URLs de documentação, campos de acesso e evidências. O vínculo entre entidades deixa de depender apenas de contagens.

### Completude dos campos

| Camada | Resultado no CSV canônico | Interpretação |
|---|---:|---|
| Fontes/DR | 18/59 sem `access_documentation_url` | Lacuna documental explícita; não significa ausência de documentação no provedor. |
| Produtos/DP | 0 campos vazios nas 18 linhas | Há valores textuais como “varia”, “consultar documentação” e “coleção corrente”; preenchimento não equivale a especificação suficiente. |
| Distribuições/DD | 0 campos vazios nas 33 linhas | Os valores precisam ser avaliados semanticamente por rota; não equivale a verificação externa. |

Os 18 DR sem URL de documentação de acesso são: DR0001, DR0004, DR0005, DR0007, DR0014, DR0018, DR0022, DR0023, DR0035, DR0039, DR0040, DR0041, DR0043, DR0045, DR0046, DR0049, DR0051 e DR0136.

### Versões e coleções

- `offering_versions.json` contém 6 versões/coleções, ligadas a 6 produtos DP; não há versão órfã.
- Os outros 12 produtos mantêm texto em `version_or_collection`, mas não têm objeto correspondente em `offering_versions.json`. Isso não significa necessariamente que não tenham versão; significa que a versão/coleção ainda não está normalizada como entidade própria.
- Os seis IDs formalizados são: DP000011-V1, DP000862-C11, DP000863-C51, DP000865-V2, DP000866-2017 e DP000868-C2L2.

### Rotas e relações

- As 143 rotas de recurso estão ligadas aos 59 DR; todos os 59 DR têm exatamente uma rota marcada como principal.
- As 33 rotas de oferta correspondem a 33/33 distribuições DD e apontam para o DP pai correto.
- Nenhuma das 33 rotas de oferta está marcada como `primary`. Confirmar se a semântica de rota principal é deliberadamente restrita ao nível DR ou se produtos também precisam de uma rota preferencial.
- Os 18 DP estão ligados a 8 DR; os demais 51 DR não têm DP detalhado associado no catálogo atual.

### Atualidade da verificação

Para triagem, foi usado um limiar operacional de 90 dias em relação a 03/12/2026. O limiar apenas prioriza revisão; não prova que a fonte esteja desatualizada.

| Camada | Verificações com mais de 90 dias |
|---|---:|
| DR | 50/59 |
| DP | 11/18 |
| DD | 19/33 |

A data de verificação deve ser tratada como metadado de curadoria, não como data de atualização do produto ou período dos dados.

### Outros pontos semânticos a revisar

- A URL de evidência acadêmica `https://doi.org/10.5380/raega.v60i0.95566` aparece em DR0006 e DR0012. Pode ser uma referência compartilhada válida; confirmar se sustenta ambos os recursos e registrar a relação sem duplicar a evidência.
- As áreas de pesquisa dos DP incluem termos em inglês e português. A camada de interface traduz os termos mapeados. `Biogeography` e `Meteorology` foram identificados como ausentes e receberam rótulos PT-BR nesta implementação, sem alterar os valores canônicos.
- `version_or_collection` é texto descritivo; não deve ser confundido com a entidade normalizada em `offering_versions.json`.
- Campos de acesso em DR descrevem o recurso em termos gerais; campos de DD descrevem uma distribuição concreta. Não substituir as condições de uma distribuição por um resumo geral da fonte.
- `data_formats`/ `access_protocols` no DR e `format`/`access_protocol`/`access_tool` no DD têm granularidades diferentes; não são duplicatas intercambiáveis.

### Próximas ações de curadoria

1. Revisar primeiro os 18 DR sem documentação de acesso e os 50 DR cuja verificação ultrapassa 90 dias.
2. Revisar as 12 ofertas sem versão/coleção normalizada, preservando o texto atual até obter evidência.
3. Confirmar a regra de `primary` nas rotas de oferta.
4. Examinar as 33 distribuições DD por formato, protocolo, ferramenta, licença, autenticação, condição e suporte de subconjunto.
5. Resolver a referência acadêmica compartilhada apenas após conferir o escopo da publicação.
6. Completar a localização dos termos de área de pesquisa sem modificar o catálogo canônico.

## 9. Revisão semântica inicial dos campos de produto e distribuição

A leitura das 18 DP e 33 DD encontrou ambiguidades de granularidade que precisam ser preservadas na documentação antes de qualquer alteração canônica.

| Campo | Problema semântico | Exemplos observados | Tratamento recomendado |
|---|---|---|---|
| `enumeration_scope` | Campo controlado descreve o grau de enumeração do portfólio, não a completude científica do dataset. Não aparecia nos cards. | DP000008/DP000009 = índice externo; DP000011 = amostra representativa. | Exibir “Escopo do catálogo” nos cards e na comparação; manter os quatro valores definidos no codebook. |
| `version_or_collection` | Texto livre mistura versão/coleção, ano de referência, data de atualização, estado operacional e forma de acesso. | DP000001 = data de atualização; DP000004 = produto experimental desde 2023; DP000005 = ano 2020; DP000010 = acesso via projetos Google Cloud; DP000011 = V1; DP000862 = Coleção 11. | Não converter automaticamente. Curar cada valor e promover entidade em `offering_versions.json` apenas quando houver edição/versão identificável e evidência. |
| `spatial_support` | Em produtos do tipo catálogo/serviço, o texto pode descrever estrutura de catálogo ou serviço, não suporte de observação. | DP000008 = catálogo de coleções raster/vetoriais; DP000009 = catálogo federado; DP000010 = serviço de processamento. | Manter distinção entre suporte do dado e estrutura do produto; a interface agora usa “Estrutura do catálogo” ou “Estrutura do serviço” para esses casos, em vez de “Suporte espacial”. |
| `spatial_support` + `spatial_resolution` | Alguns valores combinam suporte, grade nominal, resolução efetiva do sensor e grade de análise. | DP000868 descreve grade Level-2 de 30 m, suporte térmico efetivo aproximado de 100 m e grade analítica de 100 m no caso Lavras. | Separar resolução nominal do produto, suporte efetivo do sensor e grade derivada de análise antes de comparações automáticas. |
| `format` em DD | O campo não contém apenas formatos de arquivo; também descreve serviços, visualizações, metadados, coleções e código. | DD000008 = serviço OGC; DD000012 = HTML/metadados; DD000018 = visualização web; DD000019 = código/modelo/notebook; DD000897 = mapa interativo. | Rótulo público “Formato ou representação”; distinguir categoria de representação de extensão/serialização de arquivo quando necessário. |
| `access_protocol` em DD | Valores podem misturar protocolo de transporte, API, serviço ou plataforma. | “Google Earth Engine”, “HTTP download”, “GitHub/HTTPS”, “EarthExplorer”. | Não interpretar todos os valores como protocolos de rede. Curar protocolo, plataforma/serviço e ferramenta em dimensões separadas. |
| `license` em DD | Valores podem misturar licença do dataset, termos do provedor/plataforma, citação/atribuição e estado não localizado. | DD000001 combina orientação de licença/citação com CC BY-SA; DD000014 combina termos do Earth Engine e licença do dataset; DD000904 remete a termos de uso. | Exibir “Licença/termos de uso” enquanto a separação não estiver curada; não afirmar licença aberta por inferência. |
| `primary_or_derived` | O conjunto de valores inclui primário, derivado, agregador e serviço; “origem” é rótulo insuficiente. | DP000008/DP000009 = agregador; DP000007/DP000010 = serviço. | Rótulo público “Natureza do produto”, sem alterar os valores canônicos. |
| `research_areas` | Fontes usam áreas em português e produtos incluem termos em inglês. | Biogeography e Meteorology não tinham tradução na interface. | Mapeamentos PT-BR adicionados na camada de apresentação; valores canônicos permanecem intactos. |

O card e o comparador passaram a expor natureza e escopo do catálogo. O filtro de formato foi renomeado para “Formato ou representação”; a comparação distingue escopo, natureza, cobertura geográfica, período, suporte e resoluções.

**Limite:** estes achados não autorizam alterar o CSV, schema ou read model. Primeiro é necessário definir o contrato semântico e confirmar a evidência de cada valor; a revisão das 33 distribuições continua aberta.
## 10. Reprodutibilidade da matriz

A matriz contém 110 linhas e 52 colunas. A validação manual de relações encontrou 0 divergências em identificadores, pais, versões e rotas. Para impedir dessincronização futura, foi criado `scripts/validate_catalog_audit_matrix.py` e integrado ao workflow `pages.yml`.

O validador confere contagens DR/DP/DD, unicidade dos IDs, integridade dos vínculos DR→DP→DD, IDs de versão, rotas de recurso/oferta, correspondência DD↔rota, uma rota principal por DR e datas de verificação. A validação estrutural concluiu com sucesso no PR #305.
### Cobertura das categorias de representação na interface

A categorização de apresentação foi testada contra as 33 DD: todas recebem pelo menos uma categoria pública; nenhuma permanece no agrupamento genérico. As categorias derivadas incluem arquivo raster/vetorial, serviço geoespacial, visualização web, metadados/catálogo, tabela, código/modelo/notebook, coleção geoespacial e formato variável/não especificado.

Quatro descrições antes agrupadas como “outra representação” foram classificadas sem alterar o texto canônico: DD000006 e DD000007 como formato variável/não especificado; DD000011 como metadados/catálogo; DD000904 como tabela de dados. A classificação é uma regra de apresentação e descoberta, não uma normalização do campo DD.
## 11. Triagem externa de documentação de acesso

Foi criada a triagem `docs/audits/ACCESS_DOCUMENTATION_CANDIDATES_2026-12-03.md` para os 18 DR sem `access_documentation_url`. Foram identificados sete candidatos oficiais fortes/plausíveis (CEMADEN, INMET, GBIF IPT, TRY, FLUXNET, DEIMS-SDR e REDEMET), seis referências de escopo limitado e cinco fontes sem documentação técnica separada localizada nesta busca.

Nenhum candidato foi promovido ao CSV canônico. O campo deve representar documentação técnica de acesso (API, protocolo, autenticação, credenciais ou fluxo de solicitação), e cada promoção exige criação da rota `access_documentation` correspondente. O resultado evita preencher os campos vazios com homepage ou página de acesso apenas para aumentar a completude aparente.
### Localização e padronização de valores apresentados

Os valores canônicos permanecem no CSV. A camada PT-BR agora localiza os valores livres em que o idioma inglês era inadequado à interface (por exemplo, cobertura geográfica global, suporte de células raster e termos temporais), além de aplicar capitalização editorial consistente. Nomes oficiais de produtos, versões, formatos e protocolos permanecem como definidos pelos provedores.

A tradução é aplicada somente à apresentação e também à tabela comparativa. Os valores originais não são sobrescritos. O QA visual passou a testar exemplos de Dynamic World, SoilGrids e Landsat para evitar regressões.

## 12. Consistência entre cards, filtros e fichas

Na ficha do Google Earth Engine (DR0019), os produtos DP000008 e DP000009 agora exibem **Estrutura do catálogo** e o DP000010 exibe **Estrutura do serviço**. O Dynamic World (DP000011), uma série de conjuntos de dados, exibe **Suporte espacial**. A ficha segue o mesmo vocabulário dos cards e apresenta o valor original do campo.

O [QA do PR #305](https://github.com/Ian-loc/vitrineciencia/actions/runs/47175542715) expôs duas verificações dependentes da apresentação. A primeira lia o texto após a transformação visual para maiúsculas. A segunda lia o rótulo do filtro dentro de um painel fechado. A suíte agora verifica os termos de cada card e ficha e abre os painéis para conferir a visibilidade e o nome acessível dos filtros. A revisão manual das condições de acesso das 33 distribuições segue em aberto.
