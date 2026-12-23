from random import randint
print('--JOGO DE ADIVINHAÇÃO--')
num = randint(0, 5)
palpites = 1
'''if num % 2 == 0:
    print('DICA: É PAR!')
else:
    print('DICA: É IMPAR!')'''
tentativa = int(input('Chute um numero!! '))
while tentativa != num:
    if tentativa != num:
        print('Errou!')
    tentativa = int(input('Chute outro numero!! '))
    palpites += 1
print('\033[32mAcertou!')
print(f'Palpites: {palpites}')