"""Crie um algorítmo que leia o primeiro termo
e a razão de uma progressão aritmética (PA)
no final mostre os 10 primeiros termos dessa PA"""
print('Progressão aritmética')
# Minha solução
a1 = int(input('Digite o primero termo da PA: '))
r = int(input('Digite a razão da PA: '))
for c in range (1, 11):
    an = a1 + (c - 1) * r
    print(an, end=" ")
print('\nFIM!')
#Solução Curso em vídeo Guanabara
an = a1 + (10 - 1) * r
for c in range (a1, an + r, r):
    print(c, end=" -> ")
print('ACABOU!')
