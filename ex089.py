"""Crie um algorítmo que leia o nome e duas notas de vários alunos e guarde tudo em uma
lista composta. No final, mostre um boletim contendo a média de cada um e permita que
o usuário possa mostrar as notas de cada aluno individualmente."""
alunos = list()
while True:
    nome = str(input('Nome: ')).strip().title()
    n1 = float(input('Nota 1: '))
    n2 = float(input('Nota 2: '))
    m = (n1 + n2) / 2
    alunos.append([nome,[n1, n2], m])
    op = str(input('Deseja continuar [S/N]?')).strip().upper()
    if op in 'Nn':
        break
print('=+' * 40)
print(f'{"Nº":<4} {"ALUNO":<10} {"Média":>8}')
print('--' * 40)
for i, al in enumerate(alunos):
    print(f'{i+1:<4} {al[0]:<10} {al[2]:8.2f}')
while True:
    print('--' * 40)
    op = int(input('Digite o número do aluno que deseja mostrar as notas ou 0 para encerrar'))
    if op == 0:
        print('--' * 40)
        print('FINALIZANDO•••')
        print('--' * 40)
        break
    print('--' * 40)
    print(f'As notas do aluno {alunos[op-1][0]} foram {alunos[op-1][1][0]} e {alunos[op-1][1][1]}')
print(' <<< VOLTE SEMPRE >>>')

