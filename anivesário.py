from plyer import notification
import datetime
from time import sleep
aniversario = str(input('Qual a data do aniversário?[xx/xx/xxxx]\n'))
pessoa = str(input('Qual o nome do pessoa?\n'))
dia = int(aniversario[0:2])
mes = int(aniversario[3:5])
while True:
    atual = datetime.date.today()
    if atual.day == dia and atual.month == mes:
        break
    else:
        print('Ainda não chegou!')
        sleep(3600)
notification.notify('Aniversário!!', f'Aniversário de {pessoa}')
while True:
    atual = datetime.date.today()
    aniversario_da_Maria = datetime.date(0, 7, 25)
    if aniversario_da_Maria.day == atual.day and aniversario_da_Maria.month == atual.month:
        break
    else:
        sleep(3600)
notification.notify('Aniversário da Maria!!', 'Vai dar feliz aniversário pro seu amor!')



