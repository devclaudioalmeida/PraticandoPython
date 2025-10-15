"""Crie um algorítmo onde 4 jogadores joguem um dado
e tenham resultados aleatórios. Guarde esses resultados
em um dicionário. No final, coloque esse dicionário em
ordem, sabendo qeu o vencedor tirou o maior número no dado."""
from random import randint
from operator import itemgetter
from time import sleep
jogo = dict()
print('=' * 40)
print('< JOGANDO DADOS >')
print('=' * 40)
for i in range(1, 5):
    #jogo ['jogador'] = f'Jogador {i}'
    jogo [f'Jogador {i}'] = randint(1,6)
for k, v in jogo.items():
    print(f'O {k} tirou {v} no dado!')
    sleep(1)
print('=' * 40)
jogo = dict(sorted(jogo.items(), key=itemgetter(1), reverse=True)) #Dicionário ordenado com o itemgetter
#jogo = dict(sorted(jogo.items(), key=lambda item: item[1], reverse=True)) #Dicionário ordenado com lambda item:
#ranking = sorted(jogo.items(), key=lambda item: item[1], reverse=True) # Assim cria uma lista de tuplas
#ranking = dict(sorted(jogo.items(), key=lambda item: item[1], reverse=True)) # Assim cria um dicionário ordenado
print(jogo)
#print(ranking)
print('=' * 40)
print('Ranking')
print('-' * 40)
v = 0
for k, i in jogo.items():
    v += 1
    print(f'{v}º lugar: {k} com {i} pontos!')
    sleep(1)