import random
import time
jogos = []
gerados = int(input('quantos jogos serão gerados?: '))

for i in range(gerados):
    jogos.append(list())
for jogo in jogos:

    while len(jogo) < 6:
        aleatorio = random.randint(1, 60)
        if aleatorio not in jogo:
            jogo.append(aleatorio)

print('Jogos gerados:')
print('-' * 30)
for i, jogo in enumerate(jogos):
    jogo.sort()
    print(f'Jogo {i+1}: {jogo}')
    time.sleep(1)
    print('-' * 30)