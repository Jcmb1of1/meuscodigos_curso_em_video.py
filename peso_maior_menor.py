maiorpeso = 0
menorpeso = 0

for i in range(7):
    peso = float(input('Peso: '))
    if i == 0:
        maiorpeso = peso
        menorpeso = peso
    else:
        if peso > maiorpeso:
            maiorpeso = peso
        elif  menorpeso > peso:
            menorpeso = peso
print(f'Maior peso: {maiorpeso}\nMenor peso: {menorpeso}')