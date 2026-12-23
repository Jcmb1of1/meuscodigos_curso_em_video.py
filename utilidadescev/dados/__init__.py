def LeiaDinheiro(msg):
    while True:
        valor = input(msg)
        if ',' in valor:
            antesvi, depoisvi = valor.split(',')
            if antesvi.isnumeric() and depoisvi.isnumeric():
                valor = '.'.join([antesvi, depoisvi])
                valor = float(valor)
                return valor
        elif valor.isnumeric():
            valor = float(valor)
            return valor
        else:
            print(f'{valor} é inválido')



def resumo(quant, aum, dim):
    aumen = quant + quant*aum/100
    dimin = quant - quant*dim/100
    dob = quant*2
    met = quant*1/2
    print('-' * 30)
    print(f'RESUMO DOS VALORES')
    print('-' * 30)
    print(f'Preço analisado: {quant}\n{aum}% de Aumento: {aumen}\n{dim}% de Redução: {dimin}\nDobro: {dob}\nMetade: {met}')

