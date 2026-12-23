
valores, pares, impares = [], [], []
while True:
    a = int(input('Digite um valor\n'))
    valores.append(a)
    while True:
        escolha = str(input('Quer continuar? [S/N]')).strip().lower()
        if escolha in ['n', 'nao']:
            break
        elif escolha in ['s', 'sim']:
            break
        else:
            print('Digite algo válido!')
    if escolha in ['n', 'nao']:
        break
for v in valores:
    if v % 2 == 0:
        pares.append(v)
    else:
        impares.append(v)
print(f'Numeros digitados: {valores}\nPares: {pares}\nImpares: {impares}')
