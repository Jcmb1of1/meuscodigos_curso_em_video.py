from time import sleep as s
def maior(*nums):
    maior = menor = 0
    for i, val in enumerate(nums):
        if i == 0:
            maior = val
            menor = val
        else:
            if val > maior:
                maior = val
            elif val < menor:
                menor = val
    print(f'Valores recebidos abaixo / Ao todo {len(nums)}')
    for val in nums:
        print(f'{val} -> ', end= ' ')
        s(0.5)
    print(f'Maior numero: {maior}')


maior(2, 5, 8, 1, 9)
maior(100, 1)


'''maior = menor = 0
for i, val in enumerate(nums):
    if i == 0:
        maior = val
        menor = val
    else:
        if val > maior:
            maior = val
        if val < menor:
            menor = val
print(f'Maior valor: {maior}\nMenor valor: {menor}')


lista = []
while True:
    a = int(input('Digite um numero:\n'))
    lista.append(a)
    while True:
        esc = str(input('Deseja continuar? [S/N] ')).strip().lower()
        if esc in ['n', 'nao']:
            break
        elif esc in ['s', 'sim']:
            break
        else:
            print('Digite apenas S ou N.')
    if esc in ['n', 'nao']:
        break
print(lista)
maior(lista)'''