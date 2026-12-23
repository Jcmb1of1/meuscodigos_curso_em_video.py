preco_da_viagem = 0
km = float(input('Qual a distancia da viagem em km? '))
if km <= 200:
    preco_da_viagem = 0.5 * km
    print(f'Preço da passagem: R${preco_da_viagem:.2f}')
else:
    preco_da_viagem = km * 0.45
    print(f'Preço da passagem: R${preco_da_viagem:.2f}')