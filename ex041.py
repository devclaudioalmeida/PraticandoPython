"""A confederação nacional de natação precisa de
um algorítmo que leia o ano de nascimento de um
atleta e mostre sua categoria conforme a idade:
-Até 9 anos = MIRIM
-Até 14 anos = INFANTIL
-Até 19 anos = JUNIOR
-Até 20 anos = SENIOR
-Acima de 20 anos = MASTER
"""
from datetime import date

anoNasc = int(input('Digite o ano de nascimento: '))
if (date.today().year - anoNasc) <= 9:
    print('Você tem {} anos e pode se inscrever na categoria \033[1;31mMIRIM\033[m'.format(date.today().year - anoNasc))
elif 9 < (date.today().year - anoNasc) <= 14:
    print('Você tem {} anos e pode se inscrever na categoria \033[1;32mINFANTIL\033[m'.format(date.today().year - anoNasc))
elif 14 < (date.today().year - anoNasc) <= 19:
    print('Você tem {} anos e pode se inscrever na categoria \033[1;33mJUNIOR\033[m'.format(date.today().year - anoNasc))
elif 19 < (date.today().year - anoNasc) <= 20:
    print('Voce tem {} anos e pode se inscrever na categoria \033[1;34mSENIOR\033[m'.format(date.today().year - anoNasc))
else:
    print('Voce tem {} anos e pode se inscrever na categoria \033[1;35mMASTER\033[m'.format(date.today().year - anoNasc))
