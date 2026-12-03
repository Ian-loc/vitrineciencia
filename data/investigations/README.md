# Manifestos das investigações

Esta pasta receberá um manifesto JSON por investigação publicada.

## Função

O manifesto descreve relações específicas da investigação: capítulos, famílias de dados utilizadas ou consideradas, produtos derivados do projeto, figuras e referências.

Ele **não substitui** o catálogo canônico da Vitrine e não deve duplicar os metadados completos de fontes, produtos ou distribuições.

## Identificadores

- Registros: DR####.
- Produtos catalogados: DP######.
- Distribuições catalogadas: DD######.

Os IDs devem existir no catálogo canônico da branch main antes de serem referenciados. Não inventar identificadores nem usar nomes de instituições como substitutos de IDs.

## Regras

1. Informar separadamente o produtor original, o catálogo/arquivo, a plataforma de processamento e a rota de acesso.
2. Marcar cada família de dados como utilizada no caso, disponível mas não utilizada, candidata, planejada ou não verificada.
3. Distinguir observações orbitais, índices derivados, classificações temáticas, estimativas modeladas e camadas de qualidade.
4. Registrar resolução nominal, suporte efetivo e grade de análise separadamente.
5. Não registrar um produto como utilizado sem saída ou evidência de processamento correspondente.
6. Não incluir links privados do Drive nem arquivos internos como destinos públicos.
7. Validar cada manifesto com schema/investigation-content-v1.json.
8. Atualizar a data de revisão quando proveniência, acesso, status ou interpretação forem alterados.

O primeiro manifesto previsto é o da investigação de ilhas de calor superficiais em Lavras. Ele será criado somente após a auditoria de produtos orbitais e a aprovação da arquitetura.
