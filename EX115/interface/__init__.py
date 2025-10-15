escolha = ('Ver Pessoas Cadastradas', 'Cadastrar Nova Pessoa', 'Sair')
def linha(tam=42):
    print('-' * tam)

def leia_opcao(msg):
    while True:
        try:

            op = int(input(f'\033[0;34m{msg}\033[m'))
            #if escolha[op] in escolha:
            if 1 <= op <= len(escolha)+1:
                return escolha[op-1]
            else:
                raise ValueError
        except (ValueError, TypeError):
            print(f'\033[0;31mERRO! Por favor digite uma opção válida!\033[m')
            menu(escolha)
        except IndexError:
            print(f'\033[0;31mERRO! Por favor digite uma opção válida!\033[m')
            menu(escolha)
        except KeyboardInterrupt:
            print(f'\033[0;31mO usuário preferiu não escolher nenhuma opção\033[m')
            break
def cabecalho (txt):
    linha(50)
    print(txt.center(50))
    linha(50)

def menu(opt=escolha):
    cabecalho('MENU PRINCIPAL')
    for c in range (1, len(opt)+1):
        print(f'\033[0;33m{c} \033[m- \033[0;34m{opt[c-1]}\033[m')
        #print('\033[0;33m2 \033[m- \033[0;34mCadastrar Nova Pessoa\033[m')
        #print('\033[0;33m3 \033[m- \033[0;34mSair\033[m')
    linha(50)