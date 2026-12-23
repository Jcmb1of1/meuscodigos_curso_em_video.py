''' pt = int(input('Qual o primeiro termo da PA? '))
razao = int(input('Qual a razao da PA? '))
rpt = pt-razao*1
print('10 primeiros termos dessa PA:\n')
for i in range(1, 11):
    print(f'{razao*i+rpt}') '''

'''pt = int(input('Qual o primeiro termo da PA? '))
razao = int(input('Qual a razao da PA? '))
for i in range(1, 11):
    print(f'{pt+(i-1)*razao} ', end='=> ')
print('FIM')'''

a = int(input('Digite o primeiro termo da PA:\n'))
razao = int(input('Digite a razao da PA:\n'))
i = 1
total = 0
mais = 11
print(f'Dez primeiros termos da PA:\n')
while mais != 0:
    total += mais
    while i != total:
        print(f'{a+(i-1)*razao}', end= ' ')
        i += 1
    mais = int(input('\nQuer mostrar mais quantos termos da PA?\n'))
print(f'Total de termos mostrados: {total-1}')

