import pandas as pd

dados = pd.read_excel("Dados_lm.xlsx")
info = pd.read_excel("Info Colaborador.xlsx")

dados.columns = dados.columns.str.strip()
info.columns = info.columns.str.strip()

df = dados.merge(
    info,
    left_on="Código entregador",
    right_on="Número de funcionário",
    how="left"
)

# 🔥 CORREÇÃO PRINCIPAL
df["Horário da entrega"] = pd.to_datetime(df["Horário da entrega"]).dt.date

# (opcional mas recomendado)
df["Responsável pela entrega"] = df["Responsável pela entrega"].str.strip().str.upper()

relatorio = df.groupby(
    [
        "Horário da entrega",
        "Código da base de entrega",
        "Base de entrega",
        "Cidade Destino",
        "Responsável pela entrega",
        "CNPJ"
    ],
    as_index=False
).agg(
    id_motorista_LM=("CNPJ", "sum"),
    Frete_Total=("Valor da conta", "sum"),
    SomaDevalor_pacote_2=("Valor Mercadoria", "sum"),
    Qt_Pacotes=("Número de pedido JMS", "count"),
    Peso_Total=("Peso cobrável", "sum")
)

relatorio = relatorio.rename(columns={
    "Horário da entrega": "Data_Entrega",
    "Código da base de entrega": "cod_base",
    "Base de entrega": "base",
    "Cidade Destino": "Cidade_destino",
    "Responsável pela entrega": "motorista_lm",
    "CNPJ": "CNPJ"
})

relatorio.to_excel("relatorio_lm_python.xlsx", index=False)

print("✅ Relatório gerado com sucesso!")