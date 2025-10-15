"""Crie uma tupla preenchida com os 20 primeiros colocados do Campeonato Brasileiro de futebol,
 na ordem de colocação, depois mostre:
 a) apenas os cinco primeiros colocados.
 b) os quatro últimos colocados
 c) Uma lista com os times em ordem alfabética
 d) qual a posição da Mirassol"""
times = ('Flamengo', 'Cruzeiro', 'Bragantino', 'Palmeiras', 'Bahia', 'Fluminense', 'Atlético-MG',
         'Botafogo', 'Mirassol', 'Corinthians', 'Grêmio', 'Ceará', 'Vasco', 'São Paulo', 'Santos',
         'Vitória-BA', 'Internacional', 'Fortaleza-CE', 'Juventude', 'Sport')
print('='*40)
print('Times do brasileirão 2025')
print(times)
print('='*40)
print('G5')
print(times[:5])
print('='*40)
print('\033[31mZona de rebaixamento')
print(times[-4:])
print('\033[m', end='')
print('='*40)
print('Times em órdem alfabética.')
print(sorted(times))
print('='*40)
print(f'O Mirassol está na {times.index('Mirassol') + 1}ª posição!')