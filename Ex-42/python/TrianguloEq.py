# Classe derivada de poligono regular (triangulo equilatero).

import math

from PolReg import PolReg


class TrianguloEq(PolReg):
    def __init__(self, tam_lados: float = 0, cor: str = "sem cor"):
        super().__init__(3, tam_lados, cor)

    def calculaArea(self) -> float:
        # Area = 3^(1/2)*l^2/4
        return math.sqrt(3) * math.pow(self._tam_lados, 2) / 4
