numeros = []
while True:
    user = int(input('Digite um valor: '))
    numeros.append(user)
    while True:
        escolha = str(input('Quer continuar? [S/N] ')).strip().lower()
        if escolha in ['n', 'nao']:
            break
        elif escolha in ['s', 'sim']:
            break
        else:
            print('Não é uma opção!')
    if escolha in ['n']:
        break
if 5 in numeros:
    print(f'O número 5 está presente {numeros.count(5)} vezes')
else:
    print('Sem número 5.')
numeros.sort(reverse=True)
print(f'Foram digitados {len(numeros)} numeros')
print(numeros)