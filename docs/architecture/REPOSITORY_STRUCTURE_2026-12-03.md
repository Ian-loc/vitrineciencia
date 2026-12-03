# Arquitetura do repositório — Vitrine Ciência

**Data:** 3 de dezembro de 2026  
**Status:** baseline integrado à main em 3 de dezembro de 2026  
**PR de implementação:** [#291](https://github.com/Ian-loc/vitrineciencia/pull/291)  
**Commit de integração:** e79f107ddf7e1818b02337b8ddc720bbd64ee164  
**Branch de produção:** main

## 1. Modelo adotado

A Vitrine Ciência é um site estático com catálogo científico curado, contratos de dados, artefatos derivados e validação automatizada. O repositório seguirá um modelo **static-site source + curated data + documentation + build tooling**, sem introduzir framework ou backend que não sejam necessários ao produto.

O build atual já copia uma lista explícita de arquivos para _site/, gera páginas individuais e read models e valida o fechamento das dependências locais. A reorganização preserva esse contrato: o diretório de publicação é artefato gerado, nunca fonte de edição.

## 2. Estrutura de diretórios

    /
    ├── .github/                 # workflows, templates e governança de PR
    ├── index.html               # entrada pública (fonte)
    ├── sources.html             # descoberta de fontes
    ├── products.html            # descoberta de produtos
    ├── products-list.html       # índice de produtos
    ├── analytics*.html          # páginas de análise do catálogo
    ├── about.html               # método e citação
    ├── assets/                  # CSS, JS e imagens usados pelo site ativo
    ├── investigacoes/           # páginas da camada educativa, quando aprovadas
    ├── data/                    # CSVs canônicos e autoridades/read models JSON
    │   └── quarantine/          # snapshots retirados da superfície pública
    ├── schema/                  # contratos JSON Schema
    ├── scripts/                 # build, validação, QA e utilitários
    ├── docs/
    │   ├── project/             # estado factual e estado operacional
    │   ├── architecture/        # arquitetura do repositório, site e contratos
    │   ├── governance/          # fronteira e responsabilidades
    │   ├── operations/          # procedimentos de execução e QA
    │   ├── policies/            # políticas vigentes
    │   ├── decisions/           # decisões registradas
    │   ├── milestones/          # marcos e checkpoints
    │   ├── audits/              # auditorias e evidências
    │   ├── roadmap/             # planos de execução
    │   ├── legacy/              # documentação substituída
    │   ├── releases/            # registros de release
    │   └── drive/               # índice do espelho documental
    ├── candidates/              # fila de candidatos não promovidos
    ├── migration/               # matrizes e evidências de migração/curadoria
    ├── release/                 # estado de prontidão e empacotamento
    ├── archive/                 # protótipos e componentes retirados do runtime
    └── _site/                   # artefato gerado; ignorado pelo Git

## 3. Por que os HTMLs e assets permanecem na raiz

A raiz não é um diretório de publicação direta. O workflow executa scripts/build_site_artifact.py, que copia apenas arquivos explicitamente autorizados para _site/. O site publicado é o artefato validado, não o conteúdo indiscriminado da raiz.

Mover agora todas as páginas e assets para um novo src/site/ exigiria alterar o builder, dezenas de referências, validadores, smoke tests e rotas relativas, sem ganho funcional imediato. Para manter o foco na entrega e reduzir risco, os pontos de entrada HTML e assets/ permanecem onde o pipeline atual espera. Novas páginas seguem a organização temática já usada pelo site.

Uma migração para site/ só será considerada se um redesenho posterior demonstrar benefício concreto e incluir atualização integral dos caminhos e testes.

## 4. Autoridade dos dados

- data/data_resources.csv, data/data_products.csv e data/product_distributions.csv permanecem as tabelas canônicas do catálogo físico vigente.
- Arquivos JSON com contrato próprio, como rotas, versões e proveniência, permanecem autoridades complementares quando declarados como tais.
- JSONs públicos, páginas HTML de registro e _site/ são derivados por build.
- data/quarantine/ contém snapshots congelados e não promovidos.
- migration/ guarda evidências e matrizes de trabalho, não dados publicados automaticamente.
- Não mover, renomear ou reformatar CSVs canônicos nesta reorganização.

A distinção entre autoridade, derivado, evidência, candidato e quarentena deve ser documentada em data/README.md.

## 5. Código e tecnologias

| Camada | Tecnologia | Responsabilidade |
|---|---|---|
| Estrutura das páginas | HTML5 semântico | Conteúdo, hierarquia, navegação e acessibilidade |
| Apresentação | CSS3 | Layout responsivo, tokens visuais, estados e impressão |
| Interação no navegador | JavaScript moderno, sem framework obrigatório | Busca local, filtros, ordenação, URL compartilhável e componentes interativos |
| Dados do cliente | JSON estático gerado no build | Read models e índices locais, sem chamadas síncronas a provedores |
| Build e validação | Python 3 | Construção do artefato, geração de páginas e validadores |
| QA automatizado | Node.js + Playwright nos workflows existentes | Testes de interação, navegação e responsividade |
| CI/CD | GitHub Actions | Validar PR, gerar artefato, publicar Pages e executar smoke/QA |
| Hospedagem | GitHub Pages | Distribuição do artefato estático validado |

Não introduzir React, Vue, Angular, banco de dados ou API pública como pré-requisito para a nova seção. A escolha atual é suficiente para um catálogo predominantemente editorial e de descoberta, com busca e filtros locais.

### Contrato esperado para filtros e busca

A implementação da nova experiência deverá:
- carregar um índice JSON gerado no build;
- normalizar texto para busca sem acento e sem distinção de maiúsculas;
- aplicar filtros combináveis no cliente sobre o conjunto local;
- derivar contagem, chips de filtros ativos e estado vazio do mesmo estado de consulta;
- representar a consulta em parâmetros de URL para compartilhamento e retorno;
- manter controles semânticos, navegáveis por teclado e com rótulos;
- não consultar APIs externas a cada digitação ou alteração de filtro.

Os detalhes do índice, campos facetáveis e comportamento visual serão definidos na arquitetura do site, depois deste baseline do repositório.

## 6. Convenção de branches e integração

- main: fonte de verdade e branch de produção; não substituir nem apagar para reorganizar o projeto.
- feat/<assunto>: funcionalidade visível nova.
- fix/<assunto>: correção localizada.
- chore/<assunto>: estrutura, automação, dependências e manutenção.
- docs/<assunto>: documentação sem mudança de runtime.
- Uma branch por unidade coerente de trabalho; evitar branches long-lived que acumulem assuntos independentes.
- Cada PR deve declarar escopo, arquivos afetados, validações e impacto público.
- PRs de interface precisam passar pelo build, validadores, QA visual aplicável e smoke pós-deploy.
- Depois de merge, excluir branches temporárias quando seguro. Preservar branches não integradas até confirmar que seu conteúdo foi incorporado ou descartado.

A lista atual contém muitas branches antigas de agentes e experimentos. Elas não serão apagadas em lote: uma branch só será eliminada após confirmar ausência de PR aberto, ausência de trabalho exclusivo e preservação do histórico necessário.

## 7. Arquivamento e preservação

O diretório archive/ guarda código e dados de protótipos que não fazem parte do runtime público ativo, inclusive material histórico associado ao Simbiotrama e protótipos experimentais da Vitrine. Arquivar não significa apagar: os arquivos permanecem rastreáveis no Git, mas deixam de competir com a estrutura ativa.

O builder deve bloquear explicitamente a entrada de archive/ no artefato público. Validadores históricos podem permanecer em scripts/legacy/, sem serem confundidos com gates da publicação corrente.

## 8. Regras de manutenção

1. Não editar _site/ manualmente.
2. Não armazenar resultados temporários, logs de sessão ou cópias do Drive na raiz.
3. Não criar novo arquivo de estado se um documento canônico existente puder ser atualizado.
4. Não duplicar schemas em documentação.
5. Não colocar documentação operacional na raiz, exceto README, CONTRIBUTING, CHANGELOG, licenças e citação.
6. Não mover dados canônicos sem atualizar simultaneamente todos os builders, validadores e contratos.
7. Não publicar material de archive/, migration/, candidates/ ou data/quarantine/ por cópia genérica.
8. Manter o artefato público por allowlist e validar fechamento de links locais.

## 9. Critério de aceite desta reorganização

- raiz com poucos documentos de entrada e arquivos de configuração;
- documentação classificada por função;
- protótipos retirados do runtime em archive/;
- arquivos canônicos preservados sem alteração semântica;
- referências operacionais atualizadas;
- build e validadores existentes passando;
- PR com diff legível, read-back e execução de CI;
- nenhuma regressão no site publicado.


## 10. Referências técnicas e decisões de governança

A política de branches segue o GitHub Flow: branch curta e descritiva, commits compreensíveis, PR para revisão, integração após os gates e exclusão da branch temporária após o merge. O histórico do PR e dos commits permanece disponível após a exclusão da branch.

- GitHub Flow: https://docs.github.com/en/get-started/using-github/github-flow
- Gerenciamento de branches: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-branches-in-your-repository
- Exclusão automática de branches após merge: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-the-automatic-deletion-of-branches

A publicação segue o fluxo oficial do GitHub Pages com GitHub Actions: disparo na branch padrão, checkout, build, upload do artefato e deploy condicionado à conclusão do build. O workflow atual da Vitrine já segue esse modelo e acrescenta validação do catálogo e isolamento do artefato.

- GitHub Pages — custom publishing workflow: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site
- GitHub Pages — custom workflows: https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages

### Proteção da branch de produção

A consulta ao GitHub indica que main está atualmente sem proteção de branch (protected=false). A prática recomendada é configurar proteção ou ruleset para exigir PR, checks de build/validação e impedir force-push e exclusão acidental. O conector disponível nesta execução permite consultar configurações, mas não possui ação administrativa para alterá-las. Portanto, esta melhoria fica registrada como configuração de governança a aplicar nas configurações do repositório; não será simulada como concluída.

Referência: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches
