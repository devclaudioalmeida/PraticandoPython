"""Crie um algorítmo que tenha uma tupla única
com nomes de produtos e seus respectivos preços na sequência.
No final mostre os preços organizando os dados em forma tabular."""
produtos = ('Arroz', 25, 'Feijão', 8, 'Batata', 5, 'Macarrão', 4, 'Cebola', 3.99, 'Alho', 21.98, 'Fogão', 899.90)
print('-' * 50)
print(f'{'LISTAGEM DE PREÇOS':^50}')
print('-' * 50)
for c in range (0, len(produtos)):
    if c % 2 == 0:
        #print('{:•<40} R$ '.format(produtos[c]), end='')
        print(f'{produtos[c]:•<38} R$ ', end='')
        #print('{}.'.format(produtos))
    else:
        print(f'{produtos[c]:>7.2f}')
        #print('{} '.format(produtos[c]))
print('-' * 50)