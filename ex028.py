"""Crie um algorítmo que faça o computador pensar em um número inteiro
entre 0 e 5, o usuário vai tentar descobrir qual o número pensado pelo computador.
O programa devera informar o usuário se ele venceu ou perdeu!
"""
from random import randint
from time import sleep, process_time_ns

print('-=-' * 20)
print('Vou pensar em um número entre 0 e 5. Tente adivinhar...')
print('-=-'*20)
num = int(input('Dite um número entre 0 e 5: '))
numRand = randint(0 ,5)
print('Processando...')
sleep(2)
print('Parabéns, voce venceu!' if num == numRand else 'Que pena, voce perdeu!')
print('O número escolhido pelo computador foi: {}'.format(numRand))
