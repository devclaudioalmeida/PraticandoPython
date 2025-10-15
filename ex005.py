"""Crie um programa que leia um número
e mostre na tela o seu antecessor e o
seu sucessor"""

num = int(input('Digite um número: '))
#print('O antecessor de {} é: {}!\nE o seu sucessor é: {}!'.format(num, num-1, num+1))
print(f'O antecessor de {num} é {num - 1}!\nE o seu sucessor é: {num + 1}')