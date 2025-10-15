"""Crie um algorítmo que leia duas notas de um aluno,
calcule sua média e mostre na tela uma mensagem
de acordo com sua média
-Média abaixo de 5.0 REPROVADO!
-Média entre 5.0 e 6.9 RECUPERAÇÃO!
-Média 7.0 ou maior APROVADO!
"""
n1 = float(input('Digite a primeira nota: '))
n2 = float(input('Digite a segunda nota: '))
media = (n1 + n2) / 2
if media < 5.0:
    print('Sua média foi {:.1f}. \033[1;31mREPROVADO!\033[m'.format(media))
elif media >= 7.0:
    print('Sua média foi {:.1f}. \033[1;32mAPROVADO!\033[m'.format(media))
else:
    print('Sua média foi {:.1f}. \033[1;33mEM RECUPERAÇÃO!\033[m'.format(media))