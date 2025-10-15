"""O mesmo professor do desafio anterior quer sortear a ordem de apresentação
dos trabalhos. Faça um algorítmo que leia os nomes dos quatro alunos e mostre
a ordem sorteada"""

from random import shuffle
n1 = str(input('Digite o nome do primeiro aluno: '))
n2 = str(input('Digite o nome do segundo aluno: '))
n3 = str(input('Digite o nome do terceiro aluno: '))
n4 = str(input('Digite o nome do quarto aluno: '))
l1 = [n1, n2, n3, n4]
shuffle(l1)
print('A ordem de apresentação será:')
print(l1)
