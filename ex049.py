"""Refaça o desafio n⁰ 9 da tabuada
com um número que o usuário escolher
usando o laço for"""
n = int(input('Digite um número: '))
print('-' * 20)
for c in range (1, 11):
    print('{} x {:2} = {}'.format(n, c, (n * c)))
print('-' * 20)