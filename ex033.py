"""Escreva um algorítmo que leia 3 números, e mostre qual é o maior e qual é o menor"""
n1 = int(input('Digite o primeiro numero: '))
n2 = int(input('Digite o segundo número: '))
n3 = int(input('Digite o terceiro número: '))
print('Os números digitados foram: {}, {} e {}'.format(n1, n2, n3))
menor = n1
if n2 < n1 and n2 < n3:
    menor = n2
if n3 < n2 and n3 < n1:
    menor = n3
maior = n1
if n2 > n1 and n2 > n3:
    maior = n2
if n3 > n2 and n3 > n1:
    maior = n3
print('O maior número digitado foi: {}'.format(maior))
print('O menor numero digitado foi: {}'.format(menor))
