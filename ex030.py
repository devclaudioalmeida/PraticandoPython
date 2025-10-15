"""Crie um algorímo que leia num número e escreva na tela
se ele é PAR ou IMPAR"""

n = int(input('Digite um número: '))
if n % 2 == 0:
    print('{} é par!'.format(n))
else:
    print('{} é impar!'.format(n))
