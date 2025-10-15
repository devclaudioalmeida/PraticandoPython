"""Crie um algorítmo onde o usuário possa digitar sete valores numéricos
e cadastre-os em uma lista única que mantenha separados so valores pares e impares.
No final mostre os valores pares e impares em ordem crescente."""
lista = [[], []]
for c in range(1, 8):
    num = int(input(f'Digite o {c}º valor: '))
    #Solução simplificada
    if num % 2 == 0:
        lista[0].append(num)
    elif num % 2 != 0:
        lista[1].append(num)
lista[0].sort()
lista[1].sort()
'''       
    #Solução complexa sem o sort
    if num % 2 == 0 and not lista[0]:
        lista[0].append(num)
    elif num % 2 != 0 and not lista[1]:
        lista[1].append(num)
    else:
        if num % 2 == 0:
            pos = 0
            while pos < len(lista[0]):
                if num <= lista[0][pos]:
                    lista[0].insert(pos, num)
                    break
                if num > max(lista[1]):
                    lista[0].append(num)
                    break
                pos += 1
        else:
            pos = 0
            while pos < len(lista[1]):
                if num <= lista[1][pos]:
                    lista[1].insert(pos, num)
                    break
                if num > max(lista[1]):
                    lista[1].append(num)
                    break
                pos += 1
'''
#print(len(lista[0]), len(lista[1]))
print(f'os elementos da lista composta são: {lista}')
print(f'Os valores pares são: {lista[0]}')
print(f'Os valores impares são: {lista[1]}')

