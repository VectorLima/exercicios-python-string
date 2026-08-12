import importlib

EXERCICIOS = {
    1: ("Contando Caracteres do Nome", "exercicio_01"),
    2: ("Padronizando Nomes", "exercicio_02"),
    3: ("Validando Telefone", "exercicio_03"),
    4: ("Mascarando uma Senha", "exercicio_04"),
    5: ("Contando Letras Repetidas", "exercicio_05"),
    6: ("Validando Nome de Arquivo", "exercicio_06"),
    7: ("Nome Completo sem Espaços Extras", "exercicio_07"),
    8: ("Verificando Palíndromo", "exercicio_08"),
    9: ("Validando CNPJ com Formatação", "exercicio_09"),
    10: ("Validando E-mail Corporativo", "exercicio_10"),
    11: ("Extraindo o Domínio do E-mail", "exercicio_11"),
    12: ("Verificando Força da Senha", "exercicio_12"),
    13: ("Contando Vogais e Consoantes", "exercicio_13"),
    14: ("Gerando Nome de Usuário", "exercicio_14"),
    15: ("Validando Placa de Carro", "exercicio_15"),
}


def mostrar_menu():
    print("\n" + "=" * 55)
    print("EXERCÍCIOS DE STRINGS")
    print("=" * 55)

    for numero, (titulo, _) in EXERCICIOS.items():
        print(f"{numero:02d} - {titulo}")

    print("00 - Sair")
    print("=" * 55)


def executar_exercicio(numero):
    titulo, modulo_nome = EXERCICIOS[numero]

    print("\n" + "-" * 55)
    print(f"Exercício {numero}: {titulo}")
    print("-" * 55)

    modulo = importlib.import_module(modulo_nome)
    modulo.executar()


def main():
    while True:
        mostrar_menu()
        opcao = input("Escolha o número do exercício que deseja executar: ").strip()

        if opcao == "0" or opcao == "00":
            print("Programa encerrado.")
            break

        if not opcao.isdigit():
            print("Opção inválida. Digite um número de 0 a 15.")
            continue

        numero = int(opcao)

        if numero not in EXERCICIOS:
            print("Opção inválida. Escolha um exercício de 1 a 15.")
            continue

        executar_exercicio(numero)

        input("\nPressione Enter para voltar ao menu...")


if __name__ == "__main__":
    main()
