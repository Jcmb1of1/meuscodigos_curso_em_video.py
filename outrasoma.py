a = soma = digitados = 0
while a != 999:
    a = int(input('Digite valores para somar(valor para parar: 999):\n'))
    if a != 999:
        soma += a
        digitados += 1
print(f'Soma dos numeros digitados: {soma}\nQuantos foram digitados: {digitados}')