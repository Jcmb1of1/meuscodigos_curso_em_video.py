'''frase = input('Digite uma frase: ').strip().lower()
if frase == frase[::-1]:
    print('É um palindromo')
else:
    print('Não é um palindromo'''
frase = input('Digite uma frase: ').strip().lower()
tamanho = len(frase)
separado = frase.split()
junto = ''.join(separado)
inverso = ''
for i in range(len(junto)-1, -1, -1):
    inverso += junto[i]
print(f'Frase: {junto}\nInversa: {inverso}')
if inverso == junto:
    print('Palindromo')
else:
    print('Não é palindromo')


