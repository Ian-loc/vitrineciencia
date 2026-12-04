# Contrato de papéis funcionais das distribuições — v2

**Status:** canônico na linha de reconciliação de 04/12/2026.  
**Autoridade:** `data/product_distribution_roles.json`.  
**Schema:** `schema/product-distribution-roles-v2.json`.

## 1. Finalidade

Classificar o papel funcional de cada distribuição DD para que a interface apresente a ação correta. Este registro complementa `access-routes-v1`; não substitui sua identidade, URL, alvo ou metadados estruturais.

## 2. Identidade

A chave de cada entrada é o `distribution_id` estável (`DD######`). Nome, URL, formato e rótulo são atributos descritivos, nunca chaves. A cobertura do registro deve corresponder exatamente aos DD existentes em `data/product_distributions.csv`.

O nome textual pode mudar sem quebrar a relação entre classificação e distribuição.

## 3. Papel funcional

Papéis permitidos:
- `DISTRIBUTION`: arquivo ou conjunto disponibilizado para obtenção;
- `DATA_PAGE`: página específica que apresenta o produto e oferece obtenção explícita;
- `DATASERVICE`: serviço de dados/API;
- `VIEWER_PORTAL`: portal ou visualizador de dados;
- `VIEWER_SERVICE`: serviço de visualização;
- `CATALOG`: catálogo genérico;
- `DOCUMENTATION_METADATA`: documentação, dicionário ou metadados;
- `METADATA_SERVICE`: serviço de metadados;
- `SOFTWARE_DOCUMENTATION`: software, notebook ou documentação técnica;
- `UNCONFIRMED_ACCESS`: destino cuja disponibilidade ou função ainda não foi confirmada.

## 4. Classes de acesso

| Classe | Critério | Apresentação pública |
|---|---|---|
| A | Download direto de dados | Baixar dados |
| B | Página específica com obtenção/exportação explícita | Consultar página de dados |
| C | Serviço/API para consulta ou extração programática | Usar serviço |
| D | Visualizador, catálogo genérico, metadados, documentação ou software | Explorar/consultar; não afirmar download |
| E | Acesso informado, ainda não confirmado | Acesso em revisão |

A–C representam acesso confirmado a dados. D pode ser útil para consulta e descoberta, mas não prova que o conjunto possa ser baixado ou extraído. E não deve ser anunciado como acesso confirmado.

## 5. Campo `action`

Cada DD deve conter uma ação curta e específica para o destino. O texto da ação e o URL devem ser resolvidos a partir do mesmo registro DD. A interface não deve selecionar uma rota por palavras-chave no nome, nem usar um rótulo genérico que contradiga o destino.

A seleção de uma ação principal segue a prioridade A → B → C → D → E. Quando houver várias rotas da mesma classe, a interface pode usar uma ordem determinística, mantendo todas as formas de acesso na ficha do produto.

## 6. Decisões de classificação da reconciliação

- DD000012 e DD000013 são catálogos genéricos, classe D.
- DD000910 (tabelas estatísticas MapBiomas) permanece classe D até confirmação explícita de exportação; a página oficial apresenta tabelas, mas a opção de exportação não foi confirmada na verificação de 04/12/2026.
- DD000911 (IEDE-MG) permanece E enquanto a disponibilidade atual do download não for confirmada.
- DD000915 é o visualizador Power BI do painel SICAR, classe D.
- DD000916 é o dicionário/documentação do painel SICAR, classe D; não é distribuição de dados.
- DD000912–DD000914 são páginas específicas B que oferecem as versões XLSX, CSV e PDF dos dados BDMG.

A classificação pode mudar somente com evidência e atualização da data de verificação.

## 7. Invariantes e validação

`scripts/validate_access_routes.py` deve garantir:
1. `schema_version=product-distribution-roles-v2`;
2. `identity_key=distribution_id`;
3. uma chave por DD e nenhuma chave por nome textual;
4. ausência de DD faltante ou excedente;
5. papel e classe compatíveis;
6. `action` não vazio;
7. destino HTTPS para classes A–C;
8. regressões explícitas para catálogos D, MapBiomas D, dicionário SICAR D e IEDE E.

O schema JSON define a estrutura; o validador Python verifica também as relações com os CSVs e com `access_routes.json`.
