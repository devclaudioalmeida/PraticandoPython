"""Escreva um algorítmo que leia um número
inteiro qualquer e peça para o usuário escolher
qual será a base de conversão
b = binário
o = octal
h = hexadecimal
"""
print('=+'*40)
print('''Seja bem vindo ao conversor de bases!
Digite o número que voce quer converter, em seguida escolha a base segundo as instruções:
*Primeiro digite o numero.
*Depois escolha a base de acordo com as opções abaixo:
Digite "b" para binário.
Digite "o" para octal.
Digite "h" para hexadecimal''')
print('=+'*40)
n = int(input('Digite um número: '))
base = str(input('Escolha a base: ')).strip().lower()
if base[0] == 'b':
    nBin = bin(n)
    print('O número {} em binário é: {}'.format(n ,nBin[2:]))
elif base[0] == 'o':
    nOct = oct(n)
    print('O número {} em octal é: {}'.format(n, nOct[2:]))
elif base[0] == 'h':
    nHex = hex(n)
    print('O número {} em hexadecimal é: {}'.format(n, nHex[2:]))
else:
    print('\033[1;31mOpção inválida\033[m')
