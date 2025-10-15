"""Crie um algorítmo que leia o nome de uma cidade
e diga se ela começa ou não com o nome "SANTO"
"""
cidade = str(input('Digite o nome da sua cidade: ')).strip()
cidade = cidade.title()
print(cidade.find('Santo', 0,5))
print('Santo' in cidade[0:5])
print('O nome da cidade tem "Santo"? {}'.format(cidade[:5].upper() == 'SANTO'))