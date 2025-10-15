"""Crie um módulo chamado moeda.py que tenha as funções incorporadas
aumentar(), diminuir(), dobro() e metade().
Faça também um algorítmo que importe esse módulo e utilize
algumas dessas funções"""
from EX107 import moeda
#Programa Principal
valor = float(input('Digite o preço R$ '))
print(f'Preço original: {valor}')
print(f'O preço com 80% de acréscimo é: {moeda.aumentar(valor, 80)}')
print(f'O preço com 10% de desconto é: {moeda.diminuir(valor, 10)}')
print(f'O dobro do preço é: {moeda.dobro(valor)}')
print(f'A metade do valor é: {moeda.metade(valor)}')