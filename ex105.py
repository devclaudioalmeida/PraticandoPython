"""Crie um algorítmo que tenha uma função chamada notas() que pode receber várias notas
de alunos e vai retornar um dicionário com as seguintes informações:

-A quantidade de notas
-A maior nota
-A menor nota
-A média da turma
-A situação (opcional)

Adicione também as docstrings da função"""

def notas(*n, sit=False):
    """
    -> Função para analisar notas e situação de vários alunos
    :param n: nota(s) do(s) aluno(s) obs: aceita várias notas
    :param sit:(opcional) informa a situação conforme a média
    :return: retorna um dicionário com os dados da turma
    """
    dados = dict()
    dados['total'] = len(n)
    dados['maior'] = max(n)
    dados['menor'] = min(n)
    dados['media'] = sum(n) / len(n)
    if sit:
        if dados['media'] > 7:
            dados['situação'] = 'BOA'
        elif dados['media'] > 5:
            dados['situação'] = 'RAZOÁVEL'
        else:
            dados['situação'] = 'RUIM'
    return dados


#Programa Principal
classe = notas(2, 5, 4, 9, sit=True)
print(classe)