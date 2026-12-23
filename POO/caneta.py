from rich import print
class Caneta:

    def __init__ (self, cor: str):
        self.cor = cor
        self.tampada = True

    def destampar_tampar(self):
        if self.tampada:
            self.tampada = False
        else:
            self.tampada = True


    def escrever(self, msg):
        cores ={
            'Vermelho': 'red',
            'Vermelha': 'red',
            'Verde': 'green',
            'Azul': 'blue',
            'Amarelo': 'yellow'
        }
        if self.cor not in cores:
            self.cor = 'Azul'
        if not self.tampada:
            print(f'[{cores[self.cor]}] {msg}[/]', end='')
        else:
            print('[red]CANETA TAMPADA!![/]')

    def quebrar_linha(self, quant):
        print('\n' * quant)


ca1 = Caneta('bege')
ca2 = Caneta('Vermelha')
ca2.destampar_tampar()
ca1.destampar_tampar()
ca1.escrever('Olá.')
ca2.escrever('Quero bolacha')