"""Crie um algorítmo que leia seis números
inteiros e mostra a soma apenas daqueles
que forem pares, desconsiderar os números
impares digitados."""
soma = 0
count = 0
for c in range(1 , 7):
    n = int(input('Digite o {}⁰ valor: '.format(c)))
    if n % 2 == 0:
        soma += n
        count += 1
print('O valor da soma dos {} números pares que você informou foi: {}'.format(count, soma))
