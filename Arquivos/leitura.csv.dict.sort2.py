# LEITURA DE ARQUIVOS CSV COMO DICIONÁRIOS ORDENADOS:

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


print("\nDICIONÁRIOS DE CURSOS - ORDENADOS POR LINGUAGEM:")
print("---------------------------------------------------\n")
for curso in sorted(cursos, key=lambda course: course["language"]):
    print(f"{curso['language']}-{curso['category']}")
print("---------------------------------------------------\n")

print("\nDICIONÁRIOS DE CURSOS - ORDENADOS POR CATEGORIA:")
print("---------------------------------------------------\n")
for curso in sorted(cursos, key=lambda course: course["category"]):
    print(f"{curso['language']}-{curso['category']}")
print("---------------------------------------------------\n")