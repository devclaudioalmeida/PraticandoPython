"""Crie um pacote chamado utilidadesCEV que tenha dois módulos internos chamados moeda e dado.
transfira todas as funções utilizadas nos desafios 107,108, 109 e 110 para o primeiro pacote
e mantenha tudo funcionando."""
#import EX111.UtilidadesCEV
from EX111.UtilidadesCEV import Moeda
#Programa Principal
valor = float(input('Digite o preço: R$ '))
#EX111.UtilidadesCEV.Moeda.resumo(valor, 10, 5)
Moeda.resumo(valor, 10, 5)