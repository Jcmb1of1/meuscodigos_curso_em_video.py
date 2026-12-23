def fatorial(n, show=True):

    """

    :param n: numero que você quer ver o fatorial
    :param show: opcional, mostra o processo de calculo
    :return: retorna o fatorial de n
    """
    fat = 1
    for i in range (n, 0, -1):
        fat *= i
    if show==True:
        i = n
        while i > 1:
            print(f'{i} x ', end='')
            i-=1
        return f'1 = {fat}'
    else:
        return fat


print(fatorial(100, False))

#A lógica do fatorial foi a mesma do guanabara, mas acredito que na hora de mostrar o calculo, fiz de forma melhor.