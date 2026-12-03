# Estrutura editorial das investigações

Este diretório é reservado às páginas HTML públicas da seção Investigações científicas.

## Rotas aprovadas no plano arquitetural

- /investigacoes/
- /investigacoes/ilhas-de-calor/
- /investigacoes/ilhas-de-calor/fenomeno/
- /investigacoes/ilhas-de-calor/dados-orbitais/
- /investigacoes/ilhas-de-calor/lavras/
- /investigacoes/ilhas-de-calor/como-investigar/ — rota futura; não publicar enquanto não houver guias validados.

## Estado desta etapa

Nenhuma página pública foi criada nesta etapa. A arquitetura, o contrato de conteúdo e as regras para ativos foram registrados primeiro. A implementação das páginas depende da revisão do plano e da auditoria dos produtos orbitais.

## Regras de implementação

1. As páginas serão HTML estático, integradas ao build atual da Vitrine.
2. O conteúdo não duplicará as fichas do catálogo.
3. Cada página deverá ter um objetivo editorial próprio, título, descrição, navegação contextual e links internos válidos.
4. Os metadados específicos da investigação serão referenciados no manifesto JSON em data/investigations/.
5. As referências a fontes e produtos utilizarão IDs canônicos DR, DP e DD quando existirem.
6. A página de dados agrupará famílias de dados; não será criada uma página para cada raster, banda ou arquivo.
7. Nenhum conteúdo de drones ou de medições de campo será inserido na investigação orbital de ilhas de calor.
8. As páginas só serão adicionadas à lista de arquivos obrigatórios do build quando estiverem completas e prontas para QA.
