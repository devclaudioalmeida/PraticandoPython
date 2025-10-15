"""Escreva um algorítmo que leia dois números
inteiros e compare-os mostrando uma mensagem na tela:
-O primeiro valor é maior
-O segundo valor é maior
-Não existe valor maior, os dois são iguais
"""
n1 = int(input('Digite um número: '))
n2 = int(input('Digite outro número: '))
if n1 > n2:
    print('\033[1;31mO primeiro número é maior!\033[m')
elif n1 < n2:
    print('\033[1;32mO segundo número é maior!\033[m')
else:
    print('\033[1;34mOs números são iguais!\033[m')