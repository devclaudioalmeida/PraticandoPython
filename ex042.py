"""Refaça o exercício 035 dos triângulos
acrescentado o recurso de qual tipo de triângulo
será formado:
-Equilátero = Todos os lados iguais
-Isósceles = Dois lados iguais
-Escaleno = Todos os lados diferentes
"""
print('=+'*30)
print('''Me informe a medida de 3 segmentos de reta e vou te informar
se é possível formar um triãngulo e qual tipo ele será:\nEscaleno\nEquilátero\nIsósceles''')
print('=+'*30)
a = float(input('Digite o valor do primeiro segmento de reta: '))
b = float(input('Digite o valor do segundo segmento de reta: '))
c = float(input('Digite o valor do terceiro segmento de reta: '))
if (a + b) > c and (a + c) > b and (b + c) > a == b == c:
    print('Você pode construir um triãngulo \033[1;33mEQUILÁTERO\033[m')
elif (a + b) > c and (a + c) > b and (b + c) > a != b != c != a:     #tem um pequeno problema aqui estava assim: a != b != c || o correto é assim: a != b != c != a
    print('Você pode construir um triãngulo \033[1;32mESCALENO\033[m')
elif (a + b) > c and (a + c) > b and (b + c) > a and (a == b != c or a != b == c or a == c != b):
    print('Você pode construir um triãngulo \033[1;34mISÓSCELES\033[m')
else:
    print('\033[1;31mCom essas medidas você não consegue criar um triângulo!\033[m')

print('-'*50)
print('A partir daqui começa a solução do Guanabara do curso em vídeo')

if (a + b) > c and (a + c) > b and (b + c) > a:
    print('Voce consegue criar um triângulo ', end='')
    if a == b == c:
        print('EQUILÁTERO!')
    elif a != b != c != a:
        print('ESCALENO!')
    else:
        print('ISÓSCELES!')
else:
    print('\033[1;31mCom essas medidas você não consegue criar um triângulo!\033[m')
