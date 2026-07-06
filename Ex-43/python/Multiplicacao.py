from Expressao import Expressao
from Operador import Operador


class Multiplicacao(Operador):
    def __init__(self, esq: Expressao, dir: Expressao):
        super().__init__(esq, dir)

    def calcular(self) -> float:
        return self._esquerda.calcular() * self._direita.calcular()

    def clone(self) -> Expressao:
        return Multiplicacao(self._esquerda.clone(), self._direita.clone())

    def getOperadorSimbolo(self) -> str:
        return '*'
