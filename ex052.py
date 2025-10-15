"""Crie um algorítmo que leia um número inteiro
e diga se ele é primo"""
n = int(input('Digite um número: '))
verif = False
for c in range (2, n):
    if n % c == 0:
        verif = True
        #print('O número {} não é primo!'.format(n))
        break
if verif:
    print('O número {} não é primo!'.format(n))
elif n == 1:
    print('O número {} não é considerado primo, pois, so tem um divisor!'.format(n))
else:
    print('O número {} é primo!'.format(n))

