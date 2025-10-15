"""Crie um algorítmo que leia o nome completo de uma pessoa e mostre:
* O nome com todas as letras maiúsculas
* O nome com todas as letras minúsculas
* Quantas letras tem sem considerar os espaços
* Quantas letras tem o primeiro nome
"""

nome = str(input('Digite seu nome completo:')).strip()
print('Seu nome em minúsculas é: {}'.format(nome.lower()))
print('Seu nome em maiúsculas é: {}'.format(nome.upper()))
#Solução otimizada contagem sem os espaços e tamanho do primeiro nome.
print('Seu nome completo tem {} letras!'.format(len(nome) - nome.count(' ')))
print('Seu primeiro nome tem {} letras'.format(nome.find(' ')))

#Aqui é minha solução da contagem menos os espaços e tamanho do primeiro nome
nomediv = nome.split()
#print(nomediv[0])
nomesemesp = nome.replace(' ', '' )
print(len(nome))
print(len(nomesemesp))
print('Seu primeiro nome é {} e tem {} letras!'.format(nomediv[0], len(nomediv[0])))
