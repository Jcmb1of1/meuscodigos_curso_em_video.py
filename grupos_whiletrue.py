homens = mulheresmenos20 = pessoasmaisdezoito = 0
while True:
    idade = int(input('Idade:\n'))
    sexo = str(input('Sexo[m/f]:\n')).lower().strip()[0]
    if sexo in 'm':
        homens += 1
    elif sexo in 'f' and idade < 20:
        mulheresmenos20 += 1
    if idade > 18:
        pessoasmaisdezoito += 1
    elif sexo not in 'mf':
        print('Digite um sexo válido')
    escolha = str(input('Deseja continuar? [S/N]\n')).lower().strip()[0]
    if escolha in 'n':
        break
print(f'Maiores de dezoito: {pessoasmaisdezoito}\nMulheres com menos de 20: {mulheresmenos20}\nHomens: {homens}')