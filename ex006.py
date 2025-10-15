"""Crie um algoritmo que leia um número
e mostre o seu dobro, o triplo e a sua raiz quadrada"""

num = int(input('Digite um número: '))
print('O dobro de {} é: {}!'.format(num, num*2))
print('O triplo de {} é: {}'.format(num, num*3))
print('A raiz quadrada de {} é: {:.3f}'.format(num, num**(1/2)))
