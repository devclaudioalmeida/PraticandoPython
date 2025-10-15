"""faça um algorítmo que tenha uma função chamada contador(), que receba três parâmetros:
inicio, fim e passo e realize a contagem.
Seu algorítmo tem que realizar três contagens através da função criada:
a) De 1 até 10, de 1 em 1
b) De 10 até 0, de 2 em 2
c) uma contagem personalizada
notas:
Se o início for maior que o fim ja reconhece automáticamente contagem regressiva
Se o passo for negativo, reconhece automáticamente contagem regressiva
Se o passo for zero, adota-se uma contagem de 1 em 1"""
from time import sleep

def contador(i, f, p):
    if p < 0:
        p *= -1
    if p == 0:
        p = 1
    print(f'Iniciando contagem de {i} ate {f} de {p} em {p}')

    if i < f:
        cont = i
        while cont <= f:
            print(f'{cont}', end=' ', flush=True)
            sleep(1/2)
            cont += p
        print('Fim!')
    else:
        cont = i
        while cont >= f:
            print(f'{cont}', end=' ', flush=True)
            sleep(1/2)
            cont -= p
        print('Fim!')


contador(1, 10, 1)
contador(10, 0, -2)
ini = int(input('Digite o numero inicial da contagem: '))
fim = int(input('Digite o numero final da contagem: '))
pas = int(input('Digite o passo da contagem: '))
contador(ini, fim, pas)

