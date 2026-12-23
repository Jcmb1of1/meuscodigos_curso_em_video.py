from random import choice
from time import sleep
print('==PEDRA, PAPEL, TESOURA==')

#escolha do computador

computador = choice(['pedra', 'papel', 'tesoura'])
#escolha do usuario

user = input('').lower()

print(f'JO')
sleep(0.5)
print(f'KEN')
sleep(0.5)
print(f'PO!!!')

print(f'{user} x {computador}')
#possibilidades

if user == 'pedra' and computador == 'tesoura':
    print('\033[32mVOCÊ GANHOU!!')
elif user == 'pedra' and computador == 'papel':
    print('\033[31mVocê perdeu...')


elif user == 'papel' and computador == 'pedra':
    print('\033[32mVOCÊ GANHOU!!')
elif user == 'papel' and computador == 'tesoura':
    print('\033[31mVocê perdeu...')


elif user == 'tesoura' and computador == 'papel':
    print('\033[32mVOCÊ GANHOU!!')
elif user == 'tesoura' and computador == 'pedra':
    print('\033[31mVocê perdeu...')


elif user == computador:
    print('\033[33mEmpatou!')
else:
    print('Digite algo válido')
