"""Aprimore o desafio 093, para que ele funciona com vários
jogadores, incluindo um sistema de visualização de detalhes
do aproveitamento de cada jogador."""
jog = dict()
elenco = list()
while True:
    jog.clear()
    jog['Nome'] = str(input('Digite o nome do jogador: ')).strip().title()
    jog['Nº de partidas'] = int(input('Digite o número de partidas jogadas: '))
    jog['Gols'] = []
    for i in range (0, jog['Nº de partidas']):
        jog['Gols'].append(int(input(f"Quantos Gols na partida nº{i+1}: ")))
    jog['Total de Gols'] = sum(jog['Gols'])
    elenco.append(jog.copy())
    op = str(input('Deseja continuar [S/N]? ')).strip().upper()[0]
    while op not in 'SsNn':
        op = str(input('Erro! Escolha [S/N]? ')).strip().upper()[0]
    if op == 'N':
        break
print(f'{'COD':<3}', end=' ')
for v in jog.keys():
    print(f'{str(v):<20}', end=' ')
print()
for n, j in enumerate(elenco):
    print(f'{n+1:>3}', end=' ')
    for v in j.values():
        print(f'{str(v):<20}',end=' ')
    print()
print('=+' * 40)
while True:
    con1 = int(input('Qual jogador deseja exibir os dados (digite 0 para sair)?'))
    while con1 < 0:
        con1 = int(input('ERRO! dados Inválidos!\nQual jogador deseja exibir os dados (digite 0 para sair)?'))
    if con1 == 0:
        break
    if con1 > len(elenco):
        print('ERRO! Jogador Inexistente!')
    else:
        print(f'<<<Levantamento do jogador {elenco[con1-1]['Nome']}>>>')
        for i, g in enumerate(elenco[con1-1]['Gols']):
            print(f'=> No jogo {i+1}, {elenco[con1-1]['Nome']} fez {g} gols. ')
        print('=+' * 40)
    '''
    print('=+' * 40)
    print(jog)
    print('=+' * 40)
    for k, v in jog.items():
        print(f'{k}: {v}')
    print('=+' * 40)
    #print(f'O jogador {jog['Nome']} jogou {jog['Nº de partidas']} partidas!')
    print(f'O jogador {jog['Nome']} jogou {len(jog['Gols'])} partidas!')
    print('=+' * 40)
    for l in range(0, len(jog['Gols'])):
        print(f'=>Na {l+1}ª partida, {jog['Nome']} fez {jog['Gols'][l]} gols.')
    print(f'Total de {jog['Total de Gols']} gols!')
    print('=+' * 40)
    '''