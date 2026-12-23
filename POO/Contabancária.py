class Conta:
    def __init__(self, id, nome, saldo = 0):
        self.id: int = id
        self._nome: str = nome
        self.__saldo: float = saldo

    def __str__(self):
        return f'ID: {self.id}\nNome: {self._nome}\nSaldo: R${self.__saldo:.2f}'

    def sacar(self, value=0):
        try:
            if value == 0:
                print(f'{self._nome} tentou sacar 0 reais.')
            elif value > self.__saldo:
                print('Saldo insuficiente')
            else:
                self.__saldo -= value
        except TypeError:
            return f'Erro ao tentar sacar {value}'
        else:
            return f'Saldo R${self.__saldo:.2f} reais.'

    def depositar(self, value: float = 0):
        if value == 0:
            print(f'{self._nome} tentou depositar 0 reais.')
        else:
            try:
                self.__saldo += value
            except TypeError:
                return 'Valor digitado não aceito'
            else:
                return f'Depósito bem sucedido!\nSaldo: R${self.__saldo:.2f}'

    def ver_saldo(self):
        return f'Saldo: R${self.__saldo:.2f}'






minhaconta = Conta(566, 'Julio Cesar')
contaaline = Conta(360, 'Aline Messias', 0)
print(contaaline)


