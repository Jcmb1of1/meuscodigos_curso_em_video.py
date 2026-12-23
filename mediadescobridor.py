media = 0
nota = 0
for _ in range(18):
    nota = float(input('Digite a nota do aluno: '))
    media += nota

media /= 18
print(media)