from time import sleep as s
def contagem(inicio, fim, passo):
    print(f'contagem de {inicio} até {fim} de {abs(passo)} em {abs(passo)}')
    if passo == 0 and inicio > fim: #10, 0, 0 =
        for i in range(inicio, fim-1, -1):
            print(f'{i}', end=' ')
            s(0.25)
    elif passo == 0 and inicio < fim: #0, 10, 0 =
        for i in range(inicio, fim+1, 1):
            print(f'{i}', end=' ')
            s(0.25)
    elif inicio > fim and passo < 0: #10, 0, -1 =
        for i in range(inicio, fim-1, passo):
            print(f'{i}', end=' ')
            s(0.25)
    elif passo == 1 or passo < 0 or fim > inicio: #0, 10, 1
        passo = abs(passo)
        for i in range(inicio, fim+1, passo):
            print(f'{i}', end=' ')
            s(0.25)

    print('\nFIM')


'''for i in range(11):
    print(f'{i}', end=' ')
    s(0.25)
print()
for i in range(10, -1, -2):
    print(f'{i}', end=' ')
    s(0.25)
print()'''
contagem(1, 10, 1)
contagem(10, 0, -2)

print('\n---------AGORA É SUA VEZ---------')
inicio = int(input('Inicio: '))
fim = int(input('Fim: '))
passo = int(input('Passo: '))
contagem(inicio, fim, passo)


