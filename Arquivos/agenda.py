import os

# FUNÇÃO PARA ADICIONAR CONTATOS:
def add_contact():
    name = input("Informe o nome:\n")
    address = input("Informe o endereço:\n")
    phone = input("Informe o telefone:\n")

    contact = f"Nome: {name} \nEndereço: {address} \nTelefone: {phone}\n"

    with open("Arquivos/dados/contatos.txt", "a", encoding="utf-8") as file:
        file.write(contact)

# FUNÇÃO PARA VISUALIZAR CONTATOS:
def view_contacts():
    if not os.path.exists("Arquivos/dados/contatos.txt"):
        print("Lista de contatos está vazia.")
        return
    with open("Arquivos/dados/contatos.txt", "r", encoding="utf-8") as file:
        contacts = file.read()
    print("Lista de Contatos:\n")
    print(contacts)
    print("---------------------------------------\n")

# FUNÇÃO PARA DELETAR CONTATOS:
def delete_contacts():
    if not os.path.exists("Arquivos/dados/contatos.txt"):
        print("Lista de contatos está vazia.")
        return
    with open("Arquivos/dados/contatos.txt", "w", encoding="utf-8") as file:
        file.write("")

    print("Contatos excluídos com sucesso!")