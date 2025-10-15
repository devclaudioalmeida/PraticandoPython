"""Crie um algorítmo que leia nome, ano de nascimento e carteira de trabalho, e cadastre-os(com idade)
em um dicionário se por acaso a carteira de trabalho for diferente de zero, o dicionário receberá também o
ano de contratação e o salário. Calcule e acrescente, além da idade, com quantos anos a pessoa vai se aposentar.
Obs: considerar 35 amos de contribuição para aposentadoria"""
from datetime import date
from datetime import datetime
trabal = dict()
trabal['Nome'] = str(input('Digite o nome: ')).strip().title()
trabal['Idade'] = datetime.now().year - int(input('Digite o ano do seu nascimento: ')) #vem do datetime
trabal['CTPS'] = int(input('Número da carteira de trabalho (digite 0 se não tiver):'))
while trabal['CTPS'] < 0:
    trabal['CTPS'] = int(input('Digite um número valido para a carteira de trabalho (digite 0 se não tiver):'))
if trabal['CTPS'] > 0:
    trabal['Ano de Contratação'] = int(input('Digite o ano de sua contratação: '))
    trabal['Salário'] = float(input('Informe seu salario: R$ '))
    trabal['Idade para Aposentadoria'] = trabal['Idade'] + (35 -(date.today().year - trabal['Ano de Contratação'])) #vem do date
print('=' * 30)
print(trabal)
print('=' * 30)
for k, v in trabal.items():
    print(f'{k}: {v}')
print('=' * 30)