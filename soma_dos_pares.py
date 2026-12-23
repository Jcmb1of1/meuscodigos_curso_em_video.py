s = 0
count = 0
for i in range(6):
    x = int(input('Digite um numero: '))
    if x%2 == 0:
        s += x
        count += 1
print(f'soma dos pares: {s}\nQuantidade de pares: {count}')