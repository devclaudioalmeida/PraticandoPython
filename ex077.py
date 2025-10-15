"""Crie um algorítmo que tenha uma tupla com várias palavras (NÃO USAR ACENTOS)
Depois disso você deve mostrar para cada palavra quais são as suas vogais."""
palavras = ('sabao', 'computador', 'geladeira', 'salgado', 'norte', 'sul', 'leitão')
for c in range (0, len(palavras)):
    print(f'Palavra = {palavras[c].upper()} -> As vogais são:', end='')
    for d in range(0, len(palavras[c])):
        if palavras[c][d] in 'AaEeIiOoUuÃã':
            print(f' {palavras[c][d]} ', end='')
    print('')