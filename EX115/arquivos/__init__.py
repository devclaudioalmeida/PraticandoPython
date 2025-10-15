from EX115.interface import *
from EX115.dados import *

def arquivo_existe(arq):
    try:
        a = open(arq, 'rt')
        a.close()
        return True
    except FileNotFoundError:
        return False

def cria_arquivo(arq):
    try:
        a = open(arq, 'wt+')
        a.close()
        print(f'Arquivo {arq} criado com sucesso.')
    except():
        print('Não foi possível criar o arquivo!')

def leia_arquivo (arq):
    try:
        a = open(arq, 'rt')
        cabecalho('PESSOAS CADASTRADAS')
        for l in a:
            dado = l.split(';')
            dado[1] = dado[1].replace('\n', '')
            print(f'{dado[0]:<40}{dado[1]:>3} anos')
        #print(a.read())
        a.close()
    except():
        print("Erro ao ler o arquivo")


def escreva_arquivo (arq, n='<desconhecido>', i=0):
    try:
        a = open(arq, 'at')
        cabecalho('CADASTRANDO UMA NOVA PESSOA')
        n = leia_nome('Digite o nome: ')
        i = leia_idade("Digite a idade: ")
        a.write(f'{n};{i}\n')
        print(f'Registro de {n} adicionado com sucesso.')
        a.close()
    except ():
        print('Erro ao salvar dados. Não foi possível a alteração.')


