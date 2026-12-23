
jogadores = []

while True:
    golstot = 0
    golsporpartida = []
    jogador = {
        'Nome': '',
        'Gols por partida': golsporpartida,
        'Total de gols': golstot
    }
    jogador['Nome'] = input('Nome do jogador: ')
    partidas = int(input('partidas jogadas: '))
    for i in range(partidas):
        gols = int(input(f'gols na partida {i+1}:\n'))
        jogador['Gols por partida'].append(gols)
        jogador['Total de gols'] += gols
    esc = input('Quer continuar? [S/N]: ').lower()
    jogadores.append(jogador.copy())
    if esc in 'n':
        break
for i in range(len(jogadores)):
    print(f'{i+1} {jogadores[i]["Nome"]} fez {jogadores[i]["Gols por partida"]} nas partidas. Total de gols: {jogadores[i]["Total de gols"]}')

while True:
    user = int(input('Quer ver os detalhes de qual jogador?\n'))
    if user == 999:
        break
    elif 1 > user  or user > len(jogadores):
        print('Erro')
    else:
        print(f'Detalhes do jogador {jogadores[user-1]["Nome"]}')
        for i in range(len(jogadores[user-1]["Gols por partida"])):
            print(f'Partida {i+1}: {jogadores[user-1]["Gols por partida"][i]} gols')

print('TCHAU')
