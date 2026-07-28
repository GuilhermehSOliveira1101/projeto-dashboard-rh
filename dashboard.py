import streamlit as st
import pandas as pd
import plotly.express as px

st.markdown("""
<style>
.card {
    height: 110px;
    border-radius: 10px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    font-weight: bold;
    margin-bottom: 10px;
}

.card-total {
     background-color: #374151;
     color: white;
}

.card-ativo {
    background-color: #dbeafe;
    color: #1d4ed8;
}

.card-desligado {
    background-color: #fee2e2;
    color: #dc2626;
}

.card-salario {
    background-color: #dcfce7;
    color: #166534;
}

.card-turnover {
    background-color: #fef3c7;
    color: #92400e;
}
</style>
""", unsafe_allow_html=True)

# ======================
# Funções
# ======================

def carregar_dados(caminho):
    return pd.read_csv(caminho)

def total_funcionarios(df):
    return len(df)

def funcionarios_ativos(df):
    return len(df[df["status"] == "Ativo"])

def funcionarios_desligados(df):
    return len(df[df["status"] == "Desligado"])

def salario_medio(df):
    return round(df["salario"].mean(), 2)

def turnover(df):

    desligados = len(
        df[df["status"] == "Desligado"]
    )

    total = len(df)

    if total == 0:
        return 0

    return round(
        (desligados / total) * 100,
        2
    )

def funcionarios_por_departamento(df):
    return df["departamento"].value_counts()

# ======================
# Dados
# ======================

df = carregar_dados("dados/funcionarios.csv")
departamentos = ["Todos"] + sorted(
    df["departamento"].unique().tolist()
)


def funcionarios_por_status(df):
    return df["status"].value_counts()

# ======================
# Dashboard
# ======================

st.title("📊 Dashboard RH")

st.caption(
    "Dashboard de Indicadores de Recursos Humanos desenvolvido com Python, Pandas, Streamlit e Plotly."
)

departamento_selecionado = st.selectbox(
    "Selecione o Departamento",
    departamentos
)


if departamento_selecionado != "Todos":
    df = df[
        df["departamento"] ==
        departamento_selecionado
    ]

dados_departamentos = funcionarios_por_departamento(df)

status = funcionarios_por_status(df)

st.divider()

col1, col2, col3, col4, col5 = st.columns([1.5,1,1,2,2])

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.markdown(
        f"""
        <div class="card card-total">
            <div style="font-size:16px;">Funcionários</div>
            <div style="font-size:28px;">{total_funcionarios(df)}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        f"""
        <div class="card card-ativo">
            <div style="font-size:16px;">Ativos</div>
            <div style="font-size:28px;">{funcionarios_ativos(df)}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col3:
    st.markdown(
        f"""
        <div class="card card-desligado">
            <div style="font-size:16px;">Desligados</div>
            <div style="font-size:28px;">{funcionarios_desligados(df)}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col4:
    st.markdown(
        f"""
        <div class="card card-salario">
            <div style="font-size:16px;">Salário Médio</div>
            <div style="font-size:28px;">R$ {salario_medio(df):,.0f}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col5:
    st.markdown(
        f"""
        <div class="card card-turnover">
            <div style="font-size:16px;">Turnover</div>
            <div style="font-size:28px;">{turnover(df)}%</div>
        </div>
        """,
        unsafe_allow_html=True
    )

col_graf1, col_graf2 = st.columns(2)

with col_graf1:

    st.subheader("Funcionários por Departamento")

    fig = px.bar(
        x=dados_departamentos.index,
        y=dados_departamentos.values,
        labels={
            "x": "Departamento",
            "y": "Quantidade"
        }
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with col_graf2:

    st.subheader("Distribuição por Status")

    fig_pizza = px.pie(
        values=status.values,
        names=status.index,
        hole=0.4
    )

    st.plotly_chart(
        fig_pizza,
        use_container_width=True
    )

    st.divider()

st.subheader("📋 Funcionários")

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)
