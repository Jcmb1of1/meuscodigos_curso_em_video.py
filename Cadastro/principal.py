from Cadastro import Salvamento

pessoas = {

}
Salvamento.Carregar(pessoas)
user = 0
while True:
    Salvamento.menu()
    try:
        user = int(input('Digite um número dentro das opções\n'))
    except ValueError:
        print('Um número válido!')
    if user == 1:
        if len(pessoas) != 0:
            Salvamento.listar(pessoas)
        else:
            print('Zero pessoas cadastradas')
    elif user == 2:
        Salvamento.cadastrar(pessoas)
    elif user == 3:
        break
    else:
        print('Fora das opções...')
    esc = input('Deseja continuar? [S/N]').lower()
    if esc == 'n':
        break
