"""Desenvolva um algorítmo que leia a altura e o peso
de uma pessoa, calcule seu IMC e mostre a situação
conforme a tabela abaixo:
Abaixo de 18.5 = Abaixo do peso
Entre 18.5 e 25 = Peso ideal
Entre 25 e 30 = Sobrepeso
Entre 30 e 40 = Obesidade
Acima de 40 = Obesidade mórbida
dados: IMC = peso / altura²
peso em Kg e altura em metros
"""
peso = float(input('Digite seu peso em Kg: '))
altura = float(input('Digite sua altura em metros: '))
imc = peso / (altura ** 2)
if imc < 18.5:
    print('Seu IMC é {:.2f}. Você está abaixo do seu peso ideal!'.format(imc))
elif 18.5 <= imc < 25:
    print('Seu IMC é {:.2f}. Você está no seu peso ideal!'.format(imc))
elif 25 <= imc < 30:
    print('Seu IMC é {:.2f}. Você está acima do seu peso ideal!'.format(imc))
elif 30 <= imc < 40:
    print('Seu IMC é {:.2f}. Você está com obesidade!'.format(imc))
else:
    print('Seu IMC é {:.2f}. Voce está com obesidade mórbida!'.format(imc))
