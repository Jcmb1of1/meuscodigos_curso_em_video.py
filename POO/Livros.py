class Livro:
    def __init__(self, titulo, pags):
        self.titulo = titulo
        self.totpags = pags
        self.pag_atual = 1

    def __str__(self):
        return f'{self.titulo} - {self.totpags} Páginas'

    def passar(self, pag):
        from time import sleep as s
        c = 0
        for i in range(pag):
            if not self.fim():
                self.pag_atual += 1
                print(f'Pag{self.pag_atual}', end=' ')
                s(0.1)
                c += 1
        print(f'voce avançou {c} e agora está na pag {self.pag_atual}')
        if self.fim():
            print(f'Fim do Livro... {self.titulo}')

    def fim(self) -> bool:
        if self.pag_atual == self.totpags:
            return True
        else:
            return False
livro = Livro('Python', 10)
livro.passar(5)

