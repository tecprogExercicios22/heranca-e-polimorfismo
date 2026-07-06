# Classe PolReg (poligono regular), abstrata.
# Os atributos sao protegidos (_) para que Quadrado e TrianguloEq derivem
# de PolReg e os acessem. calculaArea() eh um metodo abstrato.

from abc import abstractmethod

from Classificavel import Classificavel


class PolReg(Classificavel):
    def __init__(self, num_lados: int = 0, tam_lados: float = 0,
                 cor: str = "sem cor"):
        self._num_lados = num_lados
        self._tam_lados = tam_lados
        self._cor = cor

    def getNumLados(self) -> int:
        return self._num_lados

    def getTamLados(self) -> float:
        return self._tam_lados

    def getCor(self) -> str:
        return self._cor

    def setCor(self, nova_cor: str) -> None:
        self._cor = nova_cor

    def calculaPerimetro(self) -> float:
        # Perimetro = n * l
        return self._num_lados * self._tam_lados

    def calculaAnguloInterno(self) -> int:
        # Angulo Interno = (n - 2) * 180
        return (self._num_lados - 2) * 180

    @abstractmethod
    def calculaArea(self) -> float:
        ...

    def maiorQue(self, outro: Classificavel) -> bool:
        # Converte para PolReg para acessar calculaArea()
        if isinstance(outro, PolReg):
            return self.calculaArea() > outro.calculaArea()
        return False
