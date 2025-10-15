"""Crie um algorítmo que simule o funcionamento de um caixa eletrônico.
No início deverá ser perguntado o valor a ser sacado (inteiro)
No final será informado quantas cedulas de cada valor serão entregues.
Considerar cédulas de R$ 50,00, R$ 20,00, R$ 10,00 e R$ 1,00"""
#Minha solução
ced50 = ced20 = ced10 = ced1 = saldo = 0
dinheiro = int(input('Digite o valor que deseja sacar: R$ '))
while True:
    if dinheiro <= 0:
        break
    while dinheiro > 0:
        while dinheiro % 50 == 0 and dinheiro > 0:
            ced50 +=1
            dinheiro -= 50
            if dinheiro <= 0:
                break
        while dinheiro % 20 == 0 and dinheiro > 0 and dinheiro % 50 != 0:
            ced20 += 1
            dinheiro -= 20
            if dinheiro <= 0:
                break
        while dinheiro % 10 == 0 and dinheiro > 0 and dinheiro % 20 != 0:
            ced10 += 1
            dinheiro -= 10
            if dinheiro <= 0:
                break

        if dinheiro > 0 and dinheiro % 10 != 0 and dinheiro % 20 != 0 and dinheiro % 50 != 0:
            ced1 += 1
            dinheiro -= 1
print(f'{ced50} cedulas de R$ 50,00' if ced50 > 0 else '', end='')
print(f'\n{ced20} cedulas de R$ 20,00' if ced20 > 0 else '', end='')
print(f'\n{ced10} cedulas de R$ 10,00' if ced10 > 0 else '', end='')
print(f'\n{ced1} cedulas de R$ 1,00' if ced1 > 0 else '')



