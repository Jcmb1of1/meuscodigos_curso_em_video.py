from random import randint as rint
from time import sleep as s
from operator import itemgetter
i = 1
jogadas = {
    'jogador 1': rint(1, 6),
    'jogador 2': rint(1, 6),
    'jogador 3': rint(1, 6),
    'jogador 4': rint(1, 6)
}
print('Sorteados: ')
for k, v in jogadas.items():
    print(f'{k} : {v}')
    s(1)
print('-' * 30)
ranking = dict()
ranking = sorted(jogadas.items(), key=itemgetter(1), reverse=True)
for k, v in ranking:
    print(f'{i}° Lugar: {k} - {v}')
    s(1)
    i += 1