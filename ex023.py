"""Crie um algorítmo que leia um número de 0 - 9999 e mostre
na tela cada um dos dígitos separados
Ex: 1998
unidade: 8
dezena: 9
centena: 9
milhar: 1"""
# Solução que eu fiz porem tem erro se o número não for digitado com 4 dígitos
"""num = str(input('Digite um número entre 0 e 9999: '))
#numDividido = num.split()
#print(numDividido[0])
print('Unidade: {}'.format(num[3]))
print('Dezena: {}'.format(num[2]))
print('Centena: {}'.format(num[1]))
print('Milhar: {}'.format(num[0]))
"""
#solução correta
num = int(input('Digite um número entre 0 e 9999: '))
u = num // 1 % 10
d = num // 10 % 10
c = num // 100 % 10
m = num // 1000 % 10
print('Unidade: {}'.format(u))
print('Dezena: {}'.format(d))
print('Centena: {}'.format(c))
print('Milhar: {}'.format(m))
