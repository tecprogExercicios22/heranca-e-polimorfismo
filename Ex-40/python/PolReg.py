from abc import ABC, abstractmethod


class PolReg(ABC):
    # Classe base tem atributos protegidos (_)
    # Valores de atributos com numero 0 por default
    def __init__(self, numlados: int = 0, tamlados: float = 0):
        self._num_lados = numlados
        self._tam_lados = tamlados

    # Gets necessarios para informar os atributos
    def getNumLados(self) -> int:
        return self._num_lados

    def getTamLados(self) -> float:
        return self._tam_lados

    # Retornam calculos
    def calculaPerimetro(self) -> float:
        # Perimetro = n * l
        return self._num_lados * self._tam_lados

    def calculaAnguloInterno(self) -> int:
        # Angulo Interno = (n - 2) * 180
        return (self._num_lados - 2) * 180

    # Metodo virtual puro -> abstrato
    @abstractmethod
    def calculaArea(self) -> float:
        ...
