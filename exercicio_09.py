def executar():
    cnpj = input("Digite o CNPJ: ").strip()

    cnpj_limpo = (
        cnpj.replace(".", "")
        .replace("/", "")
        .replace("-", "")
    )

    if len(cnpj_limpo) == 14 and cnpj_limpo.isdigit():
        print(f"CNPJ válido: {cnpj_limpo}")
    else:
        print("CNPJ inválido. Após remover a formatação, ele deve possuir 14 números.")
