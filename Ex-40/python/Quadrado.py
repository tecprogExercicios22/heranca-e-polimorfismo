from PolReg import PolReg


class Quadrado(PolReg):
    # Construtora nao precisa de numero de lados pois o quadrado ja tem 4 lados por default
    def __init__(self, tamlados: float = 0):
        super().__init__(4, tamlados)

    # Redefinicao polimorfica do metodo
    def calculaArea(self) -> float:
        # Area = l^2 = l * l
        return self._tam_lados * self._tam_lados
