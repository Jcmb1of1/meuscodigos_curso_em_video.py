import math
ang = float(input('Digite o valor do angulo:\n'))
sen = math.sin(math.radians(ang))
cos = math.cos(math.radians(ang))
tan = math.tan(math.radians(ang))
print(f'Cos de {ang}: {cos:.3f}\nSen de {ang}: {sen:.3f}\nTan de {ang}: {tan:.3f}')