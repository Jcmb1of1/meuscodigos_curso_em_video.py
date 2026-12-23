tupla = (int(input('Digite um número:\n')),
    int(input('Outro:\n')),
    int(input('Mais um:\n')),
    int(input('O último:\n')))
pares = 0
print(f'QUantidade de vezes que o numero 9 aparece na tupla: {tupla.count(9)}')
if 3 in tupla:
    tres = tupla.index(3)
    print(f'O três aparece na {tres+1}ª posição ')
else:
    print('O três não está presente.')
for numero in tupla:
    if numero % 2 == 0:
        pares += 1
print(f'Valores pares na tupla: {pares}')