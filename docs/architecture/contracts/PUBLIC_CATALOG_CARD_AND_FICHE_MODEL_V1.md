# Modelo público de cards e fichas — Catálogo Científico v1

**Status:** proposta para validação  
**Data:** 3 de dezembro de 2026  
**Dependência:** `PUBLIC_CATALOG_PRESENTATION_CONTRACT_V1.md` e `PUBLIC_INTERFACE_VOCABULARY_V1.json`.

## 1. Princípio de composição

A ficha técnica completa não deve ser comprimida em um card. O card responde se o item parece relevante; a ficha explica o que ele é, quais são suas características e como pode ser acessado.

A apresentação deve ser progressiva:

- **Card:** triagem rápida.
- **Ficha:** descrição e interpretação completas do objeto catalogado.
- **Acesso:** destino concreto, com condições e limitações.
- **Proveniência:** quem está associado ao recurso e quais papéis foram efetivamente confirmados.

## 2. Card de produto DP — padrão principal

### Ordem visual

1. Nome do produto.
2. Tipo do produto e status, quando relevante.
3. Fonte associada, com link para o DR.
4. Descrição curta, centrada no conteúdo científico.
5. Área/fenômeno.
6. Resumo de território e período.
7. Suporte/resolução espacial e resolução temporal, em linhas separadas.
8. Escopo do inventário, quando não for completo ou quando houver risco de interpretação.
9. Ação principal baseada em uma DD confirmada.

### Conteúdo obrigatório ou condicional

| Campo | Card | Ficha DP |
|---|---|---|
| Nome | Obrigatório | Obrigatório |
| Tipo (`product_kind`) | Rótulo curto | Obrigatório |
| Status | Mostrar quando não for ativo ou quando relevante | Obrigatório |
| Escopo de enumeração | Sinalizar família, índice externo ou amostra | Obrigatório |
| Fonte DR | Link secundário | Link e proveniência |
| Descrição | Resumo curto | Texto integral |
| Fenômeno/área | Rótulo curado | Detalhe |
| Cobertura geográfica | Resumo | Texto do produto |
| Cobertura temporal | Resumo | Texto do produto |
| Suporte espacial | Separado da resolução | Obrigatório quando aplicável |
| Resolução espacial | Somente se comparável e inequívoca | Valor e contexto originais |
| Resolução temporal | Nunca fundir com resolução espacial | Valor e contexto originais |
| Frequência de atualização | Opcional no card | Obrigatório quando conhecida |
| Versão/coleção | Rótulo curto se promovida | Entidade Version ou resumo qualificado |
| Natureza primária/derivada | Opcional no card | Obrigatório quando conhecida |
| Limitações | Alerta se crítico | Texto integral |
| Verificação pela Vitrine | Não precisa ocupar o card | Data explícita no detalhe |
| Acesso | Ação principal + alternativa | Lista de DD e condições |

### Ação principal

Prioridade de seleção:

1. DD com função de distribuição/download de dados, se confirmada.
2. Página específica de dados, se a obtenção estiver explicitada.
3. Serviço/API de dados, se for o mecanismo efetivo.
4. Visualizador, catálogo ou portal, com rótulo correspondente.
5. Página genérica do produto, identificada como tal, somente quando não houver rota mais específica.

A ordem não autoriza escolher automaticamente uma rota apenas por sua classe. A função da DD e suas condições devem ser verificadas.

## 3. Card de fonte DR — padrão secundário

### Ordem visual

1. Nome do recurso e sigla, se houver.
2. Tipo público: iniciativa, plataforma, catálogo, base, rede, infraestrutura ou referência.
3. Descrição curta da finalidade.
4. Áreas científicas.
5. Abrangência geral, sem sugerir que todos os produtos possuem a mesma cobertura.
6. Síntese dos tipos de conteúdo.
7. Link “Ver fonte e produtos”.

**Não apresentar “Responsável” com base em declaração não resolvida.** Se necessário, usar “Vínculo institucional informado” com ressalva.

## 4. Ficha de fonte DR

### Bloco A — Identidade e finalidade

- Nome e sigla.
- Tipo público do recurso.
- Identidade oficial.
- Descrição e finalidade.
- Temas científicos.

### Bloco B — Abrangência geral

- Cobertura geográfica.
- Síntese de cobertura temporal.
- Síntese de suporte/resolução, se aplicável.
- Nota fixa: “Resumo geral da fonte; as características podem variar entre produtos.”

Não substituir atributos de DP pelos valores gerais do DR.

### Bloco C — Produtos e serviços associados

Para cada DP:

- card resumido;
- tipo, status e escopo;
- link para detalhe/âncora;
- indicação de versão quando promovida;
- principais características científicas.

### Bloco D — Formas de acesso

Separar:

- rotas próprias do DR: site oficial, documentação, portal, serviços e acesso principal;
- rotas específicas de cada DP: DD.

Não misturar rotas do recurso com distribuições de um produto.

### Bloco E — Proveniência, referências e limites

- declaração institucional original;
- agentes e papéis apenas quando resolvidos;
- referências científicas e técnicas;
- licenças e condições no nível adequado;
- limitações e notas curatoriais;
- data de verificação pela Vitrine.

## 5. Detalhe da offering DP e suas DD

A ficha do DP deve manter as seguintes dimensões independentes:

1. Identificação e tipo.
2. Natureza e status.
3. Escopo do inventário.
4. Fenômeno/variável e descrição.
5. Território.
6. Suporte espacial.
7. Resolução espacial.
8. Cobertura temporal.
9. Resolução temporal.
10. Frequência de atualização.
11. Versão/coleção.
12. Limitações.
13. Distribuições e serviços DD.
14. Licença, atribuição, autenticação e condições.
15. Verificação pela Vitrine.

As DD são apresentadas como opções de acesso dentro da ficha do DP.

## 6. Regras de concisão

- Não repetir no card todos os campos da ficha.
- Não exibir “Não informado” em série quando a ausência não ajuda o usuário a decidir.
- Não ocultar um estado experimental, uma amostra ou um índice externo.
- Não exibir código DR/DP/DD como título principal.
- Não exibir detalhes de implementação, nomes de scripts ou identificadores internos de build.
- Não utilizar badges para atributos comuns a todos os cards; reservar destaque visual para estados que alterem a interpretação.

## 7. Casos de referência para o primeiro teste

### Landsat 8/9 ST — DP000868

O card/ficha precisa distinguir grade de entrega (30 m), suporte térmico efetivo aproximado (100 m) e grade de análise do caso Lavras (100 m). Deve distinguir aquisição/revisita de atualização pelo USGS e permitir escolha entre EarthExplorer e Earth Engine sem chamar ambos de download direto.

### MapBiomas Cobertura — DP000862

Deve mostrar Collection 11 uma única vez, período 1985–2025, raster de 30 m, frequência por coleção e as rotas Earth Engine e visualizador como ações diferentes.

### DETER — DP000001 a DP000004

Deve diferenciar série de alertas de uma taxa anual de desmatamento, explicitar família de produtos e sinalizar DETER Pantanal como experimental.

## 8. Critério de aprovação

O modelo está aprovado quando um visitante consegue responder, sem consultar documentação técnica interna:

- O que é este produto?
- Que tipo de informação oferece?
- Onde e quando há dados?
- Qual é seu suporte e resolução?
- É um dataset, serviço ou catálogo?
- O escopo é completo, uma família, índice ou amostra?
- Como posso obter ou consultar os dados?
- Quem é a fonte e quais papéis estão comprovados?
- Quais limitações afetam seu uso?
