"""Refaça o exercício 051 lendo o primeiro termo e a razão
de uma PA mostrando os 10 primeiros termos da progressão
usando a estrutura while"""
print('===== Progressão aritmética =====')
a1 = int(input('Digite o primeiro termo da PA:'))
r = int(input('Digite a razão da PA: '))
an = a1
count = 1
while count <= 10:
    #an = a1 + (count - 1) * r # Usando a fórmula
    print(an, end= ' -> ')
    an = an + r # Sem usar a fórmula
    count += 1
print('ACABOU!')