"""Construa um algorítmo para aprovar um
empréstimo bancário para a compra de uma casa.
O algorítmo vai perguntar o valor da casa, o salário
do comprador e em quantos anos ele vai pagar
Calcule o valor da prestação mensal, sabendo que
a prestação não pode exceder 30% do salario,
se não o empréstimo será negado.
"""
valor = float(input('Informe o valor da casa: R$ '))
salario = float(input('Informe a sua renda mensal: R$ '))
tempoAno = int(input('Em quantos anos será paga a casa? '))
tempoMes = tempoAno * 12
prest = valor / tempoMes
if prest < salario * 0.30:
    print('\033[1;32mSeu empréstimo foi aprovado!\033[m')
    print('O valor da prestação é de: R$ {:.2f}'.format(prest))
else:
    print('\033[1;31mSeu empréstimo foi negado!\033[m')
    print('O valor da prestação é de: R$ {:.2f}'.format(prest))