#.append() - adiciona um item na lista na ultima posição
#.insert() - insere um item na lista na posição de escolha
#del - elimina um item de uma lista pelo índice
#.pop() - exclui um item de uma lista pelo índice
#.remove() - exclui um item da lista por especificação
#list - transforma em lista
#.sort() ou .sort(reverse=True) - mostra na ordem do menor pro maior/do menor pro maior
valores = []
maior = menor = 0
for i in range(5):
    valores.append(int(input('Digite um valor: ')))
    if i == 0:
        maior = menor = valores[i]
    else:
        if valores[i] > maior:
            maior = valores[i]
        if valores[i] < menor:
            menor = valores[i]
print(f'O maior valor digitado foi {maior} Nas posições: ', end='')
for i, v in enumerate(valores):
    if v == maior:
        print(f'{i+1}', end=' ')
print(f'\nO menor valor digitado foi: {menor} Nas posições: ', end='')
for i, v in enumerate(valores):
    if v == menor:
        print(f'{i+1}', end=' ')

