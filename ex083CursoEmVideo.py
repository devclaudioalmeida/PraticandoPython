#Solução proposta por Curso em vídeo.
expressao = str(input('Digite um expressão: ')).strip().lower()
pilha = []
i = 0
for simb in expressao:
    if simb == '(':
        pilha.append(simb)
    elif simb == ')':
        if len(pilha) > 0:
            pilha.pop()
        else:
            pilha.append(')')
            #break
if len(pilha) == 0:
    print('Expressão validada!')
else:
    print('A expressão é inválida')