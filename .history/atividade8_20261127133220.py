def mod(sex, alt):

    if sex == 1:
        modd = (72.7 * Alt) - 58

    else:
        modd = (62.1 * Alt) - 44.7

    return modd





sex = int(input("O sexo da pessoa é homem ou mulher (1 - homem e 2 - mulher): "))
alt = int(input("Qual é a altura da pessoa em metros: "))

resultado_mod = (sex, alt)

print(f"A estrutura modular da pessoa é {resultado_mod:.2f}")