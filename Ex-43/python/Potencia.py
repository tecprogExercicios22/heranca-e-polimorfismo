import math

from Expressao import Expressao
from Operador import Operador


class Potencia(Operador):
    def __init__(self, base: Expressao, expoente: Expressao):
        super().__init__(base, expoente)

    def calcular(self) -> float:
        return math.pow(self._esquerda.calcular(), self._direita.calcular())

    def clone(self) -> Expressao:
        return Potencia(self._esquerda.clone(), self._direita.clone())

    def getOperadorSimbolo(self) -> str:
        return '^'
