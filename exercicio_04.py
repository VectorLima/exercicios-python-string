def executar():
    senha = "hashtag123"

    if len(senha) <= 4:
        senha_mascarada = senha
    else:
        senha_mascarada = senha[:2] + "*" * (len(senha) - 4) + senha[-2:]

    print(f"Senha original: {senha}")
    print(f"Senha mascarada: {senha_mascarada}")
