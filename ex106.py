"""Faça um mini-sistema que utilize o Interactive Help do Python. o usuário vai digitar o comando e o manual vai aparecer.
Quando o usuário digitar a palavra fim, o programa se encerrará.
OBS: use cores"""
from time import sleep
c = ('\033[m',         #0-sem cores
     '\033[0;30;41m',  #1-Fundo vermelho
     '\033[0;30;42m',  #2-Fundo verde
     '\033[0;30;43m',  #3-Fundo amarelo
     '\033[0;30;44m',  #4-Fundo azul
     '\033[0;30;45m',  #5-Fundo roxo
     '\033[0;30;47m'   #6-Fundo Branco
 )

def titulo (msg, cor=0):
    tam = len(msg) + 4
    print(c[cor], end='')
    print('~' * tam)
    print(f'  {msg}')
    print('~' * tam)
    print(c[0], end='')
    sleep(1)

def ajuda (com):
    titulo(f'Acessando o manual do \'{com}\'',4)
    print(c[6], end='')
    help(com)
    print(c[0], end='')
    sleep(2)


#Programa Principal
while True:
    titulo('Sistema de ajuda PyHELP', 2)
    comando = str(input('Função ou biblioteca > ')).strip()
    if comando.upper() == 'FIM':
        titulo('ATÉ LOGO!', 1)
        break
    else:
        ajuda(comando)
