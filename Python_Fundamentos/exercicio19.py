# 1. Lê a entrada e transforma em lista
carrinho = input().split(",")

# 2. Cria o iterador a partir da lista
caixa = iter(carrinho)

# 3. Usa next() duas vezes para os dois primeiros itens
print(f"Primeiro item: {next(caixa)}")
print(f"Segundo item: {next(caixa)}")

# 4. Usa o laço for diretamente sobre o iterador para os itens restantes
for item in caixa:
    print(f"Restante: {item}")

# 5. Chama next() com valor padrão após esgotar o iterador
print(next(caixa, "Carrinho vazio"))
