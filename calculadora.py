a = int(input('Digite um numero: '))
b = int(input('Digite outro numero: '))
escolha = ''
while escolha != 5:
    escolha = int(input('ESCOLHA:\n[1]Somar\n[2]Multiplicar\n[3]Maior\n[4]Novos numeros\n[5]Sair\n'))
    if escolha == 1:
        print(f'Soma: {a+b}')
    elif escolha == 2:
        print(f'Multiplicação: {a*b}')
    elif escolha == 3:
        if a > b:
            print(f'Maior: {a}')
        else:
            print(f'Maior: {b}')
    elif escolha == 4:
        a = int(input('Digite um numero: '))
        b = int(input('Digite outro numero: '))
    elif escolha == 5:
        print('FIM DA EXECUÇÃO')
    else:
        print('Digite algo válido')