def executar():
    nome_arquivo = input("Digite o nome do arquivo: ").strip().lower()

    if nome_arquivo.endswith(".jpg") or nome_arquivo.endswith(".png"):
        print("Arquivo aceito.")
    else:
        print("Arquivo não aceito. Use um arquivo .jpg ou .png.")
