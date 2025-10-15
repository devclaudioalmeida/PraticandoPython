"""Escreva um algorítmo que pregunte a quantidade de dias que um carro
foi alugado e quantos quilômetros ele rodou nesse período e
calcule o valor a pagar sabendo que:
* O valor da diária é: R$ 60,00
* O valor do km rodado é: R$ 0,15"""

dias = int(input('Quantos dias você alugou o carro? '))
dist = float(input('Quantos quilômetros você rodou com o carro? '))
print('Total a pagar: R$ {:.2f}'.format((60*dias)+(0.15*dist)))
