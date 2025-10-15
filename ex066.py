"""Crie um algorítmo que leia vários valores pelo teclado
o programa só vai parar quando o usuário digitar 999 que é
a condição de parada. No final mostre quantos números foram
digitados e a soma entre eles (desconsiderando o flag)
"""
total = soma = 0
while True:
    n = int(input('Digite um número: [999 para parar]'))
    if n == 999:
        break
    total += 1
    soma += n
#print('Foram digitados {} números!'.format(total))
#print('A soma de todos os números digitados é: {}'.format(soma))
print(f'Foram digitados {total} números!')
print(f'A soma de todos os números digitados é: {soma}')