from datetime import date
atual = date.today().year
menores, maiores = 0, 0
for i in range(1, 8):
    ano = int(input(f'Em que ano nasceu o {i}° candidato? '))
    idade = atual - ano
    if idade < 18:
        menores += 1
    else:
        maiores += 1
print(f'Quantidade de maiores de 18 anos: {maiores}\nQuantidade de menores de 18 anos: {menores}')