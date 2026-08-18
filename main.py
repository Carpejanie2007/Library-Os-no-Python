import os 

lista_arquivos = os.listdir("arquivos")

for arquivos in lista_arquivos:
    if ".txt" in arquivos:
        if "22" in arquivos:
            os.rename(f"arquivos/{arquivos}", f"arquivos/22/{arquivos}")
        else:
            os.rename(f"arquivos/{arquivos}", f"arquivos/23/{arquivos}")