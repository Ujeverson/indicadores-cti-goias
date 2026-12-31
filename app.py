"""Painel exploratório de C&T e P&D em valores correntes."""
import pandas as pd
import streamlit as st
import plotly.express as px
from pipeline import ROOT, run

st.set_page_config(page_title="Indicadores de CT&I | Goiás", layout="wide")
st.title("Indicadores de CT&I | Goiás")
st.caption("Protótipo de portfólio · Fonte: MCTI, Indicadores Nacionais de CT&I 2025 · 2000–2023")
st.warning("Valores monetários nominais, não deflacionados. Diferenças entre anos não representam crescimento real.")
@st.cache_data
def load():
    run()
    return (pd.read_csv(ROOT/'data/processed/series.csv'),
            pd.read_csv(ROOT/'data/processed/receita.csv'))
df, rec = load()
valor = 'valor_milhoes_rs_correntes'
states = df[df.uf != 'BR']
metric = st.sidebar.radio("Indicador", ['C&T','P&D'])
year = st.sidebar.slider("Ano da comparação", 2000, 2023, 2023)
choices = sorted(states.uf.unique())
selected = st.sidebar.multiselect("UFs na série temporal", choices, default=['GO','DF','MT','MS'])
subset = states[(states.indicador==metric)&(states.ano==year)].dropna(subset=[valor]).sort_values(valor,ascending=False)
go = subset[subset.uf=='GO']
national = df[(df.uf=='BR')&(df.ano==year)&(df.indicador==metric)][valor].iloc[0]
a,b,c=st.columns(3)
if not go.empty:
    v=go[valor].iloc[0]
    a.metric(f"Goiás · {metric}", f"R$ {v:,.2f} mi")
    b.metric("Participação no total publicado", f"{100*v/national:.2f}%")
    c.metric("Posição entre UFs com dado", f"{1+int((subset[valor]>v).sum())}ª / {len(subset)}")
else:
    a.metric("Goiás", "Não disponível")
st.subheader("Evolução nominal")
trend=states[(states.uf.isin(selected))&(states.indicador==metric)]
st.plotly_chart(px.line(trend,x='ano',y=valor,color='uf',markers=True,
                       labels={valor:'R$ milhões correntes','ano':'Ano','uf':'UF'}),use_container_width=True)
st.subheader(f"Comparação entre UFs · {year}")
subset=subset.assign(destaque=subset.uf.map(lambda u:'Goiás' if u=='GO' else 'Demais UFs'))
st.plotly_chart(px.bar(subset.sort_values(valor),x=valor,y='nome',color='destaque',orientation='h',
                      labels={valor:'R$ milhões correntes','nome':'UF','destaque':''},
                      color_discrete_map={'Goiás':'#11856d','Demais UFs':'#7087a3'},height=700),use_container_width=True)
st.subheader("C&T como proporção da receita total dos estados · 2023")
st.plotly_chart(px.scatter(rec,x='media_2000_2023',y='percentual_2023',text='uf',color='regiao',
               labels={'media_2000_2023':'Média 2000–2023 (%)','percentual_2023':'2023 (%)','regiao':'Região'}),use_container_width=True)
st.caption("Percentuais e médias publicados na tabela 1.3.4; não são recalculados a partir dos valores monetários arredondados.")
with st.expander("Dados e metodologia"):
    st.dataframe(subset[['uf','nome','regiao',valor]], hide_index=True)
    st.download_button("Baixar série completa",df.to_csv(index=False),"series.csv","text/csv")
    st.markdown("[Relatório oficial MCTI 2025, tabelas 1.3.2 a 1.3.4](https://www.gov.br/mcti/pt-br/acompanhe-o-mcti/indicadores/paginas/publicacoes/arquivos/indicadores_cti_2025.pdf)")
    st.markdown("C&T agrega P&D e atividades científicas e técnicas correlatas (ACTC). Traços da fonte são mantidos como ausentes, não convertidos a zero. O total Brasil é o publicado, não a soma dos valores arredondados.")
