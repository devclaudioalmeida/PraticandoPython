"""Crie um algoritmo que leia duas notas
de um aluno e mostre sua média"""

n1 = float(input('Digite a primeira nota: '))
n2 = float(input('Digite a segunda nota: '))
#print('A média das notas {} e {} é: {:.2f}'.format(n1, n2, (n1+n2)/2))
print(f'A média das notas {n1} e {n2} é: {(n1 + n2)/2:.2f}')