"""Modifique as funções que foram criadas no desafio 107 para que eles aceitem um parâmetro
a mais, informando se o valor retornado por eles vai ser ou não formatado pela função
moeda() desenvolvida no desafio 108."""
from EX109 import moeda
#Programa Principal
valor = float(input('Digite o preço R$ '))
print(f'Preço original: {moeda.moeda(valor)}')
print(f'O preço com 80% de acréscimo é: {moeda.aumentar(valor, 80, True)}')
print(f'O preço com 10% de desconto é: {moeda.diminuir(valor, 10, True)}')
print(f'O dobro do preço é: {moeda.dobro(valor, True)}')
print(f'A metade do valor é: {moeda.metade(valor, True)}')