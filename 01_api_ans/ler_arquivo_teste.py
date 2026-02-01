import pandas as pd

# ajuste o nome do arquivo conforme o que você tem
CAMINHO_ARQUIVO = "dados_extraidos/3T2025.csv"

df = pd.read_csv(CAMINHO_ARQUIVO, sep=';', encoding='latin1')

print("Colunas do arquivo:")
print(df.columns)

print("\nPrimeiras linhas:")
print(df.head())
