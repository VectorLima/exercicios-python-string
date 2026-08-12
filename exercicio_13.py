def executar():
    frase = input("Digite uma frase: ").lower()

    vogais = 0
    consoantes = 0

    for caractere in frase:
        if caractere.isalpha():
            if caractere in "aeiouáàâãéêíóôõúü":
                vogais += 1
            else:
                consoantes += 1

    print(f"Vogais: {vogais}")
    print(f"Consoantes: {consoantes}")
