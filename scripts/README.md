# Scripts de build e validação

Este diretório contém ferramentas de linha de comando do repositório.

## Scripts de build

- build_catalog.py: valida/normaliza o catálogo e gera artefatos derivados.
- build_public_discovery.py: gera o índice público de descoberta.
- build_public_records_v2.py: gera o read model público v2.
- build_record_pages.py e build_record_pages_v2.py: geram páginas individuais.
- build_site_artifact.py: monta o artefato estático final em _site/.

## Validadores

Os scripts validate_*.py verificam contratos, dados, documentação, rotas de acesso, fronteira pública e integridade das páginas. Os validadores chamados por .github/workflows/pages.yml são os gates de publicação atuais.

## Auditorias e utilitários

Scripts com prefixos audit_, report_ e apply_ executam auditorias, relatórios e correções específicas. Verificar o cabeçalho e as entradas do script antes de executá-lo.

## Legado

Ferramentas que validavam protótipos ou contratos substituídos foram movidas para archive/. Elas são preservadas para rastreabilidade, mas não são gates do site atual.

## Execução

Executar a partir da raiz do repositório, usando Python 3 e Node.js conforme o script. O workflow de GitHub Actions é a referência para a sequência de validação do build público. Não executar scripts de escrita em lote sem inspecionar previamente o escopo e os argumentos.
