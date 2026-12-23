from datetime import date


def voto(ano):
    anoatual = date.today().year
    if anoatual - ano >= 18 and anoatual - ano < 60:
        return f'Com {anoatual - ano} anos, o voto é: OBRIGATÓRIO'
    elif anoatual - ano < 16:
        return f'Com {anoatual - ano} anos, o voto é: NEGADO'
    elif anoatual - ano >= 16 or anoatual - ano > 60:
        return f'Com {anoatual - ano} anos, o voto é: OPCIONAL'

anoatual = date.today().year

ano = int(input('em que ano você nasceu?\n'))
print(f'{voto(ano)}')

#mesma coisa, pensei da mesma forma que o Guanabara.