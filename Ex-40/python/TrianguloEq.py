import math

from PolReg import PolReg


class TrianguloEq(PolReg):
    # Construtora nao precisa de numero de lados pois o triangulo ja tem 3 lados por default
    def __init__(self, tamlados: float = 0):
        super().__init__(3, tamlados)

    # Redefinicao polimorfica do metodo
    def calculaArea(self) -> float:
        # Area = 3^(1/2)*l^2/4
        return math.sqrt(3) * math.pow(self._tam_lados, 2) / 4
