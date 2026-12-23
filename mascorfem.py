resp = ''
while resp not in ['m', 'f']:
    resp = input('Qual seu sexo? [m/f]\n').lower()
    if resp not in['m', 'f']:
        print('Digite algo válido, ', end='')
print(f'Finalizado com sucesso!\nSexo Registrado: {resp.upper()}')