ab = float(input('Qual comoprimento da reta AB?\n'))
bc = float(input('Qual comoprimento da reta BC?\n'))
ca = float(input('Qual comoprimento da reta CA?\n'))
#se pode ser triangulo
if ab+bc > ca and ca+bc > ab and ca+ab > bc:
    print('\033[32mPode ser um triangulo!')
    # Qual tipo de triangulo
    if ab == bc and bc == ca:
        print('Triangulo equilátero')
    elif ab != bc and bc != ca:
        print('Triangulo escaleno')
    else:
        print('Triangulo isósceles')
else:
    print('\033[31mIsto não é um triangulo!')
