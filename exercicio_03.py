def executar():
    telefone = input("Digite o telefone com DDD, apenas números: ").strip()

    if len(telefone) == 11 and telefone.isdigit():
        print("Telefone válido.")
    else:
        print("Telefone inválido. Digite exatamente 11 números.")
