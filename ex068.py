"""Crie um algorítmo que faça o computador jogar para ou impar
com você o jogo será interrompido quando o jogador PERDER,
mostrando o número de vitórias consecutivas durante o jogo."""
from random import randint
contVitorias = 0
print('=x'*20)
print('PAR OU IMPAR, VAMOS JOGAR?')
print('=x'*20)
while True:
    comp = randint(0,10) # O computador escolheu um número
    player = int(input('Escolha um número entre 0 e 10!'))
    while player < 0 or player > 10:
        print('Número inválido!')
        player = int(input('Por favor escolha outro número entre 0 e 10!'))
    escolha = str(input('Par ou Impar [P/I]?')).strip().upper()
    while escolha[0] not in 'PpIi':
        print('Escolha inválida!')
        escolha = str(input('Por favor escolha Par ou Impar [P/I]?')).strip().upper()
    if (comp + player) % 2 == 0 and escolha[0] == 'P':
        print(f'Voce escolheu {player} e o computador escolheu {comp}. Deu PAR! Voce ganhou!')
        print('Vamos jogar novamente!')
        print('=x' * 20)
        contVitorias += 1
    elif (comp + player) % 2 != 0 and escolha[0] == 'I':
        print(f'Voce escolheu {player} e o computador escolheu {comp}. Deu IMPAR! Voce ganhou!')
        print('Vamos jogar novamente!')
        print('=x' * 20)
        contVitorias += 1
    else:
        print(f'Voce escolheu {player} e o computador escolheu {comp}. ', end='')
        print('Deu PAR!' if (comp + player) % 2 == 0 else 'Deu IMPAR!')
        print('=x' * 20)
        break
print(f'Você obteve {contVitorias} vitórias!')
print('Fim de Jogo!')
print('=x'*20)