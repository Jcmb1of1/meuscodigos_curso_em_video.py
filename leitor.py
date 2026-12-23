soma = digitados = 0
while True:
    print('Digite 999 para parar.')
    n = int(input('Digite um numero:\n'))
    if n == 999:
        break
    else:
        soma += n
        digitados += 1
print(f'Soma dos numeros: {soma}\nNumero digitados: {digitados}')