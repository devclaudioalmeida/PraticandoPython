"""Crie um algorítmo que crie uma matriz de dimensão
3x3 e preencha com os valores lidos pelo teclado
[][][]
[][][]
[][][]
"""
matriz = [[], [], []]
for c in range(0, len(matriz)):
    for d in range (0, 3):
        num = int(input(f'Insira o elemento [{c}][{d}]!'))
        matriz[c].append(num)
print('+=' * 40)
for c in range(0, len(matriz)):
    for d in range (0, len(matriz[c])):
        print(f'[ {matriz[c][d]:^3} ] ', end='')
    print()
