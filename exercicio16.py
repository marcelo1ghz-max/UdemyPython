# Exercício 16 - Função Recursiva

def somar_precos(precos):
    if not precos:
        return 0
    return precos[0] + somar_precos(precos[1:])

lista_precos = [float(x) for x in input().split()]
total = somar_precos(lista_precos)

print(f"Total: R$ {total:.2f}")
print("---------------------------------\n")
