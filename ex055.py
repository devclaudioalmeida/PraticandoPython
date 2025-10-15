"""Crie um algorítmo que leia o peso de 5 pessoas
e no final informe qual o maior e qual o menor peso"""
maiorPeso = 0
menorPeso = 0
for c in range (1, 6):
    peso = float(input('Digite o peso da pessoa n⁰ {} em Kg: '))
    if c == 1:
        maiorPeso = menorPeso = peso
    if peso > maiorPeso:
        maiorPeso = peso
    if peso < menorPeso:
        menorPeso = peso
print('O maior peso foi: {:.1f} Kg'.format(maiorPeso))
print('O menor peso foi: {:.1f} Kg'.format(menorPeso))