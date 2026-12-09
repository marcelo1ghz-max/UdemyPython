# ESCRITA EM ARQUIVOS CSV E UTILIZAÇÃO DO MÓDULO CSV:

import csv

linguagem = input("Informe o nome da linguagem de programação:\n")
categoria = input("Informe a categoria da linguagem de programação:\n")

with open("Arquivos/dados/cursos.csv", "a", encoding="utf-8") as file:
    writer = csv.writer(file, lineterminator="\n")
    writer.writerow([linguagem, categoria])