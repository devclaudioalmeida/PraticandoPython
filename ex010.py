"""Crie um algoritmo quanto dinheiro você tem na
carteira e mostre quantos dólares você pode comprar!
 OBS: Considerar US$ 1.00 = R$ 5.54 """

d = float(input('Digite o valor em R$:  '))
print('Com R$ {:.2f} , você consegue comprar US$ {:.2f} !'.format(d, d/5.54))
print('Considerar 1.00 U$ = 5.54 R$')