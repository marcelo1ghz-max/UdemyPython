
# 1. Dados fictícios (Lista de Dicionários com sujeira proposital)
envios = [
    {"id": "LM01", "destino": " são paulo ", "dias": 5, "prazo": 3},
    {"id": "LM02", "destino": "CURITIBA", "dias": 2, "prazo": 4},
    {"id": "LM03", "destino": "", "dias": 1, "prazo": 2}, # Sem destino!
    {"id": "LM04", "destino": "São Paulo", "dias": 4, "prazo": 4},
]

# 2. Listas vazias para separar os resultados
atrasados = []
no_prazo = []
revisao_manual = []

# 3. Laço 'for' percorrendo e validando cada envio
for item in envios:
    # Limpa espaços e padroniza o texto (String)
    destino = item["destino"].strip().title()
    
    # Validação 1: Se estiver vazio, isola e pula para o próximo
    if destino == "":
        revisao_manual.append(item["id"])
        continue
        
    # Validação 2: Regra de atraso (Inteiros + if/else)
    if item["dias"] > item["prazo"]:
        atrasados.append(f"{item['id']} - {destino}")
    else:
        no_prazo.append(f"{item['id']} - {destino}")

# 4. Resultado final organizado
print("ATRASADOS:", atrasados)
print("NO PRAZO:", no_prazo)
print("REVISÃO MANUAL:", revisao_manual)
