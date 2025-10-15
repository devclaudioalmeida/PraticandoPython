def aumentar (v=0, p=0, f=False ):
    #return moeda.aumentar(v, p)
    res = v + (v * p / 100)
    return res if not f else moeda(res)
def diminuir(v=0, p=0, f=False):
    res = v - (v * p / 100)
    return res if f is False else moeda(res)
def dobro(v=0, f=False):
    res = v * 2
    return res if not f else moeda(res)
def metade(v=0, f=False):
    res = v / 2
    return res if f is False else moeda(res)
def moeda(v=0, m='R$'):
    return f'{m}{v:>8.2f}'.replace('.', ',')
def resumo(v, a, d):
    print('-' * 48)
    print('Resumo!'.center(48))
    print('-' * 48)
    print(f'Preço Analisado: \t\t\t\t\t{moeda(v)}')
    print(f'O dobro do preço: \t\t\t\t\t{dobro(v, True)}')
    print(f'A metade do preço: \t\t\t\t\t{metade(v,True)}')
    print(f'Preço com {d}% de desconto é: \t\t{diminuir(v, d, True)}')
    print(f'Preço com {a}% de acréscimo é: \t\t{aumentar(v, a, True)}')
    print('-' * 48)
