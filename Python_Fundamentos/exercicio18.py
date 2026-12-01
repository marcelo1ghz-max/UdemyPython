produtos = {"Arroz": 15.50, "Feijão": 8.90, "Macarrão": 6.75, "Café": 18.90}

# 1. Lambda para calcular 10% de desconto arredondado para 2 casas
com_desconto = lambda preco: round(preco * 0.9, 2)

# 2. Preço do Café com desconto
cafe_desconto = com_desconto(produtos["Café"])
print(f"Café com desconto: R$ {cafe_desconto:.2f}")

# 3. Nomes ordenados do mais barato para o mais caro
ordenados = sorted(produtos, key=lambda item: produtos[item])
print(f"Ordenados por preço: {ordenados}")

# 4. Nomes dos produtos acima de R$ 10,00
acima_de_10 = list(filter(lambda item: produtos[item] > 10, produtos))
print(f"Acima de R$ 10: {acima_de_10}")
