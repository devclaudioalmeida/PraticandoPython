"""Dentro do pacote utilidadesCEV que criamos no desafio 111, temos um módulo chamado dado. Crie uma função chamada
leiaDinheiro() que seja capaz de funcionar como a função input(), mas com uma validação de dados para aceitar
apenas valores que sejam monetários."""
from EX111.UtilidadesCEV import Moeda, Dado
#Programa Principal
val = Dado.leiaDinheiro('Digite o preço: R$ ')
#EX111.UtilidadesCEV.Moeda.resumo(valor, 10, 5)
Moeda.resumo(val, 10, 5)