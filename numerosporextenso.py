while True:
    sequencia = ('zero', 'um', 'dois', 'três', 'quatro', 'cinco', 'seis', 'sete', 'oito', 'nove', 'dez', 'onze', 'doze', 'treze', 'quatorze', 'quinze', 'dezesseis', 'dezesete', 'dezoito', 'dezenove', 'vinte')
    user = int(input('Digite um numero de 1 à 20:\n'))
    while user > 20 or user < 0:
        user = int(input('Apenas numeros entre 0 e 20'))
    print(f'Você digitou: {sequencia[user]}')
    escolha = str(input('Quer continuar? [S/N]\n')).lower().strip()[0]
    if escolha in 'n':
        break
print('Finalizado.')




