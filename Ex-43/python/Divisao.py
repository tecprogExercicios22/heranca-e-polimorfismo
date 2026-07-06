from Expressao import Expressao
from Operador import Operador


class Divisao(Operador):
    def __init__(self, esq: Expressao, dir: Expressao):
        super().__init__(esq, dir)

    def calcular(self) -> float:
        divisor = self._direita.calcular()
        if divisor == 0.0:
            raise RuntimeError("Divisao por zero nao eh permitida")
        return self._esquerda.calcular() / divisor

    def clone(self) -> Expressao:
        return Divisao(self._esquerda.clone(), self._direita.clone())

    def getOperadorSimbolo(self) -> str:
        return '/'
