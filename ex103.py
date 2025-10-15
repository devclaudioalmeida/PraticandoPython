"""Faça um algorítmo que tenha uma função chamada ficha(), que tenha dois parâmetros opcionais:
O nome de um jogador e quantos gols ele marcou.
O algorítmo deverá ser capaz de mostrar a ficha do jogador
mesmo que algum dado não tenha sido informado corretamente."""

def ficha(p='<Desconhecido>', n=0):
    """
    ->Função que le o nome de um jogador e informa quantos gols ele marcou.
    :param p: (string) Nome do Jogador. O campo é opcional, valor padrão: <desconhecido>
    :param n: (int) Numero de gos marcados. O campo é opcional, valor padrão: 0
    :return: (string) mensagem com o nome do jogador e o número de gols marcados
    """
    return f'O jogador {p} fez {n} gols no campeonato!'
nome = str(input('Digite o nome do Jogador: ')).strip()
gols = str(input('Digite a quantidade de gols marcados: ')).strip()
if gols.isnumeric():
    gols = int(gols)
else:
    gols = 0
if nome.strip() == '':
    print(ficha(n=gols))
else:
    print(ficha(nome, gols))