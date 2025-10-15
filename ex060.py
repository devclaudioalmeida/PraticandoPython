"""Escreva um algorítmo que leia um número qualquer
e exiba seu fatorial
Ex:
5! = 5x4x3x2x1 = 120
Desafio extra, resolver usando for ao invés de while
"""

print('++++++++++ Calculador de fatorial ++++++++++')
n = int(input('Digite um número: ')) # Aqui captura o valor digitado pelo usuário
count = 1
ac = 1
# Minha solução
print('{}! = '.format(n), end="")
while count != 0 and n > 0:

    if count == 1 and ac == 1: # Será executado somente na no primeiro ciclo do while
        print('{} '.format(n), end='')
        print('x ', end='')
        count = n
        ac = n * (n - 1)
    if count != 1 and ac != 1 and count != n: # Aqui garante que não será feita a multiplicação por zero
        print('{} '.format(count), end='')
        print('x ',end='')
        ac = ac * (n - count)
    count -= 1
if n < 0: # Caso o usuário digite número negativo, informara que não existe fatorial do numero digitado
    print('Não existe fatorial de {}'.format(n))
else: # Caso o usuário digite o valor "0" exibirá: 0! = 1
    print('{} = '.format(count + 1), end='')
    print('{}'.format(ac))

# Solução curso em vídeo
n = int(input('Digite um número: ')) # Aqui captura o valor digitado pelo usuário
c = n
f = 1
print('Calculando {}! = '.format(n), end="")
while c > 0:
    print('{} '.format(c), end='')
    print('x ' if c > 1 else '=', end='') # print com condicional
    f *= c
    c -= 1
print(' {}'.format(f))

# Calcula com biblioteca matemática
"""
from math import factorial
if n >= 0:
    f = factorial(n)
    print('{}! = {}'.format(n, f))
else:
    print('Não existe fatorial de {}'.format(n))
"""

