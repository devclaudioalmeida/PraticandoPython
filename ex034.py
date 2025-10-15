"""Escreva um algorítmo que pergunte o valor do salário de um funcionário
Para salários maiores que R$ 1250,00 conceder aumento de 10%
Para salários até R$ 1250,00 Conceder aumento de 15%
"""
salario = float(input('Digite o salario do funcionário: R$ '))
print('Seu salário atual é: R$ {:.2f}'.format(salario))
if salario > 1250:
    print('O novo salario com 10% de reajuste será: R$ {:.2f}'.format(salario + (salario * 0.10)))
else:
    print('O novo salário com 15% de reajuste será: R$ {:.2f}'.format(salario + (salario * 0.15)))
