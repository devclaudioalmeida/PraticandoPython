"""Crie um algorítmo que faça a soma de todos
os números impares que são múltiplos de 3 que
estão entre o intervalo de 1 a 500"""
soma = 0
count = 0
for c in range(1, 501, 2): # Não tinha aplicado, agora fiz a otimização do exercício anterior
    if c % 3 == 0:
        soma += c
        count += 1
print('A soma de todos os {} valores é: {}'.format(count, soma))