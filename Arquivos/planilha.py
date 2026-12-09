
# TRABALHANDO COM PLANILHAS EXCEL E PANDAS

import pandas as pd

# 1-Importando os Dados
print("\n---------------------------------------------------")
print("1-Importando os Dados:")
print("---------------------------------------------------\n")
tb_clientes = pd.read_excel("Arquivos/dados/clientes.xlsx", sheet_name="Aba1")
print(tb_clientes)
print("---------------------------------------------------")
print(type(tb_clientes))

# 2-Adicionar coluna de index
print("\n---------------------------------------------------")
print("2-Adicionando coluna de index:")
print("---------------------------------------------------\n")
tb_clientes = pd.read_excel("Arquivos/dados/clientes.xlsx", index_col=0)
print(tb_clientes)

# 3-Importar Colunas Específicas
print("\n---------------------------------------------------")
print("3-Importando Colunas Específicas:")
print("---------------------------------------------------\n")
tb_clientes = pd.read_excel("Arquivos/dados/clientes.xlsx", usecols=[1, 2])
print(tb_clientes)

# 4-Exportando dados na planilha
print("\n---------------------------------------------------")
print("4-Exportando dados na planilha:")
print("---------------------------------------------------\n")
print(" ABA1 doa --> Arquivos/dados/clientes.xlsx  para --> Arquivos/dados/novos_clientes.xlsx")
print(" ABA2 doa --> Arquivos/dados/clientes.xlsx  para --> Arquivos/dados/novos_clientes.xlsx")
print("---------------------------------------------------\n")
tb_clientes_aba1 = pd.read_excel("Arquivos/dados/clientes.xlsx", sheet_name="Aba1")
tb_clientes_aba2 = pd.read_excel("Arquivos/dados/clientes.xlsx", sheet_name="Aba2")

with pd.ExcelWriter("Arquivos/dados/novos_clientes.xlsx") as nova_planilha:
    tb_clientes_aba1.to_excel(nova_planilha, sheet_name="Aba1", index=False)
    tb_clientes_aba2.to_excel(nova_planilha, sheet_name="Aba2", index=False)