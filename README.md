# Indicadores de CT&I de Goiás

**Protótipo de portfólio em ciência de dados · Python · Streamlit · dados públicos**

Este estudo exploratório responde: como os dispêndios dos governos estaduais em ciência e tecnologia (C&T) e pesquisa e desenvolvimento (P&D) evoluíram em Goiás e como se comparam aos das demais unidades da federação?

Não se trata de um produto institucional do MCTI ou do Ibict. O protótipo foi desenvolvido com assistência de IA para demonstração técnica; os resultados são calculados a partir de dados publicados, não evidências de experiência institucional anterior.

## Resultados selecionados

| Indicador em Goiás | Resultado em 2023 |
|---|---:|
| Dispêndio em C&T | R$ 463 milhões |
| Dispêndio em P&D | R$ 163 milhões |
| Variação nominal de C&T, 2022–2023 | +38,21% |
| Participação no total publicado do Brasil em C&T | 1,79% |
| P&D em relação a C&T | 35,21% |
| C&T em relação às receitas totais de Goiás | 0,79% |
| Diferença para a média histórica publicada (0,56%) | +0,23 p.p. |
| Posição em C&T nominal entre as 27 UFs | 11ª |

Fonte: edição 2025 de **Indicadores Nacionais de Ciência, Tecnologia e Inovação**, MCTI, tabelas 1.3.2 a 1.3.4. Os valores monetários são nominais e arredondados na publicação. Não se pode interpretar seu crescimento como expansão real, nem inferir causalidade ou eficiência das políticas públicas.

## Fluxo principal: notebooks Jupyter / Google Colab

A análise foi organizada em quatro notebooks didáticos, com células de código pequenas, explicações de metodologia e saídas executadas.

| Ordem | Notebook | Entrega |
|---|---|---|
| 01 | [Aquisição e proveniência](notebooks/01_aquisicao_e_proveniencia.ipynb) | Inventário, leitura e checksum dos snapshots oficiais |
| 02 | [Limpeza e validação](notebooks/02_limpeza_e_validacao.ipynb) | Dados normalizados, tratamento de ausências, auditoria |
| 03 | [Análise exploratória de Goiás](notebooks/03_analise_exploratoria_goias.ipynb) | Séries, estatísticas, ranking e interpretação |
| 04 | [Visualização e reprodutibilidade](notebooks/04_visualizacao_e_reproducibilidade.ipynb) | Três gráficos, exportação e manifesto dos resultados |

### Jupyter local

1. Extraia o ZIP completo em uma pasta.
2. No terminal dessa pasta, crie/ative um ambiente virtual, execute `pip install -r requirements-notebooks.txt` e `jupyter notebook`.
3. Abra os arquivos em `notebooks/`, execute todas as células na ordem 01–04. O código detecta a raiz do projeto.

### Google Colab

Abra cada arquivo `.ipynb` em Colab, mantendo a ordem 01–04. Em cada novo runtime, antes das células do notebook, carregue o **ZIP completo** (não apenas o .ipynb):

```python
from google.colab import files
from zipfile import ZipFile
from pathlib import Path
uploaded = files.upload()  # indicadores_cti_goias_notebooks.zip
zip_path = next(Path(nome) for nome in uploaded if nome.endswith('.zip'))
with ZipFile(zip_path) as z:
    z.extractall('/content/indicadores_cti_goias')
%cd /content/indicadores_cti_goias
```

O pacote contém os CSVs processados e os resultados para uso independente, mas para reproduzir o fluxo completo execute 01–04. Se quiser preservar as mudanças de uma execução para o próximo notebook em runtimes distintos, execute os anteriores no mesmo ambiente ou copie os dados gerados para o Drive e recupere-os antes de continuar. Os notebooks usam pandas e matplotlib; se necessário instale `%pip install pandas matplotlib`. Nenhuma credencial externa é necessária.

## Alternativa: pipeline e dashboard local

Requer Python 3.10+.

```bash
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
python pipeline.py
python -m unittest discover -s tests -v
streamlit run app.py
```

O pipeline e os testes unitários usam apenas a biblioteca padrão; a interface usa Pandas, Plotly e Streamlit. Os dados locais permitem execução sem internet após instalar dependências. Não são exigidas chaves, contas ou dados pessoais.

## Estrutura

```text
notebooks/                 Fluxo principal em quatro notebooks
app.py                    Painel interativo com seleção de UF, ano e indicador
pipeline.py               Parsing, validação, normalização e métricas
data/raw/                 Recorte estruturado das tabelas oficiais publicadas
data/processed/           CSVs gerados, formato longo e percentuais
outputs/indicadores.json  Métricas e auditoria de soma por ano
docs/metodologia.md       Definições, proveniência e limitações
tests/                   Testes de regressão e validação
```

## Arquitetura e metodologia

1. Aquisição: dados tabulares extraídos da edição 2025 do relatório oficial, preservando a notação original.
2. Ingestão: conversão de separadores decimais/milhar, dimensões geográficas e estrutura longa.
3. Qualidade: validação de chaves únicas, cobertura de 27 UFs e o total nacional, anos, números não negativos e tolerância de arredondamento das somas.
4. Análise: variação nominal, participação no total publicado, ranking, composição P&D/C&T e comparação do percentual da receita com média histórica.
5. Disseminação: CSVs, relatório JSON e painel interativo.

[Metodologia e dicionário](docs/metodologia.md) · [Relatório oficial MCTI](https://www.gov.br/mcti/pt-br/acompanhe-o-mcti/indicadores/paginas/publicacoes/arquivos/indicadores_cti_2025.pdf)

Próximos passos: conectar planilhas oficiais quando disponíveis, incorporar deflator do PIB e população com ano-base comum, complementar com patentes, bolsas e bibliometria, e expandir a auditoria de metadados.
