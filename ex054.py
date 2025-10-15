"""Crie um algorítmo que leia o ano de nascimento
de sete pessoas, no final ele informa quantas pessoas
já são maiores de idade."""
#Precisei de ajuda do Gustavo Guanabara
from datetime import date
atual = date.today().year
totMaior = 0
totMenor = 0
for c in range(1, 8):
    ano = int(input('Digite o ano de nascimento da pessoa n⁰ {}: '.format(c)))
    idade = atual - ano
    if idade >= 21:
        totMaior += 1
    else:
        totMenor += 1

print('{} pessoas são maiores de idade!'.format(totMaior))
print('{} pessoas são menores de idade!'.format(totMenor))
