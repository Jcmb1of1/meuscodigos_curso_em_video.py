from random import randint as rand
from time import sleep as s
def sorteia(lista):
    print('Sorteando valores:')
    for i in range(5):
        s(1)
        lista.append(rand(1, 10))
        print(f'{lista[i]}', end=' ')
def soma(lista):
    soma = 0
    for nums in lista:
        if nums % 2 == 0:
            soma += nums
    print(f'soma dos valores pares de {lista}: {soma}')

lista=[]
sorteia(lista)
s(1)
print()
soma(lista)

