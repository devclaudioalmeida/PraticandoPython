"""Escreva um algorítmo que leia o comprimento de 3 retas e informe
se elas podem formar um triângulo
"""
print('-='*20)
print('Me passe a medida de 3 segmentos de reta para\nverificar se é possível formar um triangulo!')
print('-='*20)
a = int(input('Digite o primeiro valor: '))
b = int(input('Digite o segundo valor: '))
c = int(input('Digite o terceiro valor: '))
if (a + b) > c and (a + c) > b and (b + c) > a:
    print('\nCom as medidas {}, {}, {} consigo formar um triângulo!'.format(a, b, c))
else:
    print('\nCom as medidas {}, {}, {} não consigo formar um triângulo!'.format(a, b, c))