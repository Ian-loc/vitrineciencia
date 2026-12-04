# Proposta de navegação consolidada — Catálogo Científico v1

**Status:** proposta para validação, não implementada  
**Data:** 3 de dezembro de 2026  
**Escopo:** Fase 1 — Padronização do Catálogo Científico.

## 1. Problema a resolver

A navegação atual expõe duas superfícies principais — `sources.html` e `products.html` — como entradas paralelas. A separação é semanticamente válida, mas exige que o visitante entenda primeiro a distinção entre fonte e produto.

A Vitrine deve começar pela pergunta científica e pelo tipo de informação procurada, não pela estrutura administrativa do provedor.

O catálogo precisa continuar permitindo descobrir fontes, plataformas e instituições. O que muda é sua posição na hierarquia de descoberta.

## 2. Arquitetura recomendada

### Navegação global

- **Investigações**
- **Catálogo científico**
- **Sobre**

A entrada “Catálogo científico” será uma superfície de descoberta unificada. As páginas existentes podem permanecer como destinos internos e preservar suas URLs.

### Entrada do catálogo

Pergunta inicial:

**“Que fenômeno ou processo você quer investigar?”**

A descoberta deve permitir combinar:

1. Fenômeno ou processo.
2. Território.
3. Período.
4. Tipo de informação/observação.
5. Suporte e resolução espacial.
6. Resolução temporal.
7. Forma de acesso.

A busca livre pode permanecer como recurso complementar, mas não deve substituir os filtros científicos nem ser a única maneira de descobrir os dados.

### Resultados

A visão inicial deve priorizar DP — produtos e ofertas de dados — porque são as unidades que descrevem o conteúdo utilizável.

Cada resultado liga a:

- ficha do DP;
- fonte DR correspondente;
- DD disponíveis;
- limitações e condições de uso.

### Percurso alternativo por fonte

Uma aba ou atalho secundário permite explorar:

**“Fontes e plataformas”**

Esse percurso atende quem já conhece o provedor, quer entender a infraestrutura ou procura a origem de um conjunto de dados.

O DR continua sendo o perfil persistente de fonte/proveniência; não deve competir com o DP como descrição de conteúdo.

## 3. Estrutura visual sugerida

### Catálogo científico

1. Cabeçalho curto com propósito e pergunta de descoberta.
2. Filtros principais: fenômeno/processo e território.
3. Refinamentos: período, tipo de informação, suporte/resolução e acesso.
4. Resultados de produtos/ofertas.
5. Alternativa “Explorar fontes e plataformas”.
6. Aprofundamento técnico e documentação.

### Navegação interna

- **Produtos e serviços de dados:** conjuntos, séries, serviços e catálogos, com tipo explícito.
- **Fontes e plataformas:** recursos DR, com seus produtos associados.
- **Formas de acesso:** aparecem dentro do produto, nunca como categoria de descoberta equivalente a dataset.

## 4. Contagens e escopo público

Se forem exibidas contagens, devem distinguir:

- 59 fontes/recursos catalogados;
- 18 produtos/ofertas detalhados;
- 33 formas de distribuição registradas;
- 143 rotas associadas diretamente aos recursos, como detalhe técnico e não como quantidade de produtos.

A página de produtos deve informar que os 18 itens são um subconjunto detalhado do catálogo, não a totalidade dos dados cobertos pelas 59 fontes.

Não apresentar “176 produtos”, “176 distribuições” ou somas que misturem rotas de recursos e DD.

## 5. Filtros e vocabulário

### Principais

- Fenômeno/processo.
- Território.
- Tipo de informação.
- Período.

### Refinamento científico

- Suporte espacial.
- Resolução espacial.
- Resolução temporal.
- Frequência de atualização.
- Status do produto.
- Escopo do inventário.

### Refinamento de acesso

- Download/arquivo.
- Serviço/API.
- Página de dados.
- Visualizador.
- Catálogo.
- Documentação.
- Autenticação e condições de acesso.
- Formato e licença.

### Proveniência

Fonte/provedor deve ser filtro secundário e link contextual, não requisito inicial de navegação.

## 6. Regras de comportamento

- Filtros combináveis.
- Estado de consulta preservado na URL.
- Contagens derivadas do mesmo estado filtrado.
- Opção de limpar filtros.
- Estado vazio com orientação clara.
- Ordenação com critérios compreensíveis.
- Acesso por teclado e rótulos semânticos.
- Layout responsivo sem esconder dimensões científicas essenciais.
- Busca textual complementar, sem classificar automaticamente o conteúdo por palavras-chave.

## 7. Preservação e migração

- Manter as URLs de `sources.html`, `products.html` e fichas DR.
- Não alterar identificadores DR/DP/DD.
- Não criar páginas individuais para cada DD.
- Não reconstruir o catálogo nem mudar o modelo v2.
- Implementar uma nova entrada consolidada apenas depois da validação do contrato e do vocabulário.
- Redirecionamentos ou mudanças de menu não podem quebrar links existentes.

## 8. Validação de arquitetura da informação

Antes da implementação, testar tarefas com usuários ou tree testing:

1. Encontrar dados de temperatura superficial para o Brasil.
2. Encontrar uma série anual de uso e cobertura da terra.
3. Diferenciar um dataset de um serviço de visualização.
4. Identificar se o produto é uma família ou um inventário completo.
5. Encontrar a licença e as condições de acesso.
6. Identificar quem produziu os dados sem confundir provedor de plataforma com produtor do dataset.

A arquitetura será aceita se os usuários encontrarem primeiro o dado relevante e, em seguida, conseguirem chegar à fonte e ao acesso sem precisar conhecer a estrutura interna DR/DP/DD.
