"""Melhore o jogo do Desafio 28 onde o computador vai pensar
em um número de 0 a 10. só qe agora o jogador vai tentar adivinhar
até acertar mostrando no final quantos palpites foram necessários
para vencer."""
#Minha solução
from random import randint
comp = randint(0, 10) #computador escolheu um número.
palpite = 0
#Minha solução
eu = int(input('Adivinhe o numero que pensei: ')) # O jogador faz a primeira tentativa.
while eu != comp:
    if eu != comp and eu < comp:
        eu  = int(input('Mais..., tente de novo: '))
    if eu != comp and eu > comp:
        eu = int(input('Menos..., tente de novo: '))
    palpite += 1
print('Voce adivinhou com {} palpites!'.format(palpite))

"""
# Solução curso em vídeo

print('Olá, sou seu computador... Acabei de pensar em um número entre 0 e 10!')
print('Será que voce consegue adivinhar qual foi?')
acertou = False
while not acertou:
    eu = int(input('Qual seu palpite? '))
    palpite += 1
    if eu == comp:
        acertou = True
    else:   
        if eu > comp:
            print('Menos..., tente de novo: ')
        elif eu < comp:
            print('Mais..., tente de novo:')
print('Voce adivinhou com {} palpites!'.format(palpite))
"""