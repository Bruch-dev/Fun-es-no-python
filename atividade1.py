def exebir_tabuada(numero):
    
    print(f'~~~~~~~~ Tabuado do {numero} ~~~~~~~~')
    
    for i in range(1, 11):

        print(f'           {numero} x {i} = {numero * i}')

valor = int(input("Digite um número que você deseja saber a tabuada: "))
exebir_tabuada(valor)