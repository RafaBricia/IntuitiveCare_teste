import pandas as pd

CAMINHO_ARQUIVO = "despesas_consolidadas.csv"

def validar_dados():
    df = pd.read_csv(CAMINHO_ARQUIVO)

    print("Total de registros:", len(df))

    # valores negativos ou zerados
    valores_invalidos = df[df["VALOR_DESPESA"] <= 0]
    print("Registros com valor inválido:", len(valores_invalidos))

    # REG_ANS vazio ou nulo
    reg_ans_nulo = df[df["REG_ANS"].isna()]
    print("REG_ANS nulo:", len(reg_ans_nulo))

if __name__ == "__main__":
    validar_dados()
