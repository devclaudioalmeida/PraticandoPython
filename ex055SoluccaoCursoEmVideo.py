maiorPeso = 0
menorPeso = 0
for p in range (1, 6):
    peso = float(input('Digite o peso da pessoa n⁰ {} em Kg: '.format(p)))
    if p == 1:
        maiorPeso = menorPeso = peso
    else:
        if peso > maiorPeso:
            maiorPeso = peso
        if peso < menorPeso:
            menorPeso = peso
print('O maior peso foi: {:.1f} Kg'.format(maiorPeso))
print('O menor peso foi: {:.1f} Kg'.format(menorPeso))