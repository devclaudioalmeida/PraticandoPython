"""Faça um algorítmo que leia o salário de um funcionário
e exiba seu novo salário com 15% de aumento"""

s = float(input('Digite o salario atual: R$ '))
print('O salario atual é de R$ {:.2f}\nO salario com aumento de 15% será de R$ {:.2f}'.format(s, s+(s*0.15)))
