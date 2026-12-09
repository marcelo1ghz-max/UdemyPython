# LEITURA DE ARQUIVOS CSV COMO DICIONÁRIOS COM O MÓDULO CSV:

import csv

cursos = []

with open("Arquivos/dados/cursos.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        cursos.append({
            "language": row["language"],
            "category": row["category"]
        })

print("\nDICIONÁRIOS DE CURSOS:")
print("---------------------------------------------------\n")
print(cursos)
print("\n---------------------------------------------------\n")