"""Crie um algorítmo que leia o sexo de uma pessoa mas só aceite
os valores "M" ou "F" caso esteja errado peça a digitação novamente
até ter um valor correto."""
#Minha solução
sexo = ''
while sexo != 'M' and sexo != 'F':
    sexo = str(input('Digite seu sexo [ M / F ]:')).strip().upper()[0]
    if sexo not in 'MmFf':
        print('Opção inválida, tente de novo!')
print('Sexo {} registrado!'.format(sexo))

"""#Solução Guanabara Curso em vídeo
sexo = str(input('Digite seu sexo [ M / F ]:')).strip().upper()[0]
while sexo not in 'MmFf:
    sexo = str(input('Sexo inválido! Por favor informe seu sexo [ M / F ]:')).strip().upper()[0]
print('Sexo {} registrado!'.format(sexo))
"""