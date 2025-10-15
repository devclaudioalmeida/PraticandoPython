"""Crie um algorítmo que leia nome, sexo e idade de várias pessoas,
guardado os dados de cada pessoa em um dicionário e todos os
dicionários em uma lista. no final mostre:
a) Quantas pessoas foram cadastradas.
b) A média de idade do grupo.
c) Uma lista com todas as mulheres.
d) Uma lista com todas as pessoas com idade acima da média."""
totIdade = 0
totMulheres = 0
ind = dict()
pessoas = list()
mulheres = list()
pesAcimaMedia = list()
while True:
    ind.clear()
    ind['Nome'] = str(input('Digite o nome: ')).strip().title()
    ind['Sexo'] = str(input('Sexo [M / F]: '))
    while ind['Sexo'] not in 'MmFf':
        ind['Sexo'] = str(input('Erro! Informe o sexo novamente [M / F]: '))
    ind['Idade'] = int(input('Informe sua idade: '))
    pessoas.append(ind.copy())
    totIdade += ind['Idade']
    op = str(input('Deseja continuar [S / N]? ')).strip().upper()[0]
    while op not in 'SsNn':
        op = str(input('Erro! Deseja continuar [S / N]? ')).strip().upper()[0]
    if op in 'Nn':
        break
for i, v in enumerate(pessoas):
    if v['Sexo'] == 'F':
        mulheres.append(v)
    if v['Idade'] > (totIdade/len(pessoas)):
        pesAcimaMedia.append(v)
print(f'Todas as pessoas cadastradas: {pessoas}')
print(f'O total de pessoas cadastradas foram: {len(pessoas)}')
print(f'A média de idade das pessoas é: {totIdade/len(pessoas):.1f} anos.')
print(f'Todas as mulheres cadastradas: {mulheres}')
print(f'Todas as pessoas com idade acima da média: {pesAcimaMedia}')
print('As mulheres cadastradas foram: ', end=' ')
for m in mulheres:
    print(m['Nome'], end=' ')
print()
print('As pessoas com idade acima da média são: ', end=' ')
for p in pesAcimaMedia:
    print('      ')
    #print(p['Nome'], end=' ')
    for k, v in p.items():
        print(f'{k}: {v};', end=' ')
print()