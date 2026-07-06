from PolReg import PolReg


# Classe derivada de poligono regular
class Quadrado(PolReg):
    def __init__(self, tamlados: float = 0):
        # Construtora nao precisa de numero de lados pois o quadrado
        # ja tem 4 lados por default.
        super().__init__(4, tamlados)

    def calculaArea(self) -> float:
        # Area = l^2 = l * l
        return self._tam_lados * self._tam_lados
