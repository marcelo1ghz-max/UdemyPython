# Exercício 17 - Args e Kwargs

def somar_precos(*args):
    return sum(args)

def exibir_detalhes(**kwargs):
    for chave, valor in kwargs.items():
        print(f"{chave}: {valor}")

# Programa principal
total = somar_precos(15.50, 8.90, 6.75)
print(f"Total: R$ {total:.2f}")

exibir_detalhes(cliente="Ana", pagamento="Pix", entrega="Retirada")