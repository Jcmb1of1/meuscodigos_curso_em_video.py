homemmv = ''
idadedohomem = 0
quantf = 0
media = 0
for i in range(4):
    S = str(input('Digite seu sexo: ')).lower()
    idade = int(input('Digite sua idade: '))
    nome = str(input('Digite seu nome: '))
    media += idade
    if S in ['m', 'masculino'] and idade > idadedohomem:
        homemmv = nome
        idadedohomem = idade
    elif S in ['f', 'feminino'] and idade < 20:
        quantf += 1
    else:
        print('Digite algo valido\n')
media = media/4
print(f'Nome do homem mais velho: {homemmv.title()} e tem {idadedohomem} anos de idade\nQuantidade de mulheres com menos de 20 anos: {quantf}\nMedia das idades: {media}')