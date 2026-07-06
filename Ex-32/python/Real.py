from Complexo import Complexo


class Real(Complexo):
    def __init__(self, valor: float = 0.0):
        super().__init__(valor, 0.0)

    def sinal(self) -> int:
        # Retorna 1 se o numero for positivo e -1 se for negativo.
        if self._real >= 0:
            return 1
        else:
            return -1
