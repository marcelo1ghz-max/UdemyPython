
import glob, os, zipfile

# 1- Diretório de trabalho atual:
print("\n1- Diretório de trabalho atual:")
print("---------------------------------------------------------------")
print(os.getcwd())

# 2- Listar todos os arquivos txt:
print("\n2- Listar todos os arquivos txt:")
print("---------------------------------------------------------------")
for file in glob.glob("Arquivos/dados/*.txt"):
    print(file)

# 3- Listar todos os arquivos csv:
print("\n3- Listar todos os arquivos CSV:")
print("---------------------------------------------------------------")
for file in glob.glob("Arquivos/dados/*.csv"):
    print(file)

# 4- Compactar arquivos .txt:
print("\n4- Compactar arquivos .txt:")
print("---------------------------------------------------------------")
with zipfile.ZipFile("Arquivos/dados/arquivos.txt.zip", "w") as zip:
    for file in glob.glob("Arquivos/dados/*.txt"):
        print(file)
        zip.write(file)

# 5- Compactar todos os arquivos:
print("\n5- Compactar todos os arquivos:")
print("---------------------------------------------------------------")
with zipfile.ZipFile("Arquivos/dados/arquivos.all.zip", "w") as zip:
    for file in glob.glob("Arquivos/dados/*"):
        print(file)
        zip.write(file)
print("---------------------------------------------------------------\n")