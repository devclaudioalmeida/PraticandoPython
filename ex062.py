"""Melhore o exercício 061 perguntando para o usuário
se ele quer mostrar mais alguns termos. o programa encerra
quando ele quiser 0 termos.
"""
print('{} {} {}'.format('='*10, 'PROGRESSÃO ARITMÉTICA', '='*10))
a1 = int(input('Digite o primeiro termo da PA:'))
r = int(input('Digite a razão da PA: '))
count = 1
an = a1

op = 1
ciclo = 1
nTermos = 0
# Minha solução
while ciclo != 0:
    ciclo -= 1
    while count <= 10:
        print(an, end=' -> ')
        print('PAUSA' if count == 10 else '', end='')
        an += r
        count += 1
        nTermos += 1
    if ciclo == 0:
        ciclo = int(input('\nQuantos termos voce quer a mais? '))
        count = 11 - ciclo
print('Progressão finalizada com {} termos mostrados!'.format(nTermos))
print('ACABOU!')
"""
# Solução curso em vídeo
ciclo = 10
nTermos = 0
while ciclo != 0:
    nTermos = nTermos + ciclo
    while count <= nTermos:
        #an = a1 + (count - 1) * r # Usando a fórmula
        print(an, end= ' -> ')
        an = an + r # Sem usar a fórmula
        count += 1
    print('Pausa!')
    ciclo = int(input('Quantos termos voce quer a mais? '))
print('Progressão finalizada com {} termos mostrados!'.format(nTermos))
print('ACABOU!')
"""