from rich import print
from rich.panel import Panel
from rich.align import Align

class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco:float = preco

    def etiqueta(self):
        cont = f'{self.nome.center(30, ' ')}'
        precof = f'R${self.preco:.2f}'
        cont += f'-' * 30
        cont += f'{precof.center(30, '.')}'
        print(Panel(cont, title='Produto', width=34))

a = Produto('Chave', 20.00)
a.etiqueta()
