"""Crie um algorítmo que gerencie o aproveitamento de um jogador de futebol.
O algorítmo vai ler o nome do jogador e quantas partidas ele jogou. Depois
vai ler a quantidade de gols feitos em cada partida. No final, tudo será
guardado em um dicionário, incluindo o total de gols durante o campeonáto."""
#soma = 0
jog = dict()
jog['Nome'] = str(input('Digite o nome do jogador: '))
jog['Nº de partidas'] = int(input('Digite o número de partidas jogadas: '))
jog['Gols'] = []
for i in range (0, jog['Nº de partidas']):
    jog['Gols'].append(int(input(f"Quantos Gols na partida nº{i+1}: ")))
#for j in range (0, len(jog['Gols'])):
#    soma += jog['Gols'][j]
jog['Total de Gols'] = sum(jog['Gols'])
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