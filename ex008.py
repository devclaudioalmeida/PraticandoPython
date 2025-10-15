"""Crie um algorítimo que leia um
valor em metros e o exiba convertido
em quilômetros, hectômetros, decâmetros,
decímetros, centímetros e milímetros"""

m = float(input('Digite o valor em metros: '))
print('{} metros é igual a {:.3f} decâmetros ou {:.3f} hectômetros ou {:.3f} Quilômetros!'.format(m, m/10,m/100, m/1000))
print('{} metros é igual a {:.3f} decímetros ou {:.3f} centímetros ou {:.3f} milímetros!'.format(m, m*10,m*100, m*1000))