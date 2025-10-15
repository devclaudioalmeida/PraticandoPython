"""Crie um algorítmo que leia o nome e o preço de vários produtos.
Deverá ser perguntado ao usuário se ele deseja continuar.
No final deverá ser mostrado:
a) O total gasto na compra
b) Quantos produtos custaram mais de R$ 1000,00
c) O nome do produto mais barato"""
print('=x' * 30)
print('LOJA DO CLAUDÃO')
print('=x' * 30)
prodBarato = ''
tGasto = qtdProd = qtdProdCaro = valorBarato = 0
comprar = str(input('Deseja comprar alguma coisa? [S/N]')).strip()
while comprar not in 'SsNn':
    print('Opção inválida, tente novamente!')
    comprar = str(input('Deseja comprar alguma coisa? [S/N]')).strip()
while True:
    if comprar in 'Nn':
        break
    prod = str(input('Digite o nome do produto: ')).strip().title()
    valor = float(input('Digite o valor do produto: R$ '))
    while valor <= 0.01:
        print('O valor do produto tem que ser maior que R$ 0.00')
        valor = float(input('Digite o valor do produto: R$ '))
    tGasto += valor
    qtdProd += 1
    if valor >= 1000:
        qtdProdCaro += 1
    if qtdProd == 1 or valor < valorBarato:
        prodBarato = prod
        valorBarato = valor
    comprar = str(input('Mais alguma coisa? [S/N]')).strip()
    while comprar not in 'SsNn':
        print('Opção inválida, tente novamente!')
        comprar = str(input('Mais alguma coisa? [S/N]')).strip()
print(f'O total gasto foi R$ {tGasto:10.2f}')
print(f'O produto mais barato foi {prodBarato} que custa R$ {valorBarato:.2f}')
print(f'{qtdProdCaro} custaram mais de R$ 1000,00')
print('{:-^40}'.format(' FIM DO PROGRAMA '))




