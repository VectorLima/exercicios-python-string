def executar():
    nome_completo = input("Digite o nome completo: ").strip().lower()
    partes = nome_completo.split()

    if len(partes) >= 2:
        primeiro_nome = partes[0]
        sobrenome = partes[-1]
        username = primeiro_nome[0] + sobrenome
        print(f"Username gerado: {username}")
    else:
        print("Digite pelo menos um nome e um sobrenome.")
