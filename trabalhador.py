import datetime
ano = datetime.date.today().year

info = {

}

nome = str(input('Nome: '))
info['Nome'] = nome

anonasc = int(input('Ano de nascimento: '))

info['Idade'] = ano - anonasc

cart = int(input('Carteira (0 se não tiver): '))
info['Carteira'] = cart


if cart != 0:
    salario = float(input('Sálario: '))
    info['Salário'] = salario

    anocontrato = int(input('Ano de contratação: '))
    info['Ano de contratação'] = anocontrato

    info['Aposentadoria'] =  f'Daqui a {ano-anocontrato+ 35} anos, com {ano-anonasc+35} anos.'

for k, v in info.items():
    print(f'{k}: {v}')
