from time import sleep as s
def titulo(msg):
    print('-' * len(msg))
    print(msg)
    print('-' * len(msg))

while True:
    titulo('SISTEMA DE AJUDA')
    func = str(input('Digite o nome da função que quer saber a funcionalidade\n')).lower().strip()

    if func in 'fim':
        print('Obrigado por usar o sistema!')
        break
    else:
        print(f'Buscando as funcionalidade de {func}...')
        s(1)
        help(func)
        s(1)


#ele adicionou as cores, eu não quis, e fez uma função para ajuda, eu só fiz o título, 5/10 sinceramente.