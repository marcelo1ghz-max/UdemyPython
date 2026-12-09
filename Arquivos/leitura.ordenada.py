"""
Arquivos - Modos de Operação:

1-> Modo W - write
2-> Modo A - append
3-> Modo R - read

"""

names = []

with open("Arquivos/dados/names.txt", "r", encoding="utf-8") as file:
    for line in file:
        names.append(line.rstrip())

for name in sorted(names): 
    print(f"Olá, {name}")