"""Crie um algorítmo que leia uma frase e diga
se ela é um palíndromo, desconsiderando os espaços.
Nota: Palíndromo é uma frase que lida de trás para frente
e de frente para trás tem o mesmo sentido.
Ex: APÓS A SOPA
A SACADA DA CASA
A TORRE DA DERROTA
O LOBO AMA O BOLO
ANOTARAM A DATA DA MARATONA"""
frase = str(input('Digite uma frase: ')).strip().lower()
fraseSemEsp = frase.replace(' ', '')
semEspInvert = ''
#semEspInvert = ''.join(reversed(fraseSemEsp)) #Solução sem o for com a função reversed
#semEspInvert = fraseSemEsp[::-1] #Soluçao sem o for com varredura reversa
for c in range (len(fraseSemEsp) - 1, -1, -1):
    semEspInvert += fraseSemEsp[c]
print(frase)
print(fraseSemEsp)
print(semEspInvert)
if fraseSemEsp == semEspInvert:
    print(' A frase "{}" é um palíndromo!'.format(frase))
else:
    print('A frase "{}" não é um palíndromo!'.format(frase))
