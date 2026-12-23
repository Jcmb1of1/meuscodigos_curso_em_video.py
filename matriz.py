matriz = [
    [ 0, 0, 0,],
    [ 0, 0, 0,],
    [ 0, 0, 0,]
]
somasdospares = somadascoolunas = 0
for i in range(3):
    for j in range(3):
        matriz[i][j] = int(input(f'Digite um valor para [{i}, {j}]: '))
        if matriz[i][j]%2 == 0:
            somasdospares += matriz[i][j]

for linha in matriz:
    print(f'[{linha[0]}] [{linha[1]}] [{linha[2]}]')
for i in range(3):
    somadascoolunas += matriz[i][2]
print(f'Soma dos pares: {somasdospares}')
print(f'Soma dos numeros da última coluna: {somadascoolunas}')
print(f'Maior valor da segunda linha: {max(matriz[1])}')
#não consegui