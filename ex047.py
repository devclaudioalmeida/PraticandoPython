"""Crie um algorítmo que mostre todos os números
pares que estão no intervalo entre 1 e 50"""
from time import sleep
#Minha solução
"""
for c in range(1, 51):
    if c % 2 == 0:
        print(c, end=' ')
    sleep(1/5)
print('\nFIM!')
"""
#Solução otimizada Gustavo Guanabara
for c in range(2, 51, 2):
    print(c, end=' ')
    sleep(1/5) # fiz só para ter um tempo, não faz parte da solução
print('\nFIM!')