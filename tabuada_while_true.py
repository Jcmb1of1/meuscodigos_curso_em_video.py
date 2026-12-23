while True:
    n = int(input('Digite um numero para ver sua tabuada:\n'))
    if n < 0:
        break
    else:
        for i in range (1, 11):
            print(f'{n} x {i} = {n * i}')
print('Programa encerrado.')