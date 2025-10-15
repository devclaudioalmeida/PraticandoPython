"""Faça um algorítmo que tenha uma função chamada area(),
que recea as dimensões de um terreno retangular (largura e comprimento)
e mostre a área do terreno."""

def area(l, h):
    a = l * h
    return a

#Programa principal
print('CONTROLE DE TERRENOS')
print('-' * 20)
cp = float(input('Comprimento do terreno em m: '))
lg = float(input('Largura do terreno em m: '))
ar = area(cp, lg)
print(f'A área do terreno de {cp}m x {lg}m é igual a: {ar}m²!')