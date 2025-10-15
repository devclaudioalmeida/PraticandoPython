"""Crie um algoritmo que leia o nome e o peso de várias pessoas, guardando tudo em uma lista.
No final, mostre:
a) Quantas pessoas foram cadastradas.
b) Uma listagem com as pessoas mais pesadas.
c) Uma listagem com as pessoas mais leves.
Nota: Mais de 100 Kg pessoas mais pesadas
Menos de 70 Kg pessoas mais leves"""
pes = []
pesPes = []
pesLev = []
contPes = 0
pesoH = pesoL = 0
while True:
    dados = list()
    dados.append(str(input('Nome: ')).strip().title())
    dados.append(float(input('Peso: ')))
    if not pes:
        pesoH = pesoL = dados[1]
    else:
        if pesoH < dados[1]:
            pesoH = dados[1]
        if pesoL > dados[1]:
            pesoL = dados[1]
    pes.append(dados[:])
    dados.clear()
    contPes += 1
    continua = str(input('Deseja continuar [S/N]]? ')).strip().upper()
    while continua not in 'SsNn':
        continua = str(input('Deseja continuar [S/N]]? ')).strip().upper()
    if continua in 'Nn':
        break
for p in pes:
    if p[1] <= pesoL :
        pesLev.append(p)
    if p[1] >= pesoH:
        pesPes.append(p)

print(f'Foram cadastradas {contPes} pessoas!')
print(pes)
#pesoL = pesoH =pes[0][1]
print(f'lista das pessoas mais leves com o peso de {pesoL}: {pesLev}')
print(f'lista das pessoas mais pesadas com o peso de {pesoH}: {pesPes}')
