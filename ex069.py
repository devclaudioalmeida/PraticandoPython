"""Crie um algorítmo que leia a idade e o sexo de várias pessoas,
a cada pessoa cadastrada deverá ser perguntado se o usuário deseja continuar.
Ao final o algorítmo deverá mostrar:
a) Quantas pessoas tem mais de 18 anos
b) Quantos homens cadastrados
c) Quantas mulheres tem menos de 20 anos"""
contPessoas = contHomens = contMulheres = tot18 = 0

print('=x' * 30)
print('CADASTRO DE PESSOAS')
print('=x' * 30)
continua = str(input('Deseja Cadastrar uma pessoa [S/N]? ')).strip().upper()
while continua not in 'SsNn':
    print('Opção inválida!')
    continua = str(input('Deseja continuar [S/N]? ')).strip().upper()
while True:
    if continua in 'Nn':
        break
    idade = int(input('Qual sua idade? '))
    sexo = str(input('Voce é Homem [M] ou Mulher [F]: ')).strip().upper()
    while sexo not in 'MmFf':
        print('Sexo inválido!')
        sexo = str(input('Voce é Homem [M] ou Mulher [F]: ')).strip().upper()
    print('=x' * 30)
    contPessoas +=1
    if idade >= 18:
        tot18 += 1
    if sexo in 'Mm':
        contHomens += 1
    if idade < 20 and sexo in 'Ff':
        contMulheres += 1
    continua = str(input('Deseja continuar [S/N]? ')).strip().upper()
    while continua not in 'SsNn':
        print('Opção inválida!')
        continua = str(input('Deseja continuar [S/N]? ')).strip().upper()
print('=x' * 30)
print(f'{contPessoas} Pessoas cadastradas!')
print(f'{tot18} Pessoas são maiores de 18 anos!')
print(f'{contHomens} Homens cadastrados!')
print(f'{contMulheres} Mulheres com menos de 20 anos cadastradas!')
print('=x' * 30)
print('FIM DO PROGRAMA, OBRIGADO!')
print('=x' * 30)

