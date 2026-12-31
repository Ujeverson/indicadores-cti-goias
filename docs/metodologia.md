# Metodologia, proveniência e dicionário

## Fonte e escopo

Ministério da Ciência, Tecnologia e Inovação (MCTI). Indicadores Nacionais de Ciência, Tecnologia e Inovação 2025, Coordenação de Indicadores de Ciência e Tecnologia (COICT) – CGDI/DGIT/SEXEC/MCTI. [Relatório oficial](https://www.gov.br/mcti/pt-br/acompanhe-o-mcti/indicadores/paginas/publicacoes/arquivos/indicadores_cti_2025.pdf).

- [Tabela 1.3.2, p.42](https://www.gov.br/mcti/pt-br/acompanhe-o-mcti/indicadores/paginas/publicacoes/arquivos/indicadores_cti_2025.pdf#page=42): dispêndios em C&T, milhões de reais correntes, 2000–2023.
- Tabela 1.3.3: dispêndios em P&D, mesmas unidades e período; total nacional separado de cada UF.
- [Tabela 1.3.4, p.47](https://www.gov.br/mcti/pt-br/acompanhe-o-mcti/indicadores/paginas/publicacoes/arquivos/indicadores_cti_2025.pdf#page=47): percentual C&T/receitas totais em 2023 e média 2000–2023.
- [Tabela detalhada 2.3.4 oficial](https://www.gov.br/mcti/pt-br/acompanhe-o-mcti/indicadores/paginas/recursos-aplicados/governos-estaduais/arquivos/tab_02_03_04_e_2023.pdf/@@download/file): referência complementar, não usada nos cálculos.

O download direto do PDF retornou HTTP 404 na execução de 30/12/2026; foi utilizada a extração textual indexada do relatório oficial, com os 28 registros por tabela temporal e 27 registros para a tabela de receitas. Os snapshots locais delimitados por ponto e vírgula mantêm os valores publicados na extração, com os nomes truncados de RN e MS normalizados por identificação inequívoca na lista de UFs. Não há atualização automática a partir do portal; o pipeline é reproduzível a partir desses snapshots, não uma promessa de download ao vivo. A fonte pode sofrer revisões futuras; os resultados não são apresentados como os mais recentes de qualquer edição posterior.

## Dicionário

| Campo | Significado |
|---|---|
| uf | Sigla IBGE da UF; BR identifica o total publicado dos governos estaduais |
| nome | Nome da UF ou Brasil |
| regiao | Região geográfica oficial; Brasil para total |
| ano | Ano observado (2000–2023) |
| indicador | C&T: ciência e tecnologia; P&D: pesquisa e desenvolvimento |
| valor_milhoes_rs_correntes | Valor publicado em milhões de reais correntes; vazio quando traço de origem |
| percentual_2023 | Percentual publicado de C&T sobre receitas totais |
| media_2000_2023 | Média histórica publicada da proporção C&T/receitas |
| diferenca_pp | Diferença aritmética entre percentual de 2023 e média histórica, pontos percentuais |

## Definições e cuidados

C&T compreende P&D e atividades científicas e técnicas correlatas (ACTC). A parcela P&D/C&T não mede inovação ou produtividade. O total BR representa o agregado dos governos estaduais, não o gasto público e privado integral do país. Ranking é por valor nominal e considera somente observações disponíveis; empates recebem a mesma posição por competição.

A publicação usa arredondamento diferenciado para números pequenos; por isso, a soma de valores arredondados por UF pode divergir do total publicado. O relatório de auditoria registra a diferença, com limite de 14 milhões (0,5 milhão × 28 valores) para os 28 registros arredondados. O traço da fonte é registrado como ausência, sem imputação; zero explícito permanece zero. Resultados de participações usam o total nacional publicado, e não soma recalculada. Despesas em reais correntes não são comparáveis como poder de compra ao longo do tempo. Percentuais de receita não são derivados das tabelas monetárias e não são percentuais sobre PIB. Não há dados pessoais nem microdados.

Este é um protótipo assistido por IA, com fontes e verificações descritas; a conferência visual do PDF completo e atualização para edição posterior ainda devem ser realizadas por quem mantém o projeto.

## Validação dos notebooks

Os quatro notebooks foram validados estruturalmente com `nbformat` e todas as 22 células de código foram executadas em processos IPython separados, na ordem 01–04, a partir de uma cópia limpa contendo apenas as fontes brutas e o pipeline. Os resultados e três gráficos foram persistidos nos notebooks e em outputs. A execução automatizada via socket de kernel Jupyter foi impedida pelas restrições do ambiente (TCP e IPC), por isso não se afirma teste do serviço Jupyter/Colab completo. As células foram executadas com sucesso, sem erros. O dashboard opcional também passou nos testes AppTest.
