"""Crie um algorítmo que tenha uma função fatorial() que receba dois parâmetros: o primeiro que indique o
 número a calcular o fatorial e o outro chamado show, que será um valor lógico (opcional) indicando se
 será mostrado ou não na tela o processo de cálculo do fatorial."""

def fatorial(n, show=False):
    """
    ->Função que faz o cálculo do fatorial de um número que pode mostrar ou não o processo do cálculo
    :param n: Número a ser calculado o fatorial
    :param show: (opcional) Habilita ou não o programa mostrar o processo do cálculo do fatorial
    :return: Retorna o valor do fatorial de um número n
    """
    rpt = 1
    if show:
        print(f'{n}! = ', end='', flush=True)
        for i in range (n, 0, -1):
            print(f'{i}', end='', flush=True)
            print(' x ' if i > 1 else ' = ', end='', flush=True)
            rpt *= i
    else:
        print(f'{n}! = ', end='', flush=True)
        for i in range (n, 0, -1):
            rpt *= i
    return rpt


#Programa principal
num = int(input('Digite um número para calcular o fatorial:'))
resp = fatorial(num)
print(resp)