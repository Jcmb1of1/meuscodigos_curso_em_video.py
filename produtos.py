produtos = ('Bola', 30, 'Bola de basquete', 35, 'bola de vôlei', 25, 'Shorts', 15)
for i in range(0, len(produtos)):
    if type(produtos[i]) == str:
        print(f'{produtos[i]:-^20}: R${produtos[i+1]:>3.2f}')