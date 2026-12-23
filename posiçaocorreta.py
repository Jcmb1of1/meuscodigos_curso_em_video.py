'''valores = []
zero = int(input('Digite um valor: '))
print('Adicionado a primeira posição!')
valores.insert(0, zero)
outro = int(input('Digite um valor: '))
if outro < zero:
    valores.insert(0, outro)
    print('Adicionado a primeira posição')
else:
    valores.append(outro)
    print('Adicionado à última posição!')
for i in range(3):
    recebido = int(input('Digite um valor: '))
    if valores[0] > recebido:
        valores.insert(0, recebido)
        print('Adicionado à primeira posição')
    elif recebido > valores[len(valores)-1]:
        valores.append(recebido)
    elif valores[0] < recebido < valores[len(valores)-1]:
        for j, numero in enumerate(valores):
            if recebido < numero:
                valores.insert(j, recebido)
                break
print(valores)'''


valores = []
zero = int(input('Digite um valor: '))
print('Adicionado à primeira posição!')
valores.insert(0, zero)
outro = int(input('Digite um valor: '))
if outro < zero:
    valores.insert(0, outro)
    print('Adicionado à primeira posição!')
else:
    valores.append(outro)
    print('Adicionado à última posição')
for i in range(3):
    recebido = int(input('Digite um valor: '))
    for j, numero in enumerate(valores):
        if recebido < numero:
            valores.insert(j, recebido)
            print(f'Adicionado a {j+1}ª posição')
            break
    else:
        valores.append(recebido)
        print(f'Adicionado a {j+1}ª posição')
print(valores)
