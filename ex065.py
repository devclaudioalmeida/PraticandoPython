"""Crie um algorítmo que leia vários números no teclado.
No final da execução mostre a média de todos os valores, qual
foi o menor e o maior valores lidos. O algorítmo deve perguntar
ao usuário se ele quer continuar digitando valores
"""
count = soma = menor = maior = num = 0
option = str(input('Deseja Iniciar o programa? [S/N]?')).strip().upper()[0]
if option != 'N':
    menor = maior = num = int(input('Digite um número: '))
while option != 'N':
    soma += num
    if num > maior:
        maior = num
    if num < menor:
        menor = num
    count += 1
    option = str(input('Deseja digitar outro número [S/N]?')).strip().upper()[0]
    if option != 'N':
        num = int(input('Digite outro número: '))
if count != 0:
    print('O maior valor digitado foi: {}'.format(maior))
    print('O menor valor digitado foi: {}'.format(menor))
    print('A média entre todos os valores foi: {:.2f}'.format(soma / count))
print('Obrigado por usar o programa!')

# Solução Curso em Vídeo
resposta = 'S'
quantidade = s = men = mai = med = 0
while resposta in 'Ss':
    n = int(input('Digite um número: '))
    s += n
    quantidade += 1
    if quantidade == 1:
        men = mai = n
    else:
        if men > n:
            men = n
        if mai < n:
            mai = n
    resposta = str(input('Deseja digitar outro número [S/N]?')).strip().upper()[0]
med = s / quantidade
print('Você digitou {} números e a média foi {:.2f}'.format(quantidade, med))
print('O maior valor foi {}, e o menor valor foi {}!'.format(mai, men))
