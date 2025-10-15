"""Crie um algorítmo que vai gerar 5 números aleatórios e vai colocar em uma tupla.
Depois disso mostre a listagem dos números gerados e indique o menor e o maior valor
gerados."""
from random import randint
numSort = (randint(0, 10), randint(0, 10), randint(0, 10),
           randint(0, 10), randint(0, 10))

#print(numSort)

'''
Tinha feito assim:
maior = 0
menor = 0
for c in range (0, len(numSort)):
    if c == 0:
        maior = numSort[c]
        menor = numSort[c]
    if numSort[c] < menor:
        menor = numSort[c]
    if numSort[c] > maior:
        maior = numSort[c]
print(f'O maior valor foi: {maior}')
print(f'O menor valor foi: {menor}')
        '''
print('Os números sorteados foram: ', end='')
for n in numSort:
    print(f'{n} ', end='')
#for c in range(0, len(numSort)):
    #print(f'{numSort[c]} ', end='')
print(f'\nO maior valor foi: {max(numSort)}')
print(f'O menor valor foi: {min(numSort)}')


