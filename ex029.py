"""Escreva um algorítmo que leia a velocidade de um carro.
Se ele ultrapassar a velocidade de 80Km por hora mostre uma mensagem
dizendo que ele fo multado.
A multa vai custar R$ 7,00 por cada Km de velocidade excedida
"""
v = float(input('Qual velocidade registrada em Km: '))
if v > 80.0:
    print('Voce foi multado!')
    valorMulta = 7 * (v - 80.0)
    print('Voce terá que pagar R$ {:.2f} de multa!'.format(valorMulta))
print('Tenha um bom dia, dirija com segurança!')

