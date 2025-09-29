
import streamlit as st
import math

st.set_page_config(page_title="À vista vs Parcelado", page_icon="💸")

st.title("💸 Vale a pena pagar à vista ou parcelar?")
st.write(
    "Compare o **valor à vista** com o **valor presente** das parcelas, "
    "considerando a sua taxa de rendimento (oportunidade) ao mês."
)

with st.sidebar:
    st.header("Parâmetros")
    preco_avista = st.number_input("Preço à vista (R$)", min_value=0.0, value=1000.0, step=50.0, format="%.2f")
    entrada = st.number_input("Entrada (R$) — opcional", min_value=0.0, value=0.0, step=50.0, format="%.2f")
    n_parc = st.number_input("Número de parcelas", min_value=0, value=10, step=1)
    valor_parcela = st.number_input("Valor de cada parcela (R$)", min_value=0.0, value=120.0, step=10.0, format="%.2f")
    taxa_tipo = st.selectbox("Tipo de taxa informada", ["% ao mês (a.m.)", "% ao ano (a.a.)"])
    taxa_input = st.number_input("Taxa de rendimento dos seus investimentos(%)", min_value=0.0, value=1.5, step=0.1, format="%.4f")

def efetiva_mensal(taxa_input, tipo):
    if tipo.startswith("% ao mês"):
        return taxa_input / 100.0
    # entrada foi taxa anual -> cálculo da taxa mensal equivalente
    return (1 + taxa_input/100.0) ** (1/12) - 1

i = efetiva_mensal(taxa_input, taxa_tipo)

def pv_parcelas(valor, n, i, entrada=0.0):
    pv = entrada
    inicio = 1
    for t in range(inicio, n + inicio):
        pv += valor / ((1 + i) ** t)
    return pv

pv = pv_parcelas(valor_parcela, n_parc, i, entrada=entrada)

col1, col2, col3 = st.columns(3)
col1.metric("Preço à vista", f"R$ {preco_avista:,.2f}".replace(",", "X").replace(".", ",").replace("X","."))
col2.metric("Valor presente das parcelas", f"R$ {pv:,.2f}".replace(",", "X").replace(".", ",").replace("X","."))
diff = pv - preco_avista
col3.metric("Diferença (PV - à vista)", f"R$ {diff:,.2f}".replace(",", "X").replace(".", ",").replace("X","."))

st.subheader("Recomendação")
if pv < preco_avista - 1e-8:
    st.success("✅ **Parcelar** é financeiramente melhor (VP das parcelas é menor que o preço à vista).")
elif pv > preco_avista + 1e-8:
    st.info("💡 **Pagar à vista** é financeiramente melhor (VP das parcelas é maior que o preço à vista).")
else:
    st.warning("⚖️ Indiferente nas condições atuais (valores praticamente iguais).")

st.divider()

st.caption("Aviso: este é um modelo educacional simplificado; não considera tarifas, impostos, risco, atrasos, seguros, etc.")
