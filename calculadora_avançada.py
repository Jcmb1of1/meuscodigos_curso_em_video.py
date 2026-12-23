import math
while True:
    a = float(input())
    while True:
        operacao = str(input('Digite o operacao:\n[+]Soma\n[-]Subtração\n[/]div\n[x]Multiplicação\n[adv]Para mais opcões\n')).lower().strip()
        if operacao in ['+']:
            break
        elif operacao in ['-']:
            break
        elif operacao in ['/']:
            break
        elif operacao in ['x']:
            break
        elif operacao in ['adv']:
            print('-' * 30)
            print('Calculadora avançada')
            print('-' * 30)
            break
        else:
            print('Não está dentro das opções')
    b = float(input())
    if operacao in ['+']:
        result = a + b
        print(result)
    elif operacao in ['-']:
        result = a - b
        print(result)
    elif operacao in ['/']:
        result = a / b
        print(result)
    elif operacao in ['x']:
        result = a * b
        print(result)
    else:
        operacao = int(input('insira operação:\n[1]Raiz quadrada\n[2]Seno\n[3]Cosseno\n[4]Tangente\n[5]Elevação\n[6]Quadrado da soma'))
        if operacao == 1:
            print(math.sqrt(a))
            print(math.sqrt(b))
        elif operacao == 2:
            print(math.sin(a))
            print(math.sin(b))
        elif operacao == 3:
            print(math.cos(a))
            print(math.cos(b))
        elif operacao == 4:
            tangentedea = math.tan(a)
            tangentedeb = math.tan(b)
            print(tangentedea)
            print(tangentedeb)
        elif operacao == 5:
            print(a**b)
        elif operacao == 6:
            print(f'{a}² + 2 x {a} x {b} + b² = {(a**2) + (2*a*b) + (b**2)}')
        else:
            print('Erro.')


