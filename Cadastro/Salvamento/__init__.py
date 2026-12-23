def menu():
    print('-' * 30)
    print('MENU PRINCIPAL')
    print('-' * 30)
    print('1 - Ver pessoas cadastradas\n2 - Cadastrar nova pessoa\n3 - Sair')
    print('-' * 30)

def cadastrar(dic):
    while True:
        try:
            nome = input('Digite seu nome: ').title()
            break
        except:
            print('Um nome válido.')
    while True:
        try:
            idade = int(input('Digite sua idade: '))
            break
        except ValueError:
            print('Digite uma idade válida')
    dic[nome] = idade
    print(f'{nome} registrado!')
    with open('pessoas.txt', 'w') as pessoas:
        for k, v in dic.items():
            pessoas.write(f'{k}|{v}\n')

def Carregar(dic):
    try:
        with open('pessoas.txt', 'r') as pessoas:
            cadastrados = pessoas.read().split('\n')
            for pessoa in cadastrados:
                if pessoa == '':
                    continue
                nome, idade = pessoa.split('|')
                dic[nome] = int(idade)
    except:
        print('Não achei o arquivo')

def listar(dic):
    for k, v in dic.items():
        print(f'{k}: {v} anos')
