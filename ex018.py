"""Crie um algorítmo que leia o valor de um ângulo e mostre
o valor do seu seno, cosseno e tangente"""

from math import cos, sin, tan, radians

ang = float(input('Digite o valor do ângulo: '))
print('Seno de {}⁰ =  {:.2f}'.format(ang, sin(radians(ang))))
print('Cosseno de {}⁰ = {:.2f}'.format(ang, cos(radians(ang))))
print('Tangente de {}⁰ = {:.2f}'.format(ang, tan(radians(ang))))