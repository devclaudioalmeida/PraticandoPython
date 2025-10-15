"""Crie um algorítmo que leia 5 valores do teclado e guarde-os
em uma lista no final mostre o maior e o menor valor digitados
em suas respectivas posições"""

li = list()
for c in range (0, 5):
    li.append(int(input('Digite um número: ')))
print(li)
print(f'O menor valor digitado foi {min(li)}, na posição: ', end='')
for i, v in enumerate(li):
    if v == min(li):
        print(f'{i} ••• ', end='')
print(f'\nO maior valor digitado foi {max(li)}, n posição: ', end='')
for i, v in enumerate(li):
    if v == max(li):
        print(f'{i} ••• ', end='')