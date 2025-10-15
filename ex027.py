"""Crie uma algorítmo que lea o nome completo de uma pessoa
e mostre o primeiro e o último nome separadamente
Ex: Ana Maria Souza
Primeiro nome: Ana
Último nome: Souza"""

nome = str(input('Digite seu nome completo:')).strip().title()
nomeDiv = nome.split()
print('O primeiro nome é: {}'.format(nomeDiv[0]))
#Minha Solução
print('O ultimo nome é: {}'.format(nomeDiv[-1]))
#soloção proposta
print('(Solução proposta) O último nome é: {}'.format(nomeDiv[len(nomeDiv)-1]))

