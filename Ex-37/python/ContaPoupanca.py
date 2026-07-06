from Conta import Conta

JUROS_CP = 0.2 / 100


class ContaPoupanca(Conta):
    def __init__(self, id: int = 0):
        super().__init__(id)

    def aplicarJurosDiarios(self, dias: int):
        for _ in range(dias):
            self._saldo += JUROS_CP * self._saldo
