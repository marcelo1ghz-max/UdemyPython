# LEITURA DE ARQUIVOS CSV 2:

with open("Arquivos/dados/cursos.csv", "r", encoding="utf-8") as file:
    for line in file:
        linguagem, categoria = line.rstrip().split(",")
        print(f"{linguagem}->{categoria}")