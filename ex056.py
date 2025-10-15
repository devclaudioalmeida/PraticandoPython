"""Crie um algoritmo que leia o nome, a idade
e o sexo de 4 pessoas e no final mostre:
* A idade média do grupo
* O nome do homem mais velho
* Quantas mulheres tem menos de 20 anos"""
#Para esse exercício preciso aprender a trabalhar com listas
totalIdade = 0
nomeHMaisVelho = ''
countMulheres = 0
idadeMaior = 0
for p in range (1, 5):
    print('-------- Pessoa n⁰ {} --------'.format(p))
    nome = str(input('Digite seu nome: ')).strip().title()
    idade = int(input('Digite sua idade: '))
    sexo = str(input('Sexo [M / F]: ')).strip()
    totalIdade += idade
    if p == 1:
        if sexo in 'Mm':
            nomeHMaisVelho = nome
            idadeMaior = idade
        if sexo in 'Ff' and idade < 20:
            countMulheres += 1
    else:
        if sexo in 'Mm' and idade > idadeMaior:
            nomeHMaisVelho = nome
            idadeMaior = idade
        if sexo in 'Ff' and idade < 20:
            countMulheres += 1
media = totalIdade / 4
print('A idade média desse grupo de pessoas é: {} anos!'.format(media))
print('O nome do Homem mais velho é: {}, com {} anos!'.format(nomeHMaisVelho, idadeMaior))
print('{} mulheres tem menos de 20 anos!'.format(countMulheres))
