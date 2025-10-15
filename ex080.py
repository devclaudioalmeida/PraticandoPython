"""Crie um algorítmo qem que o usuário possa digitar 5 valores numéricos
e coloque-os em uma lista já na posição correta de inserção,
sem usar o sort(). No final mostre a lista ordenada na tela."""
numb = list()
'''
#Minha solução fiz alguns testes e funcionou mas não tenho certeza se está correta
for c in range(0 ,5):
    n = int(input('Digite um número'))
    if c == 0:
        numb.append(n)
        print(f'O número foi adicionado no final da lista.')
    else:
        if n > max(numb):
            numb.append(n)
            print(f'O número foi adicionado no final da lista.')
        elif n < min(numb):
            numb.insert(0, n)
            print(f'O número foi adicionado no inicio.')
        elif n < numb[c - 1]:
            if n < numb[c-2] and c-2 > 0:
                numb.insert(c - 2, n)
                print(f'O número foi adicionado na posição {c - 2}')
            elif n < numb[c-3] and c-3 > 0:
                numb.insert(c - 3, n)
                print(f'O número foi adicionado na posição {c - 3}')
            else:
                numb.insert(c - 1, n)
                print(f'O número foi adicionado na posição {c - 1}')
        elif n > numb[c - 1]:
            numb.insert(c, n)
'''
# Solução curso em vídeo
for c in range(0 ,5):
    n = int(input('Digite um número'))
    if c == 0 or n > max(numb):
        numb.append(n)
        print(f'O número foi adicionado no final da lista.')
    else:
        pos = 0
        while pos < len(numb):
            if n <= numb[pos]:
                numb.insert(pos, n)
                print(f'O número foi adicionado na posição {pos}')
                break
            pos += 1
print(numb)