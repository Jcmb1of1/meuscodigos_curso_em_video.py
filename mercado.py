contador = maisde1000 = total = precodomaisbarato = 0
maisbarato = ' '

while True:
    nome = str(input('Produto:\n'))
    preco = float(input('Preço:\n'))
    total += preco
    if contador == 0 or preco < precodomaisbarato:
        maisbarato = nome
        precodomaisbarato = preco
    if preco > 1000:
        maisde1000 += 1
    contador += 1
    escolha = str(input('Mais produtos?[s/n]')).lower().strip()[0]
    if escolha in 'n':
        break
print(f'Total da compra: {total}\nProdutos que custam mais de R$1000: {maisde1000}\nProduto mais barato: {maisbarato}; preço: R${precodomaisbarato}')

