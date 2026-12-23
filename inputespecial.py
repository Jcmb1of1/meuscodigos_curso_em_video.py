def leiaint(n):
    while True:
        valor = input(n)
        try:
            return int(valor)
        except:
            print('Inválido!')

def leiafloat(n):
    while True:
        valor = input(n)
        try:
            return float(valor)
        except:
            print('Inválido!')



n = leiaint('Digite um numero:\n')
f = leiafloat('Digite um numero:\n')
print(f'você digitou: {n} e {f}')


#mesma linha de raciocínio