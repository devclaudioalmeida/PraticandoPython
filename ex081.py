"""Crie um algorítmo que vai ler vários números e colocá-los em uma lista.
Depos disso mostre:
a) quantos valores foram digitados.
b) A lista de valores ordenada de forma decrescente
c) Se o valor 5 foi ou não digitado e se ele está ou não na lista."""
lista081 = list()
cont081 = 0
while True:
    n = int(input('Digite um número:'))
    lista081.append(n)
    cont081 +=1
    op =str(input('Deseja continuar [S/N]? ')).strip()
    while op not in 'SsNn':
        op = str(input('Opção inválida. Deseja continuar [S/N]? '))
    if op in 'Nn':
        break
lista081.sort(reverse=True)
print('=~' * 30)
print(f'Foram digitados {cont081} valores')
print(f'Você digitou os números: {lista081}')
if 5 in lista081:
    print(f'O valor 5 está na posição {lista081.index(5)}!')
else:
    print('Não foi digitado o valor 5!')