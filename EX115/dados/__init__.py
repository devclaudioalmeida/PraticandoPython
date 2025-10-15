def valida_nome(texto):
    # Retorna True se todos os caracteres são letras (isalpha()) OU espaços (isspace())
    return all(c.isalpha() or c.isspace() for c in texto)

def leia_nome(msg):
    while True:
        try:
            nome = str(input(msg)).strip().title()
            while True:
                if valida_nome(nome):
                    return nome
                else:
                    raise ValueError ('A entrada não pode conter números ou caractéres especiais.')
        except ValueError as e:
            print(f'\033[0;31mERRO! {e}. Por favor digite o nome corretamente!\033[m')
        except TypeError as e:
            print(f'\033[0;31mERRO! {e}. Por favor digite o nome corretamente!\033[m')
        except KeyboardInterrupt:
            print(f'\033[0;31mO usuário preferiu não digitar esse valor!\033[m')
            break


def leia_idade(msg):
    while True:
        try:
            idade = int(input(msg))
            return idade
        except (ValueError, TypeError):
            print(f'\033[0;31mERRO! Para esse campo só é aceito um número inteiro!\033[m')
        except KeyboardInterrupt:
            print(f'\033[0;31mO usuário preferiu não digitar esse valor!\033[m')
            break
