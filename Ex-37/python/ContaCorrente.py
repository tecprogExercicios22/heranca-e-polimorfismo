from Conta import Conta

LIMITE = 1000.00
JUROS_CC = 0.1 / 100


class ContaCorrente(Conta):
    def __init__(self, id: int = 0):
        super().__init__(id)

    def aplicarJurosDiarios(self, dias: int):
        for _ in range(dias):
            excedente = self._saldo - LIMITE
            if excedente > 0:
                self._saldo -= JUROS_CC * excedente
