def executar():
    placa = input("Digite a placa do carro no padrão antigo (ABC1234): ").strip().upper()

    if (
        len(placa) == 7
        and placa[:3].isalpha()
        and placa[3:].isnumeric()
    ):
        print("Placa válida.")
    else:
        print("Placa inválida.")
