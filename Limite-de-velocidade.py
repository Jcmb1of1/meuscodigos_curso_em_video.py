kmh = float(input('Velocidade do veículo: '))

if kmh > 80:
    print(f'VOCÊ LEVOU UMA MULTA!!\nValor à pagar: {(kmh-80)*7}')
else:
    print('Velocidade permitida!')