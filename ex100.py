"""Faça um algorítmo que tenha uma lista chamada números e duas funções chamadas
sorteio() e somaPar(). A primeira função vai sortear 5 números e vai colocá-los
dentro da lista e a segunda função vai mostrar a soma entre todos os valores PARES
sorteados pela função anterior."""
from random import randint
from time import sleep

def sorteio():
    l = list()
    print('Sorteando os 5 valores para a lista: ', end='')
    for cont in range (0, 5):
        n = randint(1,10)
        l.append(n)
        print(f'{n}', end=' ', flush=True)
        sleep(1/2)
    print('PRONTO!')
    return l
def spar(lista):
    print(f'Analisando os valores: {lista}')
    soma = 0
    for v in lista:
        if v % 2 == 0:
            soma += v
    return soma


valores = sorteio()
s = spar(valores)
print(f'A soma dos valores pares da lista {valores} é: {s}')
