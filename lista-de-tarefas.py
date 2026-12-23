from datetime import date
import time
tarefas = []
datas = []
while True: #loop que quebra com base nas escolhas do usuário
    atual = date.today()
    hoje = atual.day

    print('-' * 30)
    print(f'Dia de hoje: {atual}')
    print('-' * 30)
    print('Gerenciador de tarefas')
    print('-' * 30)
    if len(tarefas) == 0:
        print('Sem tarefas pendentes')
    else:
        print(f'Quantidade de tarefas pendentes: {len(tarefas)}')
    print('-' * 30)
    print('O que deseja fazer?')
    user = int(input('[1]Adicionar pendência\n[2]Ver minhas tarefas\n[3]Excluir tarefas\n[4]Sair\n'))

    #escolha que adiciona tarefas
    if user == 1:
        pend = str(input('Digite sua tarefa:\n'))
        prazo = str(input('Data da sua tarefa[XX/XX/XXXX]:\n'))
        dia_atual = int(prazo[0:2])
        mes_atual = int(prazo[3:5])
        ano_atual = int(prazo[6:10])
        datas_das_tarefas = date(ano_atual, mes_atual, dia_atual)
        print(datas_das_tarefas)
        #aqui verifica se a data ja passou
        if datas_das_tarefas < atual:
            print('Essa data ja passou!')
        else:
            tarefas.append(pend)
            datas.append(datas_das_tarefas)
            time.sleep(0.5)
            print('tarefa adicionada!')
            time.sleep(1)
        #escolha que permite o usuário dizer se quer ou não continuar.
        while True:
            esc = str(input('quer continuar?[s/n]')).lower().strip()
            if esc in ['n']:
                break
            elif esc in ['s']:
                break
            else:
                print('Digite algo válido.')
        if esc in ['n']:
            break

    #escolha que mostra as tarefas
    elif user == 2:
        if len(tarefas)>0:
            print('Pendente:')
            for i, tarefa in enumerate(tarefas):
                dias_restantes = (datas[i]-atual).days
                print(f'{i+1}:{tarefa} | Prazo:{datas[i]} | faltam: {dias_restantes} dias')
        else:
            print('Sem tarefas.')
        time.sleep(5)
        while True:
            esc = str(input('quer continuar?[s/n]')).lower().strip()
            if esc in ['n']:
                break
            elif esc in ['s']:
                break
            else:
                print('Digite algo válido.')
        if esc in ['n']:
            break

    #escolha que exclui tarefas
    elif user == 3:
        if len(tarefas)>0:
            pend = int(input('Qual tarefa deseja excluir?\n'))
            if pend > len(tarefas):
                print('Você não tem tudo isso de tarefas!')
            else:
                tarefas.pop(pend-1)
                datas.pop(pend-1)
                print('tarefa excluida!')
                time.sleep(2)
        else:
            print('Sem tarefas.')
        while True:
            esc = str(input('quer continuar?[s/n]')).lower().strip()
            if esc in ['n']:
                break
            elif esc in ['s']:
                break
            else:
                print('Digite algo válido.')
        if esc in ['n']:
            break

    #escolha que sai do gerenciador
    elif user == 4:
        print('Saindo...')
        break

    #caso o usuário digite algo fora das opcões
    else:
        print('Essa não é uma opção!')
        time.sleep(1)
        while True:
            esc = str(input('quer continuar?[s/n]')).lower().strip()
            if esc in ['n']:
                break
            elif esc in ['s']:
                break
            else:
                print('Digite algo válido.')
        if esc in 'n':
            break