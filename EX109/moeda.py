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
