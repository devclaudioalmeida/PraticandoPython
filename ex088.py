"""Crie um algorítmo que ajude um jogador da MEGA SENA
a criar palpites. o programa vai perguntar quantos jogos
serão gerados e vai sortear 6 números entre 1 e 60 para cada jogo,
cadastrando tudo em uma lista completa."""
from random import randint
from time import sleep
cont = 0
palpites = list()
jog = list()
numJogos = int(input('Quantos palpites de jogos voce deseja ou digite 0 para sair'))
while True:
    while numJogos < 0:
        numJogos = int(input('Digite um numero maior que zero para continuar, ou digite 0 para sair '))
    if numJogos == 0:
        break
    c =0
    while c < 6:
        num = randint(1, 60)
        if num not in jog:
            if c == 0 or num > max(jog):
                jog.append(num)
            else:
                pos = 0
                while pos < len(jog):
                    if num <= jog[pos]:
                        jog.insert(pos, num)
                        break
                    pos += 1
            c+=1
    palpites.append(jog[:])
    jog.clear()
    cont += 1
    if cont == numJogos:
        break
for i, j in enumerate(palpites):
    print(f'{i+1:3}º Jogo: ',end='')
    for dez in j:
        print(f'{dez:02}  ', end='')
    print('')
    sleep(1)