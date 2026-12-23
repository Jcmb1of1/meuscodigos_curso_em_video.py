n = int(input('Quantos termos da sequencia de fibonacci você quer? '))
c = 0
total = 0
anterior = 0
prox = 1
while c < n:
    print(total, end=' ')
    total = prox+anterior
    anterior = prox
    prox = total
    c += 1


