"""Escreva um algorítmo que leia um número n inteiro qualquer
e mostre na tela os n primeiros termos de uma sequência
de Fibonacci
Ex:
0 -> 1 -> 1 -> 2 -> 3 -> 5 -> 8
"""
# Minha solução (Funciona para o primeiro termo sendo 1 ou 0, somente pequena adaptação no código)
# Também trato 0 termos, 1 termo e 2 termos.
f1 = 1
f2 = 1
n = int(input('Digite o n⁰ de termos da sequencia: '))
count = 3
if n < 0:
    print('Por favor digite um numero de termos maior ou igual a zero!')
elif n == 0:
    print('FIM!')
elif n == 1:
    print('0 -> '.format(f1), end='')
    print('FIM!')
elif n == 2:
    print('0 -> {}'.format(f1), end=' -> ')
    print('FIM!')
else:
    print('0 -> {} -> {}'.format(f1, f2), end=' -> ')
while count < n:
    f3 = f2 + f1
    print(f3, end=' -> ')
    if count % 2 == 0:
        f2 = f3
    else:
        f1 = f3
    count += 1
if count == n:
    print('FIM!')

# Resolução curso em vídeo
t1 = 0
t2 = 1
n = int(input('Digite o n⁰ de termos da sequencia: '))
print('{} -> {}'.format(t1, t2), end=' -> ')
c = 3
while c <= n:
    t3 = t2 + t1
    print(t3, end=' -> ')
    t1 = t2
    t2 = t3
    c += 1
print('FIM!')