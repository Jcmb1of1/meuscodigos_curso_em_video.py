from random import randint
vitorias = 0
resp = ' '
while True:
    computador = randint(0, 10)
    escolha = int(input('Digite um numero!!\n'))
    parouimpar = str(input('Par ou Impar?\n')).strip().lower()[0]
    if parouimpar in 'p':
        print('Você escolheu: PAR\n')
        print(f'{escolha} + {computador} = {computador + escolha}')
        if (escolha + computador) % 2 == 0:
            print('Você VENCEU!!')
            vitorias += 1
        else:
                print('Você perdeu...\n')
                break
    elif parouimpar in 'i':
        print('Você escolheu: IMPAR\n')
        print(f'{escolha} + {computador} = {computador + escolha}')
        if (escolha + computador) % 2 != 0:
            print('Você VENCEU!!')
            vitorias += 1
        else:
            print('Você perdeu...\n')
            break
    else:
        print('Digite apenas par ou impar\n')
print(f'Você venceu... {vitorias} partidas!!' if vitorias > 1 or vitorias < 1 else f'Você venceu {vitorias} partida')

