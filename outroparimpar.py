lista = [[], []]
for i in range(7):
    num = int(input('Digite um valor:\n'))
    if num % 2 == 0:
        lista[0].append(num)
    else:
        lista[1].append(num)
lista[0].sort()
lista[1].sort()
lista.sort()
print(f'NUmeros: {lista}')
print(f'Valores pares: {lista[0]}')
print(f'Valores impares: {lista[1]}')