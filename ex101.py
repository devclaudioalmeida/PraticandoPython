"""Crie um algorítmo que tenha uma função chamada voto() que vai receber como parametro
o ano de nascimento de uma pessoa, retornando o valor literal indicando se uma pessoa
tem voto NEGADO, OPCIONAL ou OBRIGATÓRIO nas eleições."""
def idade (ano):
    """
    -> Função criada para calcular a idade de uma pessoa recebendo como parãmetro o ano de seu nascimento
    :param ano: ano de nascimento da pessoa
    :return: idade da pessoa
    """
    from datetime import date
    idd = date.today().year - ano
    return idd

def voto(n):
    """
    -> Função criada para saber se a pessoa vota ou não recebendo como parâmetro a sua idade.
    :param n: idade da pessoa
    :return: Resultado: (Não vota, Voto Obrigatório ou Voto Facultativo)
    """
    resultado =''
    if 16 <= n <= 18 or n >= 65:
        resultado = 'O voto é Facultativo!'
    elif 18 < n < 65:
        resultado = 'O Voto é Obrigatório!'
    else:
        resultado = 'Não vota ainda!'
    return resultado


#Programa principal
nsc = int(input('Digite o ano de seu Nascimento: '))
old = idade(nsc)
resp = voto(old)
print(f'Pessoas nascidas em {nsc} estão com {old} anos de idade: {resp}')