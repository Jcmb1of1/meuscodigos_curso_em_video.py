import math
a = int(input('digite o valor de a\n'))
b = int(input('digite o valor de b\n'))
c = int(input('digite o valor de c\n'))
delta = (b**2) - (4*a*c)
x1 = (-b + math.sqrt(delta))/(2*a)
x2 = (-b - math.sqrt(delta))/(2*a)
print(f'as raízes dessa equaçâo são:\nx1:{x1}\nx2:{x2}')