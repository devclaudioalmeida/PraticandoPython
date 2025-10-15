"""Crie um algorítmo que mostre a tabuada de vários números
um de cada vez para cada valor digitado pelo usuário
o programa será interrompido quando o valor
solicitado for negativo"""
c = 0
while True:
    print('~' * 20)
    n = int(input('Digite um número para mostrar sua tabuada, digite 0 ou -1 para sair.'))  # Aqui solicita um novo número para sia tabuada, tem que ser maior que 0
    print('~' * 20)
    if n <= 0: # Caso o usuário digite 0 ou menor encerra o algorítmo
        break
    while True: # Aqui inicia a criação da Tabuada do número solicitado
        c += 1
        print(f'{n} x {c:2} = {n * c}')
        if c >= 10:
            break # Aqui termina a criação da Tabuada
    c = 0 # Reinicia o contador para uma nova tabuada
print('FIM DO PROGRAMA, OBRIGADO POR UTILIZAR!')