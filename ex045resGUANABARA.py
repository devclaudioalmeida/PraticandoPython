"""Está 'a resolução do curso em vídeo"""
from random import randint
from time import sleep
itens = ('PEDRA', 'PAPEL', 'TESOURA')
computador = randint(0, 2)
print('''Suas opções:
[ 0 ] PEDRA
[ 1 ] PAPEL
[ 2 ] TESOURA''')
jogador = int(input('escolha sua jogada: '))
print('JO')
sleep(1/2)
print('KEN')
sleep(1/2)
print('PÔ')
sleep(1/2)
print('+=' * 20)
print('O computador jogou {}'.format(itens[computador]))
print('O jogador jogou {}'.format(itens[jogador]))
print('+=' * 20)
if computador == 0: # Computador jogou PEDRA
    if jogador == 0:
        print('Empate!')
    elif jogador == 1:
        print('Jogador venceu!')
    elif jogador == 2:
        print('Computador venceu!')
    else:
        print('Jogada inválida!')
elif computador == 1: # Computador jogou PAPEL
    if jogador == 0:
        print('Computador venceu!')
    elif jogador == 1:
        print('Empate!')
    elif jogador == 2:
        print('Jogador venceu!')
    else:
        print('Jogada inválida')
elif computador ==2: # Computador jogou TESOURA
    if jogador == 0:
        print('Jogador venceu!')
    elif jogador == 1:
        print('Computador venceu!')
    elif jogador == 2:
        print('Empate!')
    else:
        print('Jogada inválida')