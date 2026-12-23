info = {
}
nome = str(input('Nome do aluno:\n'))
media = float(input(f'Média do {nome}:\n'))
if media >= 7:
    situacao = 'Aprovado'
elif media < 5:
    situacao = 'Reprovado'
else:
        situacao = 'Recuperação'

info['NOME DO ALUNO'] = nome
info['MEDIA DO ALUNO'] = media
info['SITUACAO DO ALUNO'] = situacao
for k,v in info.items():
    print(f'{k} É igual a: {v}')