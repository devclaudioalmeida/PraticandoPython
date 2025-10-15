"""Crie um algorítmo que vai ler vários números e colocar em uma lista.
Depois disso crie duas listas extras que vão contar somente so valores
pares e impares respectivamente.
Ao final mostre o conteúdo das 3 listas geradas"""
lista082a = list()
lista082b = list()
lista082c = list()
while True:
    n = int(input('Digite um número: '))
    lista082a.append(n)
    op =str(input('Deseja continuar [S/N]? ')).strip()
    while op not in 'SsNn':
        op = str(input('Opção inválida. Deseja continuar [S/N]? '))
    if op in 'Nn':
        break
for num in lista082a:
    if num % 2 == 0:
        lista082b.append(num)
    else:
        lista082c.append(num)
print(f'A lista completa: {lista082a}')
print(f'A lista dos pares: {lista082b}')
print(f'A lista dos impares: {lista082c}')