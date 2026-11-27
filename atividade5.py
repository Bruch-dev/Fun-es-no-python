import math

def fat(num):
      return math.factorial(num)

num = int(input("Digite um número que você queira saber o fatorial: "))
resultado = fat(num)

print(f"O resultado de {num}! é de {resultado}")