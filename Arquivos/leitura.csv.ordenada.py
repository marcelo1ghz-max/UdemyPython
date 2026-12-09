# LEITURA ORDENADA DE ARQUIVOS CSV:

cursos = []

with open("Arquivos/dados/cursos.csv", "r", encoding="utf-8") as file:
    for line in file:
        linguagem, categoria = line.rstrip().split(",")
        cursos.append(f"{linguagem} - {categoria}")

print("---------------------------------------------------")
for curso in sorted(cursos):
    print(curso)
print("---------------------------------------------------")
