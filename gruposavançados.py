
principal = []
media = idade = 0
dic = {
    'Nome': '',
    'Sexo': '',
    'Idade': idade
}
while True:
    dic['Nome'] = input('Nome: ')

    while True:
        dic['Sexo'] = input('Sexo: ').lower().strip()
        if dic['Sexo'] in ['m', 'f']:
            break
        else:
            print('Erro. Por favor, digite novamente.')

    idade = int(input('Idade: '))
    media += idade
    dic['Idade'] = idade

    principal.append(dic.copy())

    esc = input('Deseja continuar? [S/N]').lower().strip()
    if esc in ['n']:
        break
media /= len(principal)
print(f'Cadastrados: {len(principal)}')
print(f'Média de idade: {media}')
print(f'Mulheres cadastradas: ', end='')
for p in range(len(principal)):
    if principal[p]['Sexo'] in 'f':
        print(principal[p]['Nome'], end=' ')
print('\nLista de pessoas com idade acima da média: ')
print('-' * 30)
for p in range(len(principal)):
    if principal[p]['Idade'] > media:
        for k, v in principal[p].items():
            print(f'{k} = {v}; ')
            print('-' * 30 )


