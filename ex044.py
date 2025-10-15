"""Escreva um algorítmo que leia o preço normal de um produto
e a forma de pagamento e calcule o valor a ser pago conforme
a forma de pagamento, ver dados abaixo:
-A vista (Dinheiro ou Cheque) 10% de desconto
-A vista no cartão 5% de desconto
-Até 2x no cartão preço normal
-3x ou mais no cartão 20% de acréscimo
"""
print('+='*40)
print('''Digite o valor do produto, em seguida escolha a forma
de pagamento conforme as opções abaixo:
a = A vista (Dinheiro ou Cheque)
b = A vista (Cartão de débito/crédito)
c = Parcelado até 2x no cartão de crédito
d = Parcelado em 3x ou mais no cartão de crédito''')
print('+='*40)
preco = float(input('Digite o preço normal do produto: R$ '))
pag = str(input('Escolha a forma de pagamento: ')).strip().lower()
if pag[0] == 'a':
    print('O preço para pagamento a vista (dinheiro ou cheque) é: R$ {:.2f}'.format(preco - (preco * 0.10)))
elif pag[0] == 'b':
    print('O preço para pagamento a vista (cartão de débito ou crédito) é: R$ {:.2f}'.format(preco - (preco * 0.05)))
elif pag[0] == 'c':
    parcela = preco / 2
    print('O preço para pagamento parcelado ate 2x é: R$ {:.2f}'.format(preco))
    print('Voce pagará 2 parcelas de R$ {:.2f}'.format(parcela))
elif pag[0] == 'd':
    qtdParcelas = int(input('Em quantas parcelas voce deseja pagar? '))
    print('O preço para pagamento parcelado em {}x é: R$ {:.2f}'.format(qtdParcelas, preco + (preco * 0.20)))
    print('O pagara {} parcelas de R$ {:.2f}'.format(qtdParcelas, ((preco + (preco * 0.20)) / qtdParcelas)))
else:
    print('Opção de pagamento inválida')
