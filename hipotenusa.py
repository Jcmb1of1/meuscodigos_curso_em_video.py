import math
cat1 = float(input('Qual valor do cateto oposto?\n'))
cat2 = float(input('Qual valor do cateto adjacente?\n'))
hipotenusa = math.hypot(cat1, cat2)
print(f'O valor da hipotenusa é {hipotenusa}')


''' 
cat1 = float(input('Qual valor do cateto oposto?\n'))
cat2 = float(input('Qual valor do cateto adjacente?\n'))
hipot= cat1**2 + cat2**2
print(f'valor da hipotenusa: {hipotenusa**(1/2)}')
'''