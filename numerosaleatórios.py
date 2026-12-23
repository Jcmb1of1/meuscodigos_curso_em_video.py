from random import randint
'''num = (randint(1, 10), randint(1, 10), randint(1, 10), randint(1, 10), randint(1, 10))
maior = menor = 0
print(f'{num}')
for i, itens in enumerate(num):
    if i == 0:
        maior = num[i]
        menor = maior
    elif itens > maior:
        maior = num[i]
    elif itens < menor:
        menor = num[i]
print(f'Maior: {maior} Menor: {menor}')'''
num = (randint(1, 10), randint(1, 10), randint(1, 10), randint(1, 10), randint(1, 10))
print(f'Sequência: {num}\nMaior: {max(num)}\nMenor: {min(num)}')
#max() - mostra o maior numero
#min() - mostra o menor numero
#sorted() - mostra os itens da tupla em ordem (alfabética ou do menor pro maior)
#.index() = mostra a posição que um elemento específico está na tupla
