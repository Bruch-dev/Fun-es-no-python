def par(numero):
    
    resto = numero % 2
    
    if resto == 0:
        return True
    else:
        return False


valor = int(input("Digite um número inteiro: "))

if par(valor):
    print("É par")
else:
    print("É ímpar")