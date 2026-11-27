def mod(sex, alt):
    
    if sex == 1:
        modd = (72.7 * alt) - 58
    
    else:
        modd = (62.1 * alt) - 44.7

    return modd

sex = int(input("O sexo da pessoa é homem ou mulher (1 - homem e 2 - mulher): "))

alt = float(input("Qual é a altura da pessoa em metros (ex.: 1.75): "))

resultado_mod = mod(sex, alt)

print(f"O resultado calculado para a pessoa é {resultado_mod:.2f}")