valores = []
while True:
    recebido = int(input('Digite um valor: '))
    if recebido not in valores:
        valores.append(recebido)
        print('Adicionado!')
    else:
        print('Repetido!')
    resp = str(input('Deseja continuar? [S/N] ')).strip().upper()[0]
    if resp in 'N':
        break
valores.sort()
print(f'Valores diferentes recebidos em ordem crescente: {valores}')