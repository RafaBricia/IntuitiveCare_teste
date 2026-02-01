import os

PASTA_EXTRAIDA = "dados_extraidos"

def listar_arquivos():
    arquivos = os.listdir(PASTA_EXTRAIDA)

    print("Arquivos encontrados:")

    for arquivo in arquivos:
        print("-", arquivo)

if __name__ == "__main__":
    listar_arquivos()
