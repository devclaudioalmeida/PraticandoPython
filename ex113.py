"""Reescreva a função leiaInt() que fizemos no desafio 104, incluindo agora a possibilidade da digitação de um número
de tipo inválido. Aproveite e crie também uma função leiaFloat() com a mesma funcionalidade."""
def leia_int(msg):
    """
    -> Função criada para ler um número inteiro, aceita somente números inteiros enquanto nao for digitado
    um número inteiro não será feita a leitura e vai pedir para digitar o número novamente.
    :msg: Mensagem de solicitação para a captura do número
    :return: Retorna o número inteiro lido.
    """
    while True:
        try:
            i = int(input(msg))
            return i
        except (ValueError, TypeError):
            print(f'\033[0;31mERRO! Por favor digite um número inteiro válido!\033[m')
            #print(f'Infelizmente tivemos um problema em: {erro.__class__}')
            #continue
        except KeyboardInterrupt:
            print(f'\033[0;31mO usuário preferiu não digitar esse valor!\033[m')
            break
        #else:
            #return i

def leia_float(msg):
    """
    -> Função criada para ler um número real, aceita somente números reais, enquanto nao for digitado
    um número real não será feita a leitura e vai pedir para digitar o número novamente.
    :msg: Mensagem de solicitação para a captura do número
    :return: Retorna o número real lido.
    """
    while True:
        try:
            f = float(input(msg))
        except (ValueError, TypeError):
            print(f'\033[0;31mERRO! Por favor digite um número real válido!\033[m')
        except KeyboardInterrupt:
            print(f'\033[0;31mO usuário preferiu não digitar esse valor!\033[m')
            break
        else:
            return f


num = leia_int('Digite um número inteiro: ')
real = leia_float('Digite um número real: ')
print(f'O número inteiro digitado foi {num} e o real foi: {real}')
#help(leiaFloat)

