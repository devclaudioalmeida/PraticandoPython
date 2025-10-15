"""Crie um algorítmo que leia uma frase e informe:
* Quantas vezes aparece a letra "A"
* Em que posição ela aparece a primeira vez
* Em que posição ela aparece a última vez"""
frase = str(input('Digite uma frase: ')).strip().lower()
#frase = frase.lower()
print('A frase contem {} letras "a"!'.format(frase.count('a')))
print('A primeira vez que a frase apresenta a letra "a" é na posição {}'.format(frase.find('a')+1))
print('A ultima vez que a frase apresenta a letra "a" é na posição {}'.format(frase.rfind('a')+1))