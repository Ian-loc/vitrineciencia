# Atualização de evidências de Lavras — 08/12/2026

## Escopo público

Recurso didático derivado de dados de controle de qualidade; não é publicação do manuscrito em preparação, resultado inferencial ou aprovação científica da amostra. Nenhuma geometria candidata, tabela bruta privada, autoria provisória ou link privado é incorporado ao site. A origem fica registrada na gestão do projeto. Os mapas municipais auditados anteriormente permanecem inalterados.

## Evidências verificadas

- Manuscrito de trabalho v0.4: plano da investigação ampliada, não submissão.
- Piloto V4.4.4, registro de gate: 54 registros, 27 unidades com qualidade estática, 44 registros Landsat aprovados, 54 por suporte Sentinel-2, 22 pares conjuntos; concordância QA Landsat registrada, desvio máximo de cobertura 0.0. Trata-se de controle de integração, não validação de conclusões ecológicas.
- Triagem V4.4.4, execução 20261208T000300-0300: 2.127 IDs únicos, 18 janelas por ID, 38.286 registros sem duplicação por ID/ano/estação. Período 2018–2026, duas janelas anuais.
- Arquivos de origem: 20261208T000300-0300_qa_candidatos.csv (MD5 8643185b49f3c08648b57a2b8025649d) e 20261208T000300-0300_elegibilidade.csv (MD5 7ad2ce91d0db7dfbd0e75d1223408f36). Hashes conferidos com metadados Drive.
- Recálculo: pivotar valid_fraction >= 0.8 por candidato, ano, estação; contar os anos em que ambas as estações passam; elegível se >=7 dos nove anos e 18 registros presentes. Concordância integral com n_pairs_pass e eligible exportados. Distribuição: 576 candidatos com 0 pares, 18 com 8, 1.533 com 9; total 1.551 elegíveis (72,9196%). Não confundir essa proporção de candidatos com cobertura municipal.
- Comparação de delineamentos V4.4.5 (design_comparison.json): 12/24/36/48 candidatos completos, pool 1.546, status awaiting_scientific_review. CSVs de cada conjunto conferidos: IDs únicos, aninhamento, cotas por estrato, flags static_pass/eligible e área de 10 ha (precisão numérica). Não certificada a distância geográfica ou geometria nesta revisão; nenhuma seleção definitiva. A série ampliada e inferências ecológicas não foram localizadas na inspeção.
- SHA256 dos CSVs de delineamento: 12 5561af6099c6688492a92877a345c327d63076b57402a68fae1fbcf811fee3ee; 24 a624162964c10888f982f8a32470c230934467b88b4626d98a4447ebba21d76a; 36 6020297be1c720e8fa58a94d55ed491bb3d12b8a25f4bcffb8b411c605a6696a; 48 d3817f2dbd4cf7504e58cd5419527b37d9b42d67f1a7e0f229bbd7a50ee640a9.

## Decisão editorial

Preservar a etapa 03 centrada no fenômeno observado e nas pranchas reais. Inserir nela apenas o convite a investigar a persistência temporal; colocar o exemplo agregado de qualidade e a distinção entre dados e hipóteses na página complementar. Não transformar o site em painel interno de desenvolvimento. Não divulgar resultados ecológicos ainda não disponíveis; não ampliar o catálogo por este incremento. As fontes adicionais são apresentadas como instrumentos para a pergunta, não como prova de mecanismos.
