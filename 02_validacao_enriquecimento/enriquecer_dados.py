import pandas as pd
import zipfile
import os
import requests
import unicodedata

URL_ZIP = "https://dadosabertos.ans.gov.br/FTP/PDA/operadoras_de_plano_de_saude_ativas/Operadoras_Ativas.zip"
URL_CSV = "https://dadosabertos.ans.gov.br/FTP/PDA/operadoras_de_plano_de_saude_ativas/Operadoras_Ativas.csv"

PASTA = "operadoras"
ZIP_PATH = os.path.join(PASTA, "operadoras.zip")
CSV_PATH = os.path.join(PASTA, "Operadoras_Ativas.csv")


def garantir_pasta():
    if not os.path.exists(PASTA):
        os.mkdir(PASTA)


def baixar_arquivo(url, destino):
    r = requests.get(url, timeout=30)
    r.raise_for_status()
    with open(destino, "wb") as f:
        f.write(r.content)


def preparar_operadoras():
    garantir_pasta()

    print("Baixando ZIP das operadoras...")
    baixar_arquivo(URL_ZIP, ZIP_PATH)

    try:
        with zipfile.ZipFile(ZIP_PATH, "r") as zip_ref:
            arquivos = zip_ref.namelist()
            csvs = [a for a in arquivos if a.lower().endswith(".csv")]

            if not csvs:
                raise Exception("Nenhum CSV encontrado no ZIP.")

            csv_nome = csvs[0]
            zip_ref.extract(csv_nome, PASTA)

            caminho_extraido = os.path.join(PASTA, csv_nome)
            os.rename(caminho_extraido, CSV_PATH)

        print("CSV de operadoras extraído com sucesso.")

    except zipfile.BadZipFile:
        raise RuntimeError("Arquivo baixado não é um ZIP válido.")


def normalizar_colunas(df):
    novas_colunas = []
    for col in df.columns:
        col = unicodedata.normalize("NFKD", col)
        col = col.encode("ASCII", "ignore").decode("utf-8")
        col = col.upper().replace(" ", "_")
        novas_colunas.append(col)

    df.columns = novas_colunas
    return df


def enriquecer():
    df_despesas = pd.read_csv("despesas_consolidadas.csv")
    df_operadoras = pd.read_csv(CSV_PATH, sep=";", encoding="latin1")

    df_operadoras = normalizar_colunas(df_operadoras)

    colunas_necessarias = [
        "REGISTRO_ANS",
        "RAZAO_SOCIAL",
        "MODALIDADE",
        "UF"
    ]

    df_operadoras = df_operadoras[colunas_necessarias]

    df_final = df_despesas.merge(
        df_operadoras,
        left_on="REG_ANS",
        right_on="REGISTRO_ANS",
        how="left"
    )

    df_final.to_csv("despesas_enriquecidas.csv", index=False)
    print("Arquivo despesas_enriquecidas.csv criado com sucesso.")


if __name__ == "__main__":
    preparar_operadoras()
    enriquecer()
