"""Crie um sistema modularizado que permita cadastrar pessoas pelo seu nome e idade em um arquivo de texto simples.
O sistema só vai ter 2 opções: Cadastrar uma nova pessoa e listar todas as pessoas cadastradas."""
from EX115 import arquivos, interface
#Programa Principal
while True:
    arq = 'teste.txt'
    if not arquivos.arquivo_existe(arq):
        arquivos.cria_arquivo(arq)
    interface.menu()
    opt = interface.leia_opcao('Sua opção: ')
    if opt == 'Ver Pessoas Cadastradas' :
        arquivos.leia_arquivo(arq)
    elif opt == 'Cadastrar Nova Pessoa' :
        arquivos.escreva_arquivo(arq)
    else:
        interface.cabecalho('SAINDO DO SISTEMA...')
        break