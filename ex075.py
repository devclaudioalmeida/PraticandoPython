"""Crie um algorítmo que leia quatro números
no teclado e guarde-os em uma tupla e no final mostre:
a) Quantas vezes apareceu o número 9
b) Em que posição foi digitado o primeiro valor 3
c) Quais foram os números pares"""
numTupla = (int(input('Digite um número: ')), int(input('Digite um número: ')),
            int(input('Digite um número: ')), int(input('Digite um número: ')))
print(numTupla)
print(f'O número 9 apareceu {numTupla.count(9)} vezes!')
if 3 in numTupla:
    print(f'O primeiro 3 foi digitado na {numTupla.index(3) + 1}ª posição!')
else:
    print('O valor 3 não foi digitado em nenhuma posição!')
print('Os números pares digitados foram: ', end='')
for c in range (0, len(numTupla)):
    print(f'{numTupla[c]} ' if numTupla[c] % 2 == 0 else '', end='')
