# Dados da Vitrine Ciência

## Autoridades canônicas do catálogo

- data_resources.csv: registros DR####.
- data_products.csv: produtos DP######.
- product_distributions.csv: distribuições DD######.

Esses três CSVs constituem a autoridade física do catálogo vigente. IDs existentes são estáveis e não devem ser reciclados.

## Autoridades JSON complementares

Arquivos JSON como access_routes.json, offering_versions.json, provenance_statements.json e os contratos relacionados podem conter decisões estruturais próprias. A autoridade de cada arquivo deve ser explicitada em seu schema ou documentação correspondente.

## Artefatos derivados

Read models JSON, páginas individuais e o conteúdo de _site/ são gerados por scripts. Não editar esses produtos manualmente quando existe uma fonte canônica.

## Material não publicado

- quarantine/: snapshots congelados e não promovidos.
- federated_layers.json e outros artefatos experimentais arquivados não são fontes ativas do catálogo.
- migration/ no nível do repositório contém matrizes e evidências de migração, não conteúdo publicado.

## Regra de promoção

Um candidato ou dado obtido externamente só entra no catálogo depois de identificação, evidência, avaliação de duplicidade, decisão curatorial, atualização dos arquivos canônicos, validação e revisão do diff.
