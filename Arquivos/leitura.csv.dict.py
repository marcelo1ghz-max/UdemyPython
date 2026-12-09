# LEITURA DE ARQUIVOS CSV COMO DICIONÁRIOS:

cursos = []

with open("Arquivos/dados/cursos.csv", "r", encoding="utf-8") as file:
    for line in file:
        linguagem, categoria = line.rstrip().split(",")
        curso = {}
        curso["language"] = linguagem
        curso["category"] = categoria
        cursos.append(curso)

print("\nDICIONÁRIOS DE CURSOS:")
print("---------------------------------------------------\n")
print(cursos)
print("\n---------------------------------------------------\n")

for curso in cursos:
    print(f"{curso['language']}-{curso['category']}")
print("---------------------------------------------------")