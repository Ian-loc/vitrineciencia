# Rotas de acesso canônicas — access-routes-v1

**Status:** contrato estrutural canônico ativo.  
**Autoridade:** `data/access_routes.json`.  
**Schema:** `schema/access-routes-v1.json`.  
**Atualização:** 4 de dezembro de 2026.

## 1. Problema resolvido

O contrato explicita destinos, alvos e modalidades de acesso. A camada pública não deve inferir o significado de uma URL a partir do domínio ou do nome do provedor.

## 2. Unidade e alvo

Uma rota representa um destino concreto HTTPS ou um estado explícito de acesso sem URL quando a avaliação é E. Cada rota aponta para:
- um recurso catalogado (`target_type=resource`); ou
- uma oferta/produto (`target_type=offering`).

Uma URL pode cumprir mais de um papel; nesse caso existe uma rota com múltiplos `roles`.

## 3. Papéis estruturais

No nível do recurso:
- `direct_data`;
- `data_page`;
- `data_service`;
- `viewer`;
- `unconfirmed_access`;
- `official_site`;
- `access_documentation`.

No nível de offering, `route_type=distribution` identifica a relação estrutural com uma distribuição DD. Isso **não** significa que todo DD seja um download de dados.

## 4. Avaliação A–E da rota principal do recurso

Cada DR possui exatamente uma rota principal:
- A → `direct_data`;
- B → `data_page`;
- C → `data_service`;
- D → `viewer`;
- E → `unconfirmed_access`.

Na baseline candidata de 64 DR: A=2, B=43, C=0, D=15, E=4. Esses valores descrevem a modalidade principal verificada, não qualidade científica. Rotas secundárias podem oferecer outros meios de acesso.

## 5. Identificadores e cardinalidade

- rota principal de recurso: `DR####-ACCESS`;
- rotas secundárias: IDs DR específicos, quando necessários;
- distribuições: preservam `DD######`.

Estado publicado anterior: 59 recursos, 143 rotas de recurso, 33 DD e 176 rotas totais.

Baseline candidata: 64 recursos, 156 rotas de recurso, 43 DD e 199 rotas totais. A migração preserva a identidade dos DD existentes e associa cada DD ao DP correto.

## 6. Papéis funcionais das distribuições

A semântica funcional de cada DD não pertence ao campo estrutural `route_type`. É mantida em `data/product_distribution_roles.json`, sob o contrato `PRODUCT_DISTRIBUTION_ROLE_CONTRACT_V2.md`.

A chave é exclusivamente `distribution_id` (DD######), nunca `distribution_name`. O validador exige cobertura exata de todos os DD canônicos, coerência role/classe e ação pública não vazia.

Classes:
- A: download direto;
- B: página específica com obtenção/exportação explícita;
- C: serviço/API de dados;
- D: visualizador, catálogo, metadados, documentação ou software;
- E: acesso não confirmado.

Catálogo genérico não é classe B por padrão. Dicionário/documentação não é download de dados. Um link E pode ser exibido com aviso, mas não deve ser anunciado como acesso confirmado.

## 7. Campos

Cada rota pode registrar: `route_id`, `record_id`, `target_type`, `target_id`, `route_type`, `roles`, `label`, `url`, `primary`, `access_assessment`, `protocol`, `format`, `tool`, `free_download`, `authentication_required`, `access_conditions`, `license`, `attribution_required`, `subset_support`, `notes`, `verified_at`, `status` e `source`.

Campos podem ser nulos quando não aplicáveis ou não confirmados. URL presente deve ser HTTPS.

## 8. Autoridades complementares

- `data/access_routes.json`: estrutura, destino e relação de acesso;
- `data/product_distribution_roles.json`: papel funcional e classe A–E de cada DD;
- `data/static_core_51_access_audit.json` e `data/post_core_access_audit.json`: avaliação da rota principal de cada DR.

As referências científicas e fontes de verificação permanecem em `references`, não em `access_routes`.

## 9. Validação

`scripts/validate_access_routes.py` exige:
- IDs únicos e cobertura exata dos DR e DD;
- uma rota principal por DR;
- classe e route_type principais coerentes com as auditorias;
- rotas DD apontando para o DP e DR corretos;
- atributos das rotas iguais aos CSV canônicos;
- papéis funcionais DD indexados por ID, cobrindo exatamente 43 distribuições na baseline candidata;
- classe funcional compatível com o papel e ação pública explícita;
- destinos A–C em HTTPS;
- ausência de referências/evidências dentro de rotas de acesso.

## 10. Relação com o Integration Registry

Access route responde: **onde e de que forma o visitante acessa o recurso ou produto?**

Integration Registry responderá: **como a Vitrine consulta tecnicamente um provedor para verificar ou atualizar metadados?**

Um endpoint pode aparecer nos dois contextos, mas os papéis não são equivalentes. O Integration Registry e o harvesting vêm depois da consolidação do catálogo e não integram esta entrega.
