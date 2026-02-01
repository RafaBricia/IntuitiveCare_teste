import pandas as pd

CAMINHO_ARQUIVO = "dados_extraidos/3T2025.csv"

df = pd.read_csv(CAMINHO_ARQUIVO, sep=';', encoding='latin1')

# transformar valores numéricos (vírgula → ponto)
df["VL_SALDO_INICIAL"] = (
    df["VL_SALDO_INICIAL"]
    .str.replace(",", ".", regex=False)
    .astype(float)
)

df["VL_SALDO_FINAL"] = (
    df["VL_SALDO_FINAL"]
    .str.replace(",", ".", regex=False)
    .astype(float)
)

# calcular despesa
df["VALOR_DESPESA"] = df["VL_SALDO_FINAL"] - df["VL_SALDO_INICIAL"]

# selecionar apenas o necessário
df_final = df[
    ["DATA", "REG_ANS", "CD_CONTA_CONTABIL", "DESCRICAO", "VALOR_DESPESA"]
]

print(df_final.head())
