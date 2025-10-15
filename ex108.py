"""Adapte o código do desafio 107, criando uma função
chamada moeda() que consiga mostrar os valores como
um valor monetário formatado."""
from EX108 import moeda
#Programa Principal
valor = float(input('Digite o preço R$ '))
print(f'Preço original: {moeda.moeda(valor)}')
print(f'O preço com 80% de acréscimo é: {moeda.moeda(moeda.aumentar(valor, 80))}')
print(f'O preço com 10% de desconto é: {moeda.moeda(moeda.diminuir(valor, 10))}')
print(f'O dobro do preço é: {moeda.moeda(moeda.dobro(valor))}')
print(f'A metade do valor é: {moeda.moeda(moeda.metade(valor))}')