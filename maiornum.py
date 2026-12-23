a = int(input('Digite um numero '))
b = int(input('Digite outro numero '))
c = int(input('Digite outro numero '))
if a > c and c > b:
    print(f'Maior numero: {a}\nMenor numero: {b}')
elif c > a and b > c:
    print(f'Maior numero: {b}\nMenor numero {a}')
elif a > b and b > c:
    print(f'Maior numero: {a}\nMenor numero: {c}')
elif c > a and a > b:
    print(f'Maior numero: {c}\nMenor numero: {b}')
elif c > b and b > a:
    print(f'Maior numero: {c}\nMenor numero: {a}')
else:
    print(f'Maior numero: {b}\nMenor numero: {c}')