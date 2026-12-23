pessoas = []


maior = menor = cadastrados = 0
while True:
    nomes = (input('Nome:\n'))
    pesos = (float(input('Peso:\n')))
    cadastrados += 1
    pessoas.append([nomes])
    pessoas[-1].append(pesos)
    if cadastrados == 1:
        maior = pesos
        menor = maior
    elif pesos > maior:
        maior = pesos
    elif pesos < menor:
        menor = pesos
    esc = input('Deseja continuar? [S/N]').lower()
    if esc in ['n']:
        break

print(f'Menor peso da lista: {menor} de:', end=' ')
for nomes in pessoas:
    if nomes[1] == menor:
        print(nomes[0], end=' ')
print()
print(f'Maior peso da lista: {maior} de:', end=' ')
for nomes in pessoas:
    if nomes[1] == maior:
        print(nomes[0], end=' ')