print('impares multiplos de 3 entre até 500')
soma = 0
QuantImp = 0
for i in range(1, 501):
    if i%3 == 0 and i%2 != 0:
        print(i)
        soma += i
        QuantImp += 1
print(f'Quantidade de ímpares: {QuantImp}\nSoma dos multiplos de 3: {soma}')