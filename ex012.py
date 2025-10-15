"""Faça um algorítmo que leia um preço de um produto
e mostre seu novo preço com 5% de desconto"""

p = float(input('Digite o preço do produto: R$ '))
print('O preço original do produto é: R$ {:.2f}\nCom 5% de desconto será: R$ {:.2f} '.format(p, p*0.95))
