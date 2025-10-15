def leiaInt(msg):
    """
    -> Função criada para ler um número inteiro, aceita somente números inteiros enquanto nao for digitado
    um número inteiro não será feita a leitura e vai pedir para digitar o número novamente.
    :return: Retorna o número lido.
    """
    while True:
        n = str(input(msg)).strip()
        if n.isnumeric():
            n = int(n)
            break
        print(f'\033[0;31mERRO! Por favor digite um número inteiro válido!\033[m')
    return n

def leiaDinheiro(msg):
    while True:
        valor = str(input(msg)).strip().replace(',', '.')
        if valor.isalpha() or valor == '':
            print(f'\033[0;31mERRO! \"{valor}\" não é um preço válido!!\033[m')
        else:
            break
    return float(valor)