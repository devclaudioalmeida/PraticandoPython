"""Aprimore o desafio anterior mostrando no final:
a) a soma de todos os valores pares digitados.
b) a soma dos valores da terceira coluna
c) o maior valor da segunda linha"""
mtx = [[], [], []]
s = 0
for c in range (0, 3):
    for d in range(0, 3):
        num = int(input(f'Insira o elemento [{c}][{d}]!'))
        mtx[c].append(num)
for c in range(0, len(mtx)):
    for n in mtx[c]:
        print(f'[ {n:3} ]', end='')
    print('')
for c in range(0, len(mtx)):
    for n in mtx[c]:
        if n % 2 == 0:
            s += n
print(f'A soma de todos os valores pares digitados foi: {s}')
s = 0
for c in range (0, len(mtx)):
    s += mtx[c][2]
print(f'A soma de todos os valores da terceira coluna foi: {s}')
print(f'O maior valor da segunda linha foi: {max(mtx[1])}')
