def geb(sex, kg, alt, ida):
  if sex == 1:
    geeb = 66.47 + (13.75 * kg) + (5 * alt) - (6.76 * ida)
  else:
    geeb = 655.1 + (9.56 * kg) + (1.85 * alt) - (4.67 * ida)

  return geeb


sex = int(
    input("O sexo da pessoa é homem ou mulher (1 - homem e 2 - mulher): ")
)
kg = float(input("Qual é o peso da pessoa em KG: "))
alt = int(input("Qual é a altura da pessoa em CM: "))
ida = int(input("Qual é a idade da pessoa: "))

resultado_geb = geb(sex, kg, alt, ida)

print(f"O gasto energético basal calculado da pessoa é de {resultado_geb:.2f}")