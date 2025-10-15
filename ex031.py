"""Escreva um algorítmo que pergunte a distância de uma viagem em KM.
Calcule o valor da passagem cobrando R$ 0,50 por Km em viagens até 200 KM.
Acima de 200 KM será cobrado o valor de R$ 0,45 por KM
"""

#Minha solução
dist = float(input('Digite a distância da viagem: '))
if dist > 200:
    valorPagar = dist * 0.45
    print('O valor da passagem será: R$ {:.2f}'.format(valorPagar))
else:
    valorPagar = dist * 0.50
    print('O valor da passagem é: R$ {:.2f}'.format(valorPagar))

#solução simplificada
valorPagar = dist * 0.45 if dist > 200 else dist * 0.50
print('Total a pagar: R$ {:.2f}'.format(valorPagar))
