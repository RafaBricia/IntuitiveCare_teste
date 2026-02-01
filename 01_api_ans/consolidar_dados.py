import pandas as pd

CAMINHO_ARQUIVO = "dados_extraidos/3T2025.csv"

df = pd.read_csv(CAMINHO_ARQUIVO, sep=';', encoding='latin1')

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

df["VALOR_DESPESA"] = df["VL_SALDO_FINAL"] - df["VL_SALDO_INICIAL"]

df_consolidado = (
    df.groupby(["REG_ANS", "DATA"], as_index=False)["VALOR_DESPESA"]
      .sum()
)

print(df_consolidado.head())

df_consolidado.to_csv(
    "../02_validacao_enriquecimento/despesas_consolidadas.csv",
    index=False
)

print("Arquivo salvo com sucesso.")