"""Crie um algorítmo que verifique se um site está acessível pelo computador usado.
Exemplo usado no CEV: (pudim.com.br)."""
from urllib import request, error
try:
    site = request.urlopen("https://pudim.com.br")
    print("Conexão estabelecida com sucesso!")
except error.URLError:
    print("Erro na conexão com a internet ou a URL não foi encontrada")
#else:
    #print("Conexão estabelecida com sucesso!")