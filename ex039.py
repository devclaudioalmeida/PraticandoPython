"""Escreva um algorítmo que leia o ano de nascimento de um jovem
e informe de acordo com sua idade:
-Se ele ainda vai se alistar no serviço militar
-Se é a hora de se alistar
-Se já passou do tempo de alistamento
O algorítmo deverá mostrar o tempo que falta ou que passou do prazo
de alistamento
"""
from datetime import date

ano = int(input('Digite o ano de seu nascimento: '))
sexo = str(input('Informe o sexo, digite "m" para masculino ou "f" para feminino: ')).strip().lower()
if (date.today().year - ano) < 18 and sexo[0] == 'm':
    print('\033[1;34mAinda não está na hora de se alistar, faltam {} anos para voce se alistar! \033[m'.format(18 - (date.today().year - ano)))
    print('Voce deve se alistar em {}'.format(date.today().year + (18 - (date.today().year -ano))))
elif (date.today().year - ano) > 18 and sexo[0] == 'm':
    print('\033[1;31mJá passou {} anos da hora de alistar!\033[m'.format((date.today().year -ano) -18 ))
    print('Voce deveria ter se alistado em {}'.format(date.today().year - ((date.today().year -ano) -18)))
elif (date.today().year - ano) == 18 and sexo[0] == 'm':
    print('\033[1;32mEstá na hora de se alistar!\033[m')
elif sexo[0] == 'f':
    print('Mulheres não precisam se alistar!')
else:
    print('Informe um gênero válido!')