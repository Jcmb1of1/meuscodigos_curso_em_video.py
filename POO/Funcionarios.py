from rich import print
class funcionario:
    def __init__(self, nome, setor, cargo):
        self.nome = nome
        self.setor = setor
        self.cargo = cargo

    def Apresentar(self):
        return f'OLá, sou [blue]{self.nome}[/], trabalho no setor de {self.setor}, como {self.cargo}'

func = funcionario('Maria', 'Administração', 'Diretora')
print(func.Apresentar())