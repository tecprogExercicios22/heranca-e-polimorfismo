import math

from PolReg import PolReg


# Classe derivada de poligono regular
class TrianguloEq(PolReg):
    def __init__(self, tamlados: float = 0):
        # Construtora nao precisa de numero de lados pois o triangulo
        # ja tem 3 lados por default.
        super().__init__(3, tamlados)

    def calculaArea(self) -> float:
        # Area = 3^(1/2)*l^2/4
        return math.sqrt(3) * math.pow(self._tam_lados, 2) / 4
