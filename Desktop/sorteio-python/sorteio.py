'''
Um treinador quer escolher aleatoriamente um jogador para começar a 
partida. Faça um programa que leia o nome de 5 jogadores e sorteie um 
deles.

'''
#módulo random função choice para sorteio aleatório de string
from random import choice

jogador1 = str(input('1º Jogador: '))
jogador2 = str(input('2º Jogador: '))
jogador3 = str(input('3º Jogador: '))
jogador4 = str(input('4º Jogador: '))
jogador5 = str(input('5º Jogador: '))

#criamos uma lista para receber os jogadores 
lista = [jogador1, jogador2, jogador3, jogador4, jogador5]
#função choice para sortear aleatóriamente um jogador(a)
sorteio = choice(lista)
#exibindo o jogador(a) sorteado(a)
print(f'Jogador(a) sorteado : {sorteio}')
