"""Crie um algorítmo que leia o nome e a média
de um aluno, guardando também a situação em um
dicionário. No final mostre o conteúdo
da estrutura na tela.
Obs: média maior ou igual a 7.0 aluno aprovado
caso contrário, aluno reprovado."""

#aluno = {'nome' : str(input("Digite seu nome: ").strip().title()) , 'média' : float(input("Digite a média: "))} # Assim funciona, mas não gostei da estética
aluno = dict()
aluno ['Nome'] = str(input('Digite seu nome: ').strip().title())
aluno ['Média'] = float(input(f'Digite a média do aluno {aluno['Nome']} '))
if aluno['Média'] >= 7.0:
    aluno ['Situação'] = 'Aprovado!'
elif aluno ['Média'] >= 5:
    aluno['Situação'] = 'Recuperação!'
else:
    aluno['Situação'] = 'Reprovado!'
print('=' * 40)
print(aluno)
print('=' * 40)
print('dados do aluno:')
for k, v in aluno.items():
    print(f'{k}: {v}')