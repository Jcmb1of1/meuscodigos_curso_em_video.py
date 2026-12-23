alunos = []
notas = []

while True:
    media = 0
    nomes = str(input('Nome do aluno: ')).capitalize() #Roberto
    alunos.append([nomes])

    notinhas = []
    for i in range(2):
        nota = float(input(f'Digite a {i+1}ª nota: '))
        notinhas.append(nota)
        media += nota
    notas.append(notinhas)
    alunos[-1].append(media / 2)

    esc = str(input('Deseja continuar? [S/N] ')).strip().lower()
    if esc in ['n', 'no']:
        break
print('-' * 30)
for i, aluno in enumerate(alunos):
    print(f'{i+1}. {aluno}')
    print('-' * 30)

outraesc = int(input('Quais notas você quer ver?(999 parar parar)\n'))
while outraesc != 999:
    if outraesc > len(alunos):
        print('Erro.')
    else:
        print(f'Notas do {alunos[outraesc-1][0]}: {notas[outraesc-1]}')
    outraesc = int(input('Quais notas você quer ver?(999 parar parar)\n'))
print('Fim')