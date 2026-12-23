from rich import print
from rich.panel import Panel
class Gamer:
    def __init__(self, nome, nickname):
        self.nome = nome
        self.nick = nickname
        self.favoritos = []

    def add_favs(self, fav):
        self.favoritos.append(fav)

    def ficha(self):
        painel = Panel(f'Nome real: [black on blue]{self.nome}[/]\nJogos Favoritos:\n[blue]{'\n'.join(self.favoritos)}[/]', title=f'Jogador <{self.nick}>')
        return painel


jog1 = Gamer('Wade', 'Jogador N°1')
jog1.add_favs('Call of duty')
jog1.add_favs('Roblox')
jog1.add_favs('Minecraft')
print(jog1.ficha())