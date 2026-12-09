import pandas as pd
import os
from pathlib import Path

# 1-Importando os dados de todas as sheets
print("\n---------------------------------------------------")
print("1 - Importando os dados de todas as sheets:")
print("---------------------------------------------------\n")
tb_clientes_dict = pd.read_excel("Arquivos/dados/clientes.xlsx", sheet_name=None)
print(tb_clientes_dict)
print("---------------------------------------------------")
print(type(tb_clientes_dict))

# 2-Criando a pasta 'planilhas_separadas' se não existir
print("\n---------------------------------------------------")
print("2 - Criando a pasta 'planilhas_separadas' se não existir:")
print("---------------------------------------------------\n")
pasta_saida = "Arquivos/dados/planilhas_separadas"
if not os.path.exists(pasta_saida):
    os.makedirs(pasta_saida)
    print(f"Pasta '{pasta_saida}' criada com sucesso!\n")
else:
    print(f"Pasta '{pasta_saida}' já existe!\n")

# 3-Separando as planilhas
print("\n---------------------------------------------------")
print("3 - Separando as planilhas:")
print("---------------------------------------------------\n")
for nome_aba, tabela in tb_clientes_dict.items():
    caminho_arquivo = os.path.join(pasta_saida, f"{nome_aba}.xlsx")
    print(f"Salvando a aba '{nome_aba}' em '{caminho_arquivo}'\n")
    tabela.to_excel(caminho_arquivo, index=False)

# 4-Criando a pasta 'planilhas_consolidadas' se não existir
print("\n---------------------------------------------------")
print("4 - Criando a pasta 'planilhas_consolidadas' se não existir:")
print("---------------------------------------------------\n")
pasta_consolidada = "Arquivos/dados/planilhas_consolidadas"
if not os.path.exists(pasta_consolidada):
    os.makedirs(pasta_consolidada)
    print(f"Pasta '{pasta_consolidada}' criada com sucesso!\n")
else:
    print(f"Pasta '{pasta_consolidada}' já existe!\n")

# 5-Caminho para o arquivo
print("\n---------------------------------------------------")
print("5 - Caminho para o arquivo:")
print("---------------------------------------------------\n")
caminho_arquivo_consolidado = os.path.join(pasta_consolidada, "clientes.xlsx")
print(f"Caminho para o arquivo consolidado: {caminho_arquivo_consolidado}\n")

# 6-Consolidar planilhas
print("\n---------------------------------------------------")
print("6 - Consolidar planilhas:")
print("---------------------------------------------------\n")
with pd.ExcelWriter(caminho_arquivo_consolidado) as consolidada:
    for arquivo in Path(pasta_saida).glob("*.xlsx"):
        tabela = pd.read_excel(arquivo)
        print(f"Adicionando a planilha '{arquivo.stem}' ao arquivo consolidado.\n")
        tabela.to_excel(consolidada, sheet_name=arquivo.stem, index=False)