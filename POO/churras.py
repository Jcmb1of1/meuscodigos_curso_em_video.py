from rich import print
from rich.panel import Panel
class Churras:
    def __init__(self, titulo, pessoas):
        self.tit = titulo
        self.quantpessoas = pessoas
        self.carne = 0
        self.preco = 0
        self.porpessoa = 0

    def analisar(self):
        self.carne = 0.4 * self.quantpessoas
        self.preco = self.carne * 82.40
        self.porpessoa = self.preco / self.quantpessoas
        print(Panel(f'Analisando [green]{self.tit}[/] de [blue]{self.quantpessoas} pessoas[/]\nRecomendo [blue]comprar {self.carne}Kg de carne[/]\nCusto total: [green]R${self.preco:.2f}[/]\nCada um pagará [yellow]R${self.porpessoa}[/]',title=self.tit))



churras = Churras('Churras', 15)

fes = Churras('Festa de fim de ano', 80)
fes.analisar()
churras.analisar()