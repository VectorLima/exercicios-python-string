def executar():
    email = "lira@gmail.com"

    if "@" in email:
        usuario, dominio = email.split("@", 1)
        print(f"Usuário: {usuario}")
        print(f"Domínio: {dominio}")
    else:
        print("E-mail inválido.")
