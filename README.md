# 📊 Dashboard RH

## Preview do Dashboard

![Dashboard RH](imagens/dashboard.png)

Dashboard interativo desenvolvido em Python para acompanhamento de indicadores de Recursos Humanos.

## Objetivo

O projeto tem como objetivo demonstrar habilidades em análise de dados, manipulação de informações com Pandas e construção de dashboards interativos utilizando Streamlit e Plotly.

## Tecnologias Utilizadas

* Python
* Pandas
* Streamlit
* Plotly

## Indicadores Monitorados

* Total de Funcionários
* Funcionários Ativos
* Funcionários Desligados
* Salário Médio
* Turnover

## Funcionalidades

* Filtro por departamento
* KPIs dinâmicos
* Gráfico de funcionários por departamento
* Gráfico de distribuição por status
* Tabela interativa de funcionários

## Estrutura do Projeto

```text
projeto-dashboard-rh/
│
├── dashboard.py
├── requirements.txt
├── README.md
├── dados/
│   └── funcionarios.csv
└── imagens/
    └── dashboard.png
```

## Como Executar

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute o dashboard:

```bash
python -m streamlit run dashboard.py
```

## Autor

Projeto desenvolvido para fins de estudo e composição de portfólio.
