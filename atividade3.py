def multiplo(num1, num2):

    if num1 % num2 == 0:
        print(f'{num1} é multiplo de {num2}')

    else:
        print(f'{num1} não é multiplo de {num2}')

num1 = int(input("Digie um número: "))
num2 = int(input("DIgite um número: "))

multiplo(num1, num2)