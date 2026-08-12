def executar():
    primeiro_nome = input("Digite o primeiro nome: ").strip()
    sobrenome = input("Digite o sobrenome: ").strip()

    nome_completo = f"{primeiro_nome} {sobrenome}"
    print(f"Nome completo: {nome_completo}")
