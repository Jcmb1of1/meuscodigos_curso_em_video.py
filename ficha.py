def ficha(nome='Desconhecido', gols=0):
    return f'Nome: {nome}, Quantidade de gols: {gols}'

name = str(input('Nome do jogador:\n'))

qg = str(input('Quantidade de gols:\n'))
if qg.isnumeric():
    int(qg)
else:
    qg = 0
if name.strip() == '':
    print(ficha(gols=qg))
else:
    print(ficha(name, qg))

#inicialmente, pensei que estava correto, mas em outras tentativas o processo deu errado, então essa ja é a versão corrigida