"""Crie um algorítmo que faça o computador jogar
JOQUENPÔ com você"""
from random import choice
from time import sleep
print('+='*40)
print('''Vamos jogar JOKENPÔ?
Digite "c" para tesoura.
Digite "p" para papel.
Digite "r" para pedra.''')
print('+='*40)
opcoes = ['PEDRA', 'PAPEL', 'TESOURA']
computer = str(choice(opcoes)) # O computador já fez sua escolha
eu = str(input('Escolha uma opção: ')).strip().lower() # Aqui eu faço a minha escolha
print('JO')
sleep(1/4)
print('KEN')
sleep(1/4)
print('PO!!!')
sleep(1/4)
if eu == 'c':
    euEsc = 'TESOURA'
elif eu == 'p':
    euEsc = 'PAPEL'
else:
    euEsc = 'PEDRA'
if (computer == 'TESOURA' and eu[0] == 'p') or (computer == 'PAPEL' and eu[0] == 'r') or (computer == 'PEDRA' and eu[0] == 'c'):
    print('O computador escolheu {} e eu escolhi {}, computador venceu!'.format(computer, euEsc))
elif (computer == 'PAPEL' and eu[0] == 'c') or (computer == 'PEDRA' and eu[0] == 'p') or (computer == 'TESOURA' and eu[0] == 'r'):
    print('O computador escolheu {} e eu escolhi {}, eu venci!'.format(computer, euEsc))
elif computer == eu[0]:
    print('O computador escolheu {} e eu escolhi {} empatamos!'. format(computer, euEsc))
else:
    print('Escolha uma opção válida!')

