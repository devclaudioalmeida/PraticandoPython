"""Faça um algorítmo que faça a contagem
regressíva para o estouro de fogos de
artifícios, a contagem deve ir de 10 até 0
com uma pausa de 1 segundo enre eles"""
from time import sleep
for c in range(10, -1, -1):
    print(c, end=' ')
    sleep(1)
print('\nBOOOOOM!')