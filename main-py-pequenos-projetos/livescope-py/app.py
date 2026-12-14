import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="LiveScope AI", page_icon="📡", layout="wide")

st.title("LiveScope AI")
st.caption("Inteligência operacional para eventos esportivos ao vivo · demonstração com dados sintéticos")

data_path = Path(__file__).parent / "data" / "event_metrics.csv"
df = pd.read_csv(data_path)

st.info("Cenário inteiramente fictício. Os dados não representam operações, clientes ou sistemas reais da LiveMode.")

# Derived indicators are calculated deterministically in Python.
df["latency_change"] = df["avg_latency_sec"].diff()
df["errors_change"] = df["playback_errors_pct"].diff()
df["viewers_change_pct"] = df["concurrent_viewers"].pct_change() * 100

peak_idx = df["playback_errors_pct"].idxmax()
peak = df.loc[peak_idx]
first = df.iloc[0]
last = df.iloc[-1]

c1, c2, c3, c4 = st.columns(4)
c1.metric("Pico de audiência", f'{df["concurrent_viewers"].max()/1_000_000:.2f} mi')
c2.metric("Maior latência", f'{df["avg_latency_sec"].max():.2f} s')
c3.metric("Pico de erros", f'{df["playback_errors_pct"].max():.2f}%')
c4.metric("Custo final", f'R$ {last["infra_cost_brl"]:,.0f}'.replace(",", "."))

st.subheader("Evolução durante o evento")
tab1, tab2, tab3 = st.tabs(["Audiência", "Qualidade", "Custos"])
with tab1:
    fig = px.line(df, x="timestamp", y="concurrent_viewers", markers=True,
                  labels={"timestamp":"Horário", "concurrent_viewers":"Espectadores simultâneos"},
                  title="Audiência simultânea")
    st.plotly_chart(fig, use_container_width=True)
with tab2:
    q = df.melt(id_vars="timestamp", value_vars=["avg_latency_sec", "playback_errors_pct"],
                var_name="indicador", value_name="valor")
    q["indicador"] = q["indicador"].map({"avg_latency_sec":"Latência (s)", "playback_errors_pct":"Erros (%)"})
    fig = px.line(q, x="timestamp", y="valor", color="indicador", markers=True,
                  labels={"timestamp":"Horário", "valor":"Valor", "indicador":"Indicador"},
                  title="Indicadores de qualidade")
    st.plotly_chart(fig, use_container_width=True)
with tab3:
    fig = px.line(df, x="timestamp", y="infra_cost_brl", markers=True,
                  labels={"timestamp":"Horário", "infra_cost_brl":"Custo acumulado (R$)"},
                  title="Custo acumulado de infraestrutura")
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Leitura operacional")
st.write(
    f'Entre {first["timestamp"]} e {last["timestamp"]}, a audiência passou de '
    f'{first["concurrent_viewers"]:,} para {last["concurrent_viewers"]:,} espectadores. '
    f'A latência atingiu {df["avg_latency_sec"].max():.2f} s e os erros chegaram a '
    f'{df["playback_errors_pct"].max():.2f}%.'.replace(",", ".")
)
st.warning(
    f'Maior taxa de erros registrada às {peak["timestamp"]}: '
    f'{peak["playback_errors_pct"]:.2f}%, com latência de {peak["avg_latency_sec"]:.2f} s '
    f'e audiência de {peak["concurrent_viewers"]:,}.'.replace(",", ".")
)

# A structured prompt lets the user demonstrate the AI interpretation without claiming API integration.
summary = f"""
Você é um analista de operações de streaming. Interprete somente os dados abaixo.
Não invente métricas nem afirme causalidade. Separe fatos, hipóteses e recomendações.
Evento: {first['event_name']}
Período: {first['timestamp']}–{last['timestamp']}
Audiência inicial/final: {first['concurrent_viewers']} / {last['concurrent_viewers']}
Latência máxima: {df['avg_latency_sec'].max():.2f} segundos
Erros máximos: {df['playback_errors_pct'].max():.2f}%
Custo acumulado final: R$ {last['infra_cost_brl']:.2f}
Maior taxa de erros: {peak['playback_errors_pct']:.2f}% às {peak['timestamp']}
Responda em: (1) resumo executivo; (2) fatos observados; (3) hipóteses que precisam de validação;
(4) três verificações prioritárias; (5) limitações da análise.
"""
st.subheader("Camada de IA — prompt de análise")
st.caption("O protótipo prepara o contexto com métricas calculadas em Python. A interpretação por LLM é demonstrada separadamente, sem integração automática nesta versão.")
st.code(summary.strip(), language="text")
st.download_button("Baixar dados de demonstração (CSV)", df.to_csv(index=False).encode("utf-8"),
                   file_name="event_metrics.csv", mime="text/csv")
with st.expander("Visualizar dados utilizados"):
    st.dataframe(df, use_container_width=True)
