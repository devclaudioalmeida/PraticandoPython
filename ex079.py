"""Crie um algorítmo que leia vários valores numéricos e cadastre-os
em uma lista caso o número já exsta la dentro, ele não será adicionado.
No final serão exibidos todos os valores unicos digitados
em ordem crescente"""
listaOrd = list()
while True:
    n = int(input('Digite um número:'))
    if n in listaOrd:
        print('Valor duplicado, não será adicionado!')
    else:
        print(f'Valor {n}, adicionado com sucesso!')
        listaOrd.append(n)
    op =str(input('Deseja continuar [S/N]? ')).strip()
    while op not in 'SsNn':
        op = str(input('Opção inválida. Deseja continuar [S/N]? '))
    if op in 'Nn':
        break
listaOrd.sort()
print(f'Você digitou os números: {listaOrd}')
