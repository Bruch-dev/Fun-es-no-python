def fibonacci(posicao):
      if posicao <= 0:
        return None

    if posicao == 1 or posicao == 2:
        return 1

    anterior = 1
    atual = 1

    for i in range(3, posicao + 1):
        proximo = anterior + atual
        anterior = atual
        atual = proximo

    return atual


posicao = int(input("Digite a posição do termo na série de Fibonacci: "))
resultado = fibonacci(posicao)

if resultado is None:
    print("Digite uma posição maior ou igual a 1.")
else:
    print(f"O {posicao}º termo de Fibonacci é: {resultado}")