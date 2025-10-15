"""Crie um algorítmo que tenha a função leiaInt(), que vai funcionar de forma semelhante ao input do Python,
só que fazendo a validação para aceitar apena um valor numérico.
Ex:
n = leiaInt('Digite um número: ')"""
from EX111.UtilidadesCEV import Dado

#Programa principal
num = Dado.leiaInt('Digite um número: ')
print(f'O número lido foi: {num}')
