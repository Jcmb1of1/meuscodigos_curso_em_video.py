weight = float(input('What is your weight >> '))
height = float(input('What is your height >> '))
imc = weight / (height ** 2)
if imc < 18.5:
    print(f'Your body mass index: {imc:.2f}\nUnderweight.')
elif 18.5 <= imc <= 25:
    print(f'Your body mass index: {imc:.2f}\nIdeal weight.')
elif  25 <= imc <= 30:
    print(f'Your body mass index: {imc:.2f}\nOverweight.')
elif 30 <= imc <= 40:
    print(f'Your body mass index: {imc:.2f}\nObese.')
else:
    print(f'Your body mass index: {imc:.2f}\nMorbidly obese.')
