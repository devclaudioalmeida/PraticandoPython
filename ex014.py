"""Escreva um algorítmo que leia uma temperatura em
graus célsius e converta em graus fahrenheit
Formula de conversão:
(C x 9/5) + 32 = F
C = temperatura em célsius
F = temperatura em fahrenheit"""
c = float(input('Digite a temperatura em graus cèlsius: '))
print('{:.2f} graus célsius equivale a {:.2f} graus fahrenheit'.format(c, ((c*9/5)+32)))