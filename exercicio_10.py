def executar():
    email = input("Digite o e-mail corporativo: ").strip().lower()

    if email.endswith("@hashtag.com"):
        print("E-mail corporativo válido.")
    else:
        print("E-mail inválido. O e-mail deve ser do domínio @hashtag.com.")
