"""Adicione ao módulo moeda.py criado nos desafios anteriores uma função chamada resumo(),
que mostra na tela algumas informações geradas pelas funções que já temos no módulo
criado até aqui."""
from EX110 import moeda
#Programa Principal
valor = float(input('Digite o preço: R$ '))
moeda.resumo(valor, 10, 5)