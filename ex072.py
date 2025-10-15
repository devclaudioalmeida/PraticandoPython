"""Crie um algorítmo que uma tupla totalmente preenchida
com uma contagem por extenso de zero até 20.
O algoritmo deverá ler um número de 0 a 20 pelo teclado
e mostrá-lo por extenso.
"""
nExtenso = ('Zero', 'Um', 'Dois', 'Três', 'Quatro', 'Cinco', 'Seis', 'Sete',
            'Oito', 'Nove', 'Dez', 'Onze', 'Doze', 'Treze', 'Catorze', 'Quinze',
            'Dezesseis', 'Dezessete', 'Dezoito', 'Dezenove', 'Vinte')
n = int(input('Digite um número entre 0 e 20: '))
while not 0 <= n <= 20:
    print('Escolha inválida! Tente Novamente.')
    n = int(input('Digite um número entre 0 e 20: '))
print(f'O número escolhido foi: {nExtenso[n]}')