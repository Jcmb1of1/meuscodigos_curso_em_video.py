golstot = 0
golsporpartida = []
jogador = {
    'Nome': '',
    'Gols por partida': golsporpartida[:],
    'Total de gols': golstot
}
jogador['Nome'] = input('Nome do jogador: ')
partidas = int(input('partidas jogadas: '))
for i in range(partidas):
    gols = int(input(f'gols na partida {i+1}:\n'))
    jogador['Gols por partida'].append(gols)
    jogador['Total de gols'] += gols
print('-' * 30)
print(jogador)
print('-' * 30)
for k, v in jogador.items():
    print(f'{k} : {v}')
print('-' * 30)
for i, P in enumerate(jogador['Gols por partida']):
    print(f'Partida {i+1} com {P} gols')
print(f'Total de gols: {jogador["Total de gols"]}')