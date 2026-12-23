maior = menor = media = soma = digitados = 0
escolha = 's'
while escolha in 'Ss':
    num = int(input('Digite vários numeros para calcular a média: '))
    if digitados == 0:
        maior = num
        menor = maior
    elif num > maior:
        maior = num
    elif num < menor:
        menor = num
    digitados += 1
    soma += num
    escolha = str(input('Quer continuar? [s/n] ')).lower().strip()[0]
    if escolha in 'Nn':
        print('Finalizando...')
media = soma/digitados
print(f'Média: {media}\nMaior: {maior}\nMenor: {menor}')