palavras = ('Queijo', 'Cebola', 'Fita', 'Ameixa', 'Bola')

for palavra in palavras:
    print(f'\nNa palavra {palavra}, temos as vogais: ', end= '')
    for l in palavra:
        if l.upper() in 'AEIOU':
            print(l.upper(), end= ' ')
digitado = str(input('\nDigite uma palavra:\n')).strip()
for letra in digitado:
    if letra.upper() in 'AEIOU':
        print(f'vogais da palavra {digitado}: {letra.upper()}')


