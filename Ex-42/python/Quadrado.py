# Classe derivada de poligono regular.

from PolReg import PolReg


class Quadrado(PolReg):
    # Construtor - quadrado tem 4 lados por padrao
    def __init__(self, tam_lados: float = 0, cor: str = "sem cor"):
        super().__init__(4, tam_lados, cor)

    # Redefinicao polimorfica do metodo
    def calculaArea(self) -> float:
        # Area = l^2 = l * l
        return self._tam_lados * self._tam_lados
