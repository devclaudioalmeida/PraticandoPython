"""Crie um algorítmo que leia a medida do cateto oposto
e do cateto adjacente e mostre o valor da hipotenusa
Referencia: h² = co² + ca²"""

from math import hypot
co = float(input('Digite o valor do cateto oposto: '))
ca = float(input('Digite o valor do cateto adjacente: '))
print('O valor da hipotenúsa é: {:.2f}'.format(hypot(co, ca))) #Usando a biblioteca math
print('O valor da hipotenúsa é: {:.2f}'.format((((co**2)+(ca**2))**(1/2)))) #Sem usar a biblioteca math