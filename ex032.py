"""Escreva um algorítmo que leia um ano qualquer e informe se ele é BISSEXTO"""
from datetime import date
ano = int(input('Digite o ano a ser analisado ou coloque 0 para o ano atual: '))
if ano == 0:
    ano = date.today().year
if ano % 4 == 0 and ano % 100 != 0 and ano % 400 == 0:
    print('O ano {} é BISSEXTO!'.format(ano))
else:
    print('O ano {} não é BISSEXTO!'.format(ano))