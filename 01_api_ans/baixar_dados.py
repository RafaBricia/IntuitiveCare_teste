import os
import zipfile

PASTA_ZIP = "01_api_ans/dados_zip"
PASTA_EXTRAIDA = "01_api_ans/dados_extraidos"

def extrair_zips():
    arquivos = os.listdir(PASTA_ZIP)

    for nome in arquivos:
        if nome.endswith(".zip"):
            caminho_zip = os.path.join(PASTA_ZIP, nome)

            with zipfile.ZipFile(caminho_zip, 'r') as zip_ref:
                zip_ref.extractall(PASTA_EXTRAIDA)

            print(f"Extraído: {nome}")

if __name__ == "__main__":
    extrair_zips()
