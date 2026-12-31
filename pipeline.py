"""Normalização e validação de indicadores estaduais publicados pelo MCTI."""
import csv
import json
from decimal import Decimal
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parent
YEARS = list(range(2000, 2024))
REGIONS = {
    'Norte': 'AC,Acre;AP,Amapá;AM,Amazonas;PA,Pará;RO,Rondônia;RR,Roraima;TO,Tocantins',
    'Nordeste': 'AL,Alagoas;BA,Bahia;CE,Ceará;MA,Maranhão;PB,Paraíba;PE,Pernambuco;PI,Piauí;RN,Rio Grande do Norte;SE,Sergipe',
    'Centro-Oeste': 'DF,Distrito Federal;GO,Goiás;MT,Mato Grosso;MS,Mato Grosso do Sul',
    'Sudeste': 'ES,Espírito Santo;MG,Minas Gerais;RJ,Rio de Janeiro;SP,São Paulo',
    'Sul': 'PR,Paraná;RS,Rio Grande do Sul;SC,Santa Catarina',
}
UF = {name: (code, region) for region, items in REGIONS.items()
      for code, name in (item.split(',') for item in items.split(';'))}
UF['Total'] = ('BR', 'Brasil')


def number(token):
    """Preserva traço publicado como dado ausente, distinto de zero."""
    token = token.strip()
    if token == '-':
        return None
    result = Decimal(token.replace('.', '').replace(',', '.'))
    if not result.is_finite() or result < 0:
        raise ValueError(f'Número inválido: {token}')
    return float(result)


def read_series(path, metric):
    with path.open(encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f, delimiter=';')
        if reader.fieldnames != ['uf', *map(str, YEARS)]:
            raise ValueError('Cabeçalho inválido')
        rows = list(reader)
    if len(rows) != 28 or {r['uf'] for r in rows} != set(UF):
        raise ValueError('Cobertura ou duplicidade de UF')
    result = []
    for r in rows:
        if None in r or any(v is None for v in r.values()):
            raise ValueError('Linha incompleta')
        code, region = UF[r['uf']]
        for y in YEARS:
            result.append({'uf': code, 'nome': r['uf'] if code != 'BR' else 'Brasil',
                           'regiao': region, 'ano': y, 'indicador': metric,
                           'valor_milhoes_rs_correntes': number(r[str(y)])})
    return result


def read_receita(path):
    with path.open(encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f, delimiter=';'))
    if len(rows) != 27 or {r['uf'] for r in rows} != set(UF) - {'Total'}:
        raise ValueError('Cobertura de receita inválida')
    result = []
    for r in rows:
        code, region = UF[r['uf']]
        actual, average = number(r['2023']), number(r['media_2000_2023'])
        if actual is None or average is None or max(actual, average) > 100:
            raise ValueError('Percentual inválido')
        result.append({'uf': code, 'nome': r['uf'], 'regiao': region,
                       'percentual_2023': actual, 'media_2000_2023': average,
                       'diferenca_pp': round(actual - average, 4)})
    return result


def summary(series, receita):
    index = {(r['uf'], r['ano'], r['indicador']): r['valor_milhoes_rs_correntes'] for r in series}
    if len(index) != 28 * 24 * 2:
        raise ValueError('Chave duplicada ou ausente')
    # As tabelas do relatório arredondam separadamente cada célula.
    # Uma pequena diferença entre soma das UFs e total nacional é esperada.
    discrepancies = []
    for metric in ('C&T', 'P&D'):
        for year in YEARS:
            vals = [index[code, year, metric] for code, _ in UF.values() if code != 'BR']
            total = index['BR', year, metric]
            diff = round(sum(v for v in vals if v is not None) - total, 6)
            discrepancies.append({'ano': year, 'indicador': metric, 'diferenca_milhoes': diff,
                                  'numeros_ausentes': vals.count(None)})
            if abs(diff) > 14:
                raise ValueError(f'Soma diverge além do arredondamento: {metric} {year}: {diff}')
    ct, pd = index['GO', 2023, 'C&T'], index['GO', 2023, 'P&D']
    go22 = index['GO', 2022, 'C&T']
    go_rec = next(r for r in receita if r['uf'] == 'GO')
    return {'observacoes': len(series), 'ufs': 27, 'anos': [2000, 2023],
            'ausentes': sum(r['valor_milhoes_rs_correntes'] is None for r in series),
            'goias_2023': {'ct_milhoes': ct, 'pd_milhoes': pd,
                           'variacao_nominal_ct_2022_2023_pct': (ct/go22-1)*100,
                           'participacao_ct_brasil_pct': 100*ct/index['BR',2023,'C&T'],
                           'pd_sobre_ct_pct': 100*pd/ct,
                           'ct_sobre_receitas_pct': go_rec['percentual_2023'],
                           'diferenca_media_historica_pp': go_rec['diferenca_pp'],
                           'mediana_uf_ct_receitas_pct': median(r['percentual_2023'] for r in receita),
                           'posicao_ct_nominal': 1+sum(index[c,2023,'C&T']>ct for c,_ in UF.values() if c!='BR')},
            'auditoria_somas': discrepancies}


def write_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def run(root=ROOT):
    raw = root/'data/raw'
    series = read_series(raw/'ct.csv','C&T') + read_series(raw/'pd.csv','P&D')
    receita = read_receita(raw/'receita.csv')
    report = summary(series, receita)
    write_csv(root/'data/processed/series.csv', series)
    write_csv(root/'data/processed/receita.csv', receita)
    (root/'outputs').mkdir(exist_ok=True)
    (root/'outputs/indicadores.json').write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    return report


if __name__ == '__main__':
    print(json.dumps(run()['goias_2023'], ensure_ascii=False, indent=2))
