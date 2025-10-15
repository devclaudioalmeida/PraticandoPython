"""Crie um algorítmo que leia a largura e a altura
de uma parede, calcule sua área e mostre a quantidade
de tinta necessária para pintá-la considerando que cada
litro de tinta consegue pintar 2 metros quadrados"""

l = float(input('Digite a largura da parede: '))
h = float(input('Digite a altura da parede: '))
print('A sua parede tem {:.2f} metros quadrados!'.format(l*h))
print('Para pintar uma parede com {:.2f} metros quadrados, serão necessários {:.2f} litros de tinta!'.format(l*h, (l*h)/2))