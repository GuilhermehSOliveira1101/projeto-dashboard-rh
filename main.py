import pandas as pd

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
    desligados = len(df[df["status"] == "Desligado"])
    total = len(df)
    return round((desligados / total) * 100, 2)

def funcionarios_por_departamento(df):
    return df["departamento"].value_counts()
def salario_medio_por_departamento(df):
    return df.groupby("departamento")["salario"].mean()

def resumo_departamentos(df):

    return df.groupby("departamento").agg({
        "id": "count",
        "salario": "mean"
    })



df = carregar_dados("dados/funcionarios.csv")

print("Total:", total_funcionarios(df))
print("Ativos:", funcionarios_ativos(df))
print("Desligados:", funcionarios_desligados(df))
print("Salário Médio: R$", salario_medio(df))
print("Turnover:", turnover(df), "%")

print("\nFuncionários por departamento:")
print(funcionarios_por_departamento(df))

print("\nSalário médio por departamento:")
print(salario_medio_por_departamento(df))

print("\nResumo dos departamentos:")
print(resumo_departamentos(df))