def aumentar(quant, porc, formatado=True):
    porc /= 100
    quant += quant*porc
    if formatado:
        return f'R${quant}'
    else:
        return quant

def diminuir(quant, porc, formatado=True):
    porc /= 100
    quant -= quant*porc
    if formatado:
        return f'R${quant}'
    else:
        return quant

def dobro(quant, formatado=True):
    quant *= 2
    if formatado:
        return f'R${quant}'
    else:
        return quant

def metade(quant, formatado=True):

    quant *= 1/2
    if formatado:
        return f'R${quant}'
    else:
        return quant

def ajudas():
    ajudas = f'Comandos:{help(metade)}\n{help(dobro)}\n{help(diminuir)}\n{help(aumentar)}\n'
    return ajudas