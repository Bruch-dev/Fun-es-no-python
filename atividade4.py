meses = [ "janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", 
"setembro", "outubro", "novembro", "dezembro" ]

def mes(me):
    me -= 1
    print(f'o seu mês é {meses[me]}')

me = int(input("Digite um número inteiro de 1 a 12: "))
mes(me)