"""Crie um algorítmo que leia dois valores na tela e mostre o interface:
[ 1 ] SOMAR
[ 2 ] SUBTRAIR
[ 3 ] MULTIPLICAR
[ 4 ] DIVIDIR
[ 5 ] MAIOR VALOR
[ 6 ] DIGITAR NOVOS NÚMEROS
[ 7 ] SAIR
O algorítmo devera realizar a operação em cada caso.
"""
from time import sleep
op = 0
n1 = float(input('Digite Digite o primeiro:'))
n2 = float(input('Digite o segundo número: '))
while op != 7:
    op = int(input('''Escolha uma das opções abaixo:
        [ 1 ] SOMAR
        [ 2 ] SUBTRAIR
        [ 3 ] MULTIPLICAR
        [ 4 ] DIVIDIR
        [ 5 ] MAIOR VALOR
        [ 6 ] DIGITAR NOVOS NÚMEROS
        [ 7 ] SAIR
        Qual opção escolhida? '''))
    if op == 1:
        r = n1 + n2
        print('{} + {} = {:.2f}'.format(n1, n2, r))
    elif op == 2:
        r = n1 - n2
        print('{} - {} = {:.2f}'.format(n1, n2, r))
    elif op == 3:
        r = n1 * n2
        print('{} x {} = {:.2f}'.format(n1, n2, r))
    elif op == 4:
        if n2 != 0:
            r = n1 / n2
            print('{} / {} = {}'.format(n1, n2, r))
        else:
            while n2 == 0:
                print('Impossível dividir {} por {}, digite outro número!'.format(n1, n2))
                n2 = float(input('Digite outro valor para o segundo número: '))
            r = n1 / n2
            print('{} / {} = {}'.format(n1, n2, r))
    elif op == 5:
        if n1 > n2:
            print('O primeiro valor: {} é maior que o segundo valor: {}!'.format(n1, n2))
        elif n1 < n2:
            print('O segundo valor: {} é maior que o primeiro valor: {}!'.format(n2, n1))
        else:
            print('O primeiro valor: {} e o segundo valor: {} são iguais!'.format(n1, n2))
    elif op == 6:
        n1 = float(input('Digite um número:'))
        n2 = float(input('Digite outro número: '))
    elif op > 7:
        print('Opção inválida, tente novamente!')
    else:
        print('Finalizando....')
    print(('=-='*15))
    sleep(2)
print('Fim do programa! Obrigado por utilizar e volte sempre!')
