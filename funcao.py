# 1) Função para imprimir uma mensagem:

def welcome():
    print("Bem-vindo ao nosso programa!")

# welcome()
print("---------------------------------\n")

for i in range(10):
    welcome()

print("---------------------------------\n")

# 2)Função para calcular a média de notas de filmes:
def calculate_average():
    num_rantings = int(input("Digite quantas avaliações deseja fazer para o filme (Senhor dos Anéis):\n"))
    total = 0
    for i in range(num_rantings):
        note = float(input(f"Digite a nota para o filme:\n"))
        total += note

    if num_rantings > 0:
        average = total / num_rantings
    else:
        average = 0
    return average

print(f"A média das notas do filme é: {calculate_average()}")
print("---------------------------------\n")

# 3) Função para cadastrar um filme:

def register_movie():
    title = input("Digite o título do filme:\n")
    director = input("Digite o nome do diretor do filme:\n")
    year = int(input("Digite o ano de lançamento do filme:\n"))
    genre = input("Digite o gênero do filme:\n")
    rating = float(input("Digite a nota do filme:\n"))
    price = float(input("Digite o preço do filme:\n"))
    print(f"O filme '{title}' ({year}) - gênero: {genre} - nota: {rating} - preço R$: {price:.2f} foi cadastrado com sucesso!")

    movie = {
        "title": title,
        "director": director,
        "year": year,
        "genre": genre
    }

    return movie

register_movie()