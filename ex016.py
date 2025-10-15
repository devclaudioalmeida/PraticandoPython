"""Crie um algorítmo que leia num número real qualquer
e mostre sua porção inteira
Ex: 6.1234; seria mostrado 6"""

from math import trunc
n = float(input('Digite um número real: '))
print('A parte inteira de {} é: {}'.format(n, trunc(n))) #utilizando a biblioteca math
print('A parte inteira de {} é: {}'.format(n, int(n))) #sem utilizar a biblioteca math
