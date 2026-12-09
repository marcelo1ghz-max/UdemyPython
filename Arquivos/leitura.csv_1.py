# LEITURA DE ARQUIVOS CSV 1:

with open("Arquivos/dados/cursos.csv", "r", encoding="utf-8") as file:
    for line in file:
        linha = line.rstrip().split(",")
        print(linha[0], linha[1])