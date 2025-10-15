"""Crie um algorítmo que leia uma expressão qualquer que use parenteses.
Seu algorítmo deverá analisar se a expressão passada está com
os parenteses estão abertos e fechados na ordem correta."""
exp = str(input('Digite um expressão: ')).strip().lower()
contA= 0 # Variável para contar os "("
contF= 0 # Variável para contar os ")"
i = 0
while True:
    if exp[i] == ')' and contA < contF:
        print('A expressão é inválida')
        break
    if exp[i] == '(':
        contA += 1
    if exp[i] == ')':
        contF += 1
    i += 1
    if i == len(exp):
        break
if contA == contF:
    print('Expressão validada!')
else:
    print('A expressão é inválida')