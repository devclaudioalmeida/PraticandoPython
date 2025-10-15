"""Faça um algorítmo que tenha uma função maior(), que recebe vários parâmetros com valores inteiros.
Seu algorítmo tem que analisar todos os valores e dizer qual deles é o maior."""

def maior(*n):
    print(f'Analisando so valores: {n}')
    cont = m = 0
    for v in n:
        if v > m:
            m = v
        cont += 1
    print(f'Foram informados {cont} valores')
    #print(f'O maior valor digitado foi: {m}')
    return m


mai = maior(2,34,21,52)
print(f'O maior valor digitado foi: {mai}')
mai = maior()
print(f'O maior valor digitado foi: {mai}')