from rich import print
from rich.panel import Panel
class Remoto:
    canalp: int = 1
    canalu: int = 5
    volmin: int  = 1
    volm:int = 5
    def __init__(self, canal=1, volume=2):
        self.canal_atual:int = canal
        self.volume_atual:int = volume
        self.ligada:bool = False

    def liga_desliga(self):
        self.ligada = not self.ligada

    def mostrar_tv(self):
        cont = ''
        if not self.ligada:
            cont = '[red]A TV está delisgada[/]'
        else:
            cont = 'CANAL = '
            for canal in range(Remoto.canalp, Remoto.canalu + 1):
                if canal == self.canal_atual:
                    cont += f'[black on yellow] {canal} [/]'
                else:
                    cont += f' {canal}'
            cont += '\nVOLUME = '
            for volume in range(Remoto.volmin, Remoto.volm + 1):
                if self.volume_atual >= volume:
                    cont += f'[black on cyan] [/]'
                else:
                    cont += f'[black on white] [/]'

        tv = Panel(cont, title='[ TV ]', width=30)
        print(tv)


    def canal_mais(self):
        if self.ligada:
            if self.canal_atual == Remoto.canalu:
                self.canal_atual = Remoto.canalp
            else:
                self.canal_atual += 1
    def canal_menos(self):
        if self.ligada:
            if self.canal_atual == Remoto.canalp:
                self.canal_atual = Remoto.canalu
            else:
                self.canal_atual -= 1

    def volume_mais(self):
        if self.ligada:
            if self.volume_atual != Remoto.volm:
                self.volume_atual += 1

    def volume_menos(self):
        if self.ligada:
            if self.volume_atual != Remoto.volmin:
                self.volume_atual -= 1





tv = Remoto()
while True:
    tv.mostrar_tv()
    if tv.ligada:
        user = input(f'< Canal{tv.canal_atual} > | + Vol{tv.volume_atual} -\n\n')
    else:
        user = input('\n\n')
    match user:
        case '@':
            tv.liga_desliga()
        case '>':
            tv.canal_mais()
        case '<':
            tv.canal_menos()
        case '+':
            tv.volume_mais()
        case '-':
            tv.volume_menos()
        case '0':
            break