x = int(input('Digite um numero inteiro: '))
divs = 0
for i in range(1, x+1):

    if x%i == 0:
        print(f'\033[32m{i}', end=' ')
        divs += 1
        #print(f'Divisor de {x}: {i}')
    else:
        print(f'\033[31m{i}', end=' ')
print(f'\nquantidade divisores de {x}: {divs}\n')
if divs == 2:
    print(f'O numero {x} é primo.')
else:
    print(f'O numero {x} não é primo.')
